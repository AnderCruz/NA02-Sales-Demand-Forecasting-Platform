"""Regressions for independent actuals, counterpart and denominator evidence."""

from dataclasses import replace
from datetime import timedelta
from decimal import Decimal

import pytest
from fixtures import (
    CUTOFF,
    DEADLINE,
    EVALUATED,
    FUTURE,
    SCOPE,
    SERIES,
    forecast,
    inputs,
    moment,
    partition,
    partitions,
    sale,
    vintage,
)

from na02.domain.contracts import (
    TARGET,
    VERSION,
    ActualState,
    Comparator,
    ComparatorKind,
    EvaluationPin,
    EvaluationRow,
    EvaluationView,
    Exclusion,
    ForecastState,
    SalesState,
    Violation,
)
from na02.domain.evaluation import (
    ACTUAL_POLICY,
    comparator_digest,
    exclusion,
    frozen_actuals,
    selection_digest,
    validate_evaluation,
)
from na02.domain.inputs import content_digest


def fails(code):
    return pytest.raises(Violation, match=f"^{code}$")


def fixture_view(snapshot, binding, registry, counterpart=CUTOFF, *, proof=True, as_of=EVALUATED):
    origin = binding.cohort.origin
    version = "fixture-incumbent-v1"
    kind = ComparatorKind.INCUMBENT
    comparators = () if counterpart is None else (
        Comparator(SCOPE, origin.origin_id, SERIES, TARGET, FUTURE, 7, kind, version, Decimal(2),
                   vintage(counterpart, proof=proof)),
    )
    actuals = frozen_actuals(binding, registry, as_of)
    pin = EvaluationPin(VERSION, "fixture-view", snapshot.snapshot_id, binding.cohort_sha256,
                        as_of, ACTUAL_POLICY, registry.fingerprint(as_of),
                        selection_digest(actuals), kind, version, origin.deadline, comparators,
                        "fixture-evaluator-receipt")
    rows = []
    for forecast_row in snapshot.rows:
        item = actuals[(forecast_row.series.sku, forecast_row.series.store, forecast_row.lead)]
        comparator = next((c for c in comparators if c.lead == forecast_row.lead
                           and c.series == forecast_row.series), None)
        reason = exclusion(forecast_row, item, comparator, pin.comparator_deadline)
        rows.append(EvaluationRow(forecast_row, item.state, item.actual, comparator, reason))
    included = sum(row.exclusion is None for row in rows)
    return EvaluationView(
        VERSION, SCOPE, pin.view_id, snapshot.snapshot_id, origin.origin_id, "synthetic",
        "engineering-test", kind, version, origin.deadline, comparator_digest(pin),
        binding.cohort_sha256, as_of, ACTUAL_POLICY, pin.actuals_sha256,
        len(rows), included, len(rows) - included, tuple(rows),
    ), pin


def cell(view, changed):
    return replace(view, rows=(*view.rows[:6], changed, *view.rows[7:]))


def test_f01_v01_known_actual_omission_rejected_with_recalculated_counts_and_digest():
    snapshot, binding = forecast()
    registry = inputs()
    view, pin = fixture_view(snapshot, binding, registry)
    validate_evaluation(view, snapshot, binding, registry, pin)
    assert view.included == 1
    omitted = replace(view.rows[6], actual=None, actual_state=ActualState.INELIGIBLE,
                      exclusion=Exclusion.ACTUAL_INELIGIBLE)
    altered = replace(cell(view, omitted), included=0, excluded=28,
                      actuals_sha256=content_digest(()))
    with fails("ACTUAL_PIN"):
        validate_evaluation(altered, snapshot, binding, registry, pin)
    with fails("ACTUAL_SELECTION"):
        validate_evaluation(replace(altered, actuals_sha256=pin.actuals_sha256),
                            snapshot, binding, registry, pin)


def test_f01_v01_comparator_substitution_2_to_999_fails_even_with_recalculated_digest():
    snapshot, binding = forecast()
    registry = inputs()
    view, pin = fixture_view(snapshot, binding, registry)
    spoofed = replace(view.rows[6].comparator, value=Decimal(999))
    changed = cell(view, replace(view.rows[6], comparator=spoofed))
    with fails("COMPARATOR_SELECTION"):
        validate_evaluation(changed, snapshot, binding, registry, pin)
    with fails("COMPARATOR_PIN"):
        validate_evaluation(replace(changed, comparators_sha256=content_digest((spoofed,))),
                            snapshot, binding, registry, pin)
    for candidate in (None, replace(spoofed, lead=8), replace(spoofed, version="other-v1")):
        with fails("COMPARATOR_SELECTION"):
            validate_evaluation(cell(view, replace(view.rows[6], comparator=candidate)),
                                snapshot, binding, registry, pin)


@pytest.mark.parametrize("forecast_present", [True, False])
def test_f01_verify_known_actual_even_without_forecast_or_comparator(forecast_present):
    state = ForecastState.PROVIDED if forecast_present else ForecastState.MISSING
    snapshot, binding = forecast(states={(SERIES.sku, 7): state})
    registry = inputs()
    view, pin = fixture_view(snapshot, binding, registry, None)
    validate_evaluation(view, snapshot, binding, registry, pin)
    row = view.rows[6]
    assert row.actual_state is ActualState.ELIGIBLE and row.actual == sale(FUTURE)
    assert row.exclusion is (Exclusion.COMPARATOR_ABSENT if forecast_present
                             else Exclusion.FORECAST_ABSENT)
    with fails("ACTUAL_SELECTION"):
        validate_evaluation(cell(view, replace(row, actual=None)), snapshot, binding, registry, pin)


@pytest.mark.parametrize(("scenario", "state", "reason"), [
    ("missing", ActualState.MISSING, Exclusion.ACTUAL_MISSING),
    ("unproven", ActualState.UNPROVEN, Exclusion.ACTUAL_UNPROVEN),
    ("immature", ActualState.IMMATURE, Exclusion.ACTUAL_IMMATURE),
    ("invalid", ActualState.INELIGIBLE, Exclusion.ACTUAL_INELIGIBLE),
])
def test_f01_evidenced_noneligible_actuals_are_distinct(scenario, state, reason):
    row = sale(FUTURE)
    as_of = EVALUATED
    if scenario in ("invalid", "missing"):
        row = sale(FUTURE, state=SalesState(scenario), completed=None)
    elif scenario == "unproven":
        row = replace(row, vintage=replace(row.vintage, proven_at=None, proof_ref=None))
    elif scenario == "immature":
        as_of = row.vintage.received_at
    registry = inputs(future=row)
    snapshot, binding = forecast(registry=registry)
    view, pin = fixture_view(snapshot, binding, registry, as_of=as_of)
    validate_evaluation(view, snapshot, binding, registry, pin)
    assert (view.rows[6].actual_state, view.rows[6].exclusion) == (state, reason)
    assert (view.expected, view.included, view.excluded) == (28, 0, 28)


@pytest.mark.parametrize(("counterpart", "proof", "reason"), [
    (DEADLINE, True, None),
    (DEADLINE + timedelta(minutes=1), True, Exclusion.COMPARATOR_LATE),
    (CUTOFF, False, Exclusion.COMPARATOR_UNPROVEN),
    (None, True, Exclusion.COMPARATOR_ABSENT),
])
def test_f01_comparator_operational_timing(counterpart, proof, reason):
    snapshot, binding = forecast()
    registry = inputs()
    view, pin = fixture_view(snapshot, binding, registry, counterpart, proof=proof)
    validate_evaluation(view, snapshot, binding, registry, pin)
    assert view.rows[6].exclusion is reason
    if reason is not None:
        with fails("EVALUATION_EXCLUSION"):
            validate_evaluation(cell(view, replace(view.rows[6], exclusion=None)),
                                snapshot, binding, registry, pin)


def test_f01_wrong_view_cohort_clock_version_vintage_or_denominator():
    snapshot, binding = forecast()
    registry = inputs()
    view, pin = fixture_view(snapshot, binding, registry)
    for change, code in (
        ({"view_id": "other"}, "EVALUATION_IDENTITY"),
        ({"cohort_sha256": "1" * 64}, "EVALUATION_IDENTITY"),
        ({"actuals_as_of": view.actuals_as_of - timedelta(hours=1)}, "ACTUAL_PIN"),
        ({"actual_policy": "other"}, "ACTUAL_PIN"),
        ({"comparator_deadline": DEADLINE + timedelta(minutes=1)}, "COMPARATOR_PIN"),
        ({"comparator_version": "other"}, "COMPARATOR_PIN"),
        ({"version": "0.1"}, "SCHEMA_VERSION"),
        ({"included": 2}, "EVALUATION_COUNTS"),
        ({"expected": 27, "rows": view.rows[:-1]}, "EVALUATION_MEMBERSHIP"),
        ({"purpose": "pilot"}, "EVIDENCE_PURPOSE"),
    ):
        with fails(code):
            validate_evaluation(replace(view, **change), snapshot, binding, registry, pin)
    actual = replace(sale(FUTURE), vintage=vintage(EVALUATED, 2))
    with fails("ACTUAL_SELECTION"):
        validate_evaluation(cell(view, replace(view.rows[6], actual=actual)),
                            snapshot, binding, registry, pin)
    with fails("COMPARATOR_MEMBERSHIP"):
        wrong = replace(pin, comparators=(replace(pin.comparators[0], day=FUTURE
                                                  + timedelta(days=1)),))
        validate_evaluation(replace(view, comparators_sha256=comparator_digest(wrong)),
                            snapshot, binding, registry, wrong)


def test_f01_actual_unit_remapping_after_origin_does_not_become_comparable():
    product = partitions()[0].records[0]
    changed_unit = replace(product.measurement, unit_version="pack-v2")
    revised_product = replace(product, measurement=changed_unit, vintage=vintage(moment(FUTURE, 23), 2))
    revised_actual = replace(sale(FUTURE, vintage_at=moment(FUTURE, 23, 5)), measurement=changed_unit)
    registry = inputs(future=revised_actual, extra=(partition("product", revised_product, suffix="pack-v2"),))
    snapshot, binding = forecast(registry=registry)
    view, pin = fixture_view(snapshot, binding, registry)
    validate_evaluation(view, snapshot, binding, registry, pin)
    assert view.rows[6].actual == revised_actual
    assert view.rows[6].actual_state is ActualState.INELIGIBLE
    assert view.rows[6].exclusion is Exclusion.ACTUAL_INELIGIBLE
    with fails("ACTUAL_PIN"):
        validate_evaluation(view, snapshot, binding, inputs(), pin)
