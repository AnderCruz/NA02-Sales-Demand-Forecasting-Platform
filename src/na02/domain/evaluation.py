"""Verify a matched view against independently established synthetic evidence."""

from datetime import datetime

from .contracts import (
    VERSION,
    ActualSelection,
    ActualState,
    EvaluationPin,
    EvaluationView,
    Exclusion,
    ForecastState,
    Snapshot,
    digest,
    identifier,
    quantity,
    require,
    shape,
)
from .forecasts import LEADS, SnapshotRegistry, target_day, validate_snapshot
from .inputs import (
    Inputs,
    available,
    canonical_bytes,
    content_digest,
    guard_evidence,
    utc,
    validate_vintage,
)

ACTUAL_POLICY = "mature-prior-day-v1"


def _series_lead(row) -> tuple[str, str, int]:
    return row.series.sku, row.series.store, row.lead


def frozen_actuals(
    registry: SnapshotRegistry, inputs: Inputs, as_of: datetime,
) -> dict[tuple[str, str, int], ActualSelection]:
    """Select every expected cell at the evaluation clock before reading a view."""
    shape(as_of, datetime)
    origin = registry.cohort.origin
    require(inputs.scope == origin.scope, "SCOPE")
    require(utc(as_of) >= utc(origin.deadline), "AS_OF")
    actuals = {}
    for item in registry.cohort.series:
        for lead in LEADS:
            day = target_day(origin, lead)
            selection = inputs.actual_selection(item.sku, item.store, day, as_of)
            if selection.actual is not None and selection.actual.measurement != item.measurement:
                selection = ActualSelection(ActualState.INELIGIBLE, selection.actual)
            actuals[item.sku, item.store, lead] = selection
    return actuals


def selection_digest(selection: dict[tuple[str, str, int], ActualSelection]) -> str:
    return content_digest(tuple(sorted(selection.items())))


def comparator_digest(pin: EvaluationPin) -> str:
    return content_digest(tuple(sorted(pin.comparators, key=_series_lead)))


def exclusion(forecast, selection: ActualSelection, comparator, deadline):
    """Choose one primary reason while keeping actual evidence for every cell."""
    if forecast.state is not ForecastState.PROVIDED:
        return Exclusion.FORECAST_ABSENT
    if comparator is None:
        return Exclusion.COMPARATOR_ABSENT
    if comparator.vintage.proven_at is None:
        return Exclusion.COMPARATOR_UNPROVEN
    if not available(comparator.vintage, deadline):
        return Exclusion.COMPARATOR_LATE
    return {
        ActualState.ELIGIBLE: None,
        ActualState.MISSING: Exclusion.ACTUAL_MISSING,
        ActualState.IMMATURE: Exclusion.ACTUAL_IMMATURE,
        ActualState.UNPROVEN: Exclusion.ACTUAL_UNPROVEN,
        ActualState.INELIGIBLE: Exclusion.ACTUAL_INELIGIBLE,
    }[selection.state]


def _check_header(view, snapshot, registry, inputs, pin):
    shape(view, EvaluationView)
    shape(pin, EvaluationPin)
    guard_evidence(view.evidence, view.purpose, "fixture")
    require(view.version == pin.version == VERSION, "SCHEMA_VERSION")
    identifier(pin.view_id)
    identifier(pin.evidence_ref)
    identifier(pin.comparator_version)
    for value in (pin.cohort_sha256, pin.actual_inputs_sha256, pin.actuals_sha256):
        digest(value)
    validate_snapshot(snapshot, registry, inputs)
    origin = registry.cohort.origin
    original = registry.ledger.original_view()
    require(original is not None and snapshot.attempt.attempt_id == original.attempt_id,
            "OPERATIONAL_VIEW")
    require(view.scope == origin.scope, "SCOPE")
    require(view.origin_id == origin.origin_id and snapshot.snapshot_id == pin.snapshot_id,
            "OPERATIONAL_VIEW")
    require(view.view_id == pin.view_id and view.snapshot_id == pin.snapshot_id
            and view.cohort_sha256 == pin.cohort_sha256 == registry.cohort_sha256,
            "EVALUATION_IDENTITY")
    require(view.actual_policy == pin.actual_policy == ACTUAL_POLICY
            and utc(view.actuals_as_of) == utc(pin.actuals_as_of)
            and view.actuals_sha256 == pin.actuals_sha256
            and inputs.fingerprint(pin.actuals_as_of) == pin.actual_inputs_sha256, "ACTUAL_PIN")
    require(view.comparator_kind == pin.comparator_kind
            and view.comparator_version == pin.comparator_version
            and utc(view.comparator_deadline) == utc(pin.comparator_deadline) == utc(origin.deadline)
            and view.comparators_sha256 == comparator_digest(pin), "COMPARATOR_PIN")


def _counterparts(pin, forecasts, origin):
    matched = {}
    for item in pin.comparators:
        key = _series_lead(item)
        require(key not in matched, "DUPLICATE_KEY")
        forecast = forecasts.get(key)
        require(forecast is not None, "COMPARATOR_MEMBERSHIP")
        require(
            (item.scope, item.origin_id, item.series, item.target, item.day, item.kind, item.version)
            == (origin.scope, origin.origin_id, forecast.series, origin.target, forecast.day,
                pin.comparator_kind, pin.comparator_version),
            "COMPARATOR_MEMBERSHIP",
        )
        quantity(item.value)
        validate_vintage(item.vintage)
        matched[key] = item
    return matched


def validate_evaluation(
    view: EvaluationView, snapshot: Snapshot, registry: SnapshotRegistry,
    inputs: Inputs, pin: EvaluationPin,
) -> None:
    _check_header(view, snapshot, registry, inputs, pin)
    actuals = frozen_actuals(registry, inputs, pin.actuals_as_of)
    require(selection_digest(actuals) == pin.actuals_sha256, "ACTUAL_PIN")
    forecasts = {_series_lead(row): row for row in snapshot.rows}
    require(forecasts.keys() == actuals.keys(), "EVALUATION_MEMBERSHIP")
    comparators = _counterparts(pin, forecasts, registry.cohort.origin)
    seen = set()
    included = 0
    for row in view.rows:
        key = _series_lead(row.forecast)
        require(key not in seen, "DUPLICATE_KEY")
        seen.add(key)
        require(forecasts.get(key) is not None
                and canonical_bytes(forecasts[key]) == canonical_bytes(row.forecast),
                "EVALUATION_MATCH")
        selected = actuals[key]
        require(row.actual_state == selected.state
                and canonical_bytes(row.actual) == canonical_bytes(selected.actual), "ACTUAL_SELECTION")
        comparator = comparators.get(key)
        require(canonical_bytes(row.comparator) == canonical_bytes(comparator),
                "COMPARATOR_SELECTION")
        reason = exclusion(row.forecast, selected, comparator, pin.comparator_deadline)
        require(reason == row.exclusion, "EVALUATION_EXCLUSION")
        included += reason is None
    require(seen == actuals.keys(), "EVALUATION_MEMBERSHIP")
    require((view.expected, view.included, view.excluded)
            == (len(actuals), included, len(actuals) - included), "EVALUATION_COUNTS")
