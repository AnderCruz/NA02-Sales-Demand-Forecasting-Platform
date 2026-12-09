"""Frozen origins, complete forecast grids and matched evaluation views."""

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from decimal import Context, Decimal, Inexact, localcontext
from enum import StrEnum

from .contracts import (
    TARGET,
    VERSION,
    Attempt,
    AttemptKind,
    Cohort,
    ForecastRow,
    ForecastState,
    Measurement,
    Origin,
    RunState,
    Series,
    Snapshot,
    SnapshotReceipt,
    digest,
    identifier,
    quantity,
    require,
    shape,
)
from .inputs import (
    Inputs,
    canonical_bytes,
    content_digest,
    utc,
    validate_measurement,
    validate_scope,
    zone,
)

LEADS = range(1, 29)
HORIZONS = (7, 14, 28)
INELIGIBLE = (ForecastState.CLOSED, ForecastState.UNRANGED)


def validate_origin(origin: Origin) -> None:
    shape(origin, Origin)
    validate_scope(origin.scope)
    for name in (origin.origin_id, origin.cohort, origin.calendar_policy):
        identifier(name)
    require(origin.target == TARGET, "TARGET")
    require(utc(origin.cutoff) <= utc(origin.scheduled_at) <= utc(origin.deadline), "ISSUE_CLOCK")
    tz = zone(origin.timezone)
    local = origin.scheduled_at.astimezone(tz)
    require(local.date() == origin.day, "ORIGIN_DAY")
    require(origin.day <= date.max - timedelta(days=28), "ORIGIN_DAY")
    require(origin.deadline.astimezone(tz).date() == origin.day, "DEADLINE_DAY")
    boundary = datetime.combine(origin.day + timedelta(days=1), time.min, tzinfo=tz)
    shape(boundary, datetime)
    require(boundary.utcoffset() == boundary.replace(fold=1).utcoffset(), "TARGET_BOUNDARY")
    require(utc(origin.deadline) < utc(boundary), "DEADLINE_DAY")
    require(
        local.replace(fold=0).utcoffset() == local.replace(fold=1).utcoffset(),
        "AMBIGUOUS_SCHEDULE",
    )


def target_day(origin: Origin, lead: int) -> date:
    validate_origin(origin)
    shape(lead, int)
    require(lead in LEADS, "LEAD")
    return origin.day + timedelta(days=lead)


def horizon_dates(origin: Origin, horizon: int, *, window: bool) -> tuple[date, ...]:
    shape(horizon, int)
    shape(window, bool)
    require(horizon in HORIZONS, "HORIZON")
    leads = range(1, horizon + 1) if window else (horizon,)
    return tuple(target_day(origin, lead) for lead in leads)


def _attempt(attempt: Attempt) -> None:
    shape(attempt, Attempt)
    validate_origin(attempt.origin)
    for name in (
        attempt.attempt_id, attempt.dataset_version, attempt.logic_version,
        attempt.config_version, attempt.actuals_version,
    ):
        identifier(name)
    digest(attempt.inputs_sha256)
    require(utc(attempt.started_at) >= utc(attempt.origin.cutoff), "ATTEMPT_CLOCK")
    if attempt.last_closed_actual is not None:
        cutoff_day = attempt.origin.cutoff.astimezone(zone(attempt.origin.timezone)).date()
        require(attempt.last_closed_actual < cutoff_day, "FUTURE_ACTUAL")
    phases = (attempt.ready_at, attempt.published_at, attempt.visible_at)
    require((attempt.terminal_at is not None) == (attempt.state is RunState.FAILED),
            "TERMINAL_PROOF")
    tallies = {
        RunState.ATTEMPTED: 0, RunState.READY: 1, RunState.PUBLISHED: 2, RunState.VISIBLE: 3,
    }
    present = tuple(value is not None for value in phases)
    if attempt.state is RunState.FAILED:
        require(present in ((False, False, False), (True, False, False))
                and attempt.failure_code is not None, "ATTEMPT_STATE")
        identifier(attempt.failure_code)
        require(attempt.failure_code in {
            "required-input-missing", "validation-failed", "publication-failed",
        }, "ATTEMPT_STATE")
    else:
        count = tallies[attempt.state]
        require(present == tuple(index < count for index in range(3))
                and attempt.failure_code is None, "ATTEMPT_STATE")
    require((attempt.visible_at is None) == (attempt.visibility_ref is None),
            "VISIBILITY_PROOF")
    if attempt.visibility_ref is not None:
        identifier(attempt.visibility_ref)
    if attempt.published_at is not None:
        require(utc(attempt.published_at) >= utc(attempt.origin.scheduled_at), "ATTEMPT_CLOCK")
    times = [utc(value) for value in (attempt.started_at, *phases, attempt.terminal_at)
             if value is not None]
    require(times == sorted(times), "ATTEMPT_CLOCK")


@dataclass(frozen=True)
class Ledger:
    """An ordered immutable chain for one scheduled slot."""

    attempts: tuple[Attempt, ...]

    def __post_init__(self):
        shape(self.attempts, tuple[Attempt, ...])
        require(bool(self.attempts), "ATTEMPT_CHAIN")
        origin = canonical_bytes(self.attempts[0].origin)
        seen = {}
        published = set()
        for index, attempt in enumerate(self.attempts):
            _attempt(attempt)
            require(attempt.attempt_id not in seen, "DUPLICATE_KEY")
            require(canonical_bytes(attempt.origin) == origin, "ORIGIN_IMMUTABLE")
            if index == 0:
                require(
                    attempt.kind is AttemptKind.ORIGINAL and attempt.parent_id is None
                    and attempt.revision == 1, "ATTEMPT_CHAIN",
                )
            else:
                parent = self.attempts[index - 1]
                require(attempt.parent_id == parent.attempt_id
                        and attempt.kind is not AttemptKind.ORIGINAL, "ATTEMPT_CHAIN")
                if attempt.kind is AttemptKind.RETRY:
                    require(parent.state is RunState.FAILED, "RETRY_PREDECESSOR")
                    require(utc(attempt.started_at) >= utc(parent.terminal_at), "ATTEMPT_SEQUENCE")
                    require(
                        attempt.revision == parent.revision
                        and attempt.inputs_sha256 == parent.inputs_sha256
                        and attempt.dataset_version == parent.dataset_version
                        and attempt.logic_version == parent.logic_version
                        and attempt.config_version == parent.config_version
                        and attempt.actuals_version == parent.actuals_version
                        and attempt.last_closed_actual == parent.last_closed_actual,
                        "RETRY_IMMUTABLE",
                    )
                else:
                    require(
                        parent.state in (RunState.PUBLISHED, RunState.VISIBLE)
                        and attempt.revision == parent.revision + 1,
                        "CORRECTION_REVISION",
                    )
                    require(utc(attempt.started_at) >= utc(parent.visible_at or parent.published_at),
                            "ATTEMPT_SEQUENCE")
            if attempt.state in (RunState.PUBLISHED, RunState.VISIBLE):
                require(attempt.revision not in published, "DUPLICATE_PUBLICATION")
                published.add(attempt.revision)
            seen[attempt.attempt_id] = attempt

    def attempt(self, attempt_id: str) -> Attempt:
        match = next((item for item in self.attempts if item.attempt_id == attempt_id), None)
        require(match is not None, "ATTEMPT_CHAIN")
        return match

    def original_view(self) -> Attempt | None:
        """Return the first confirmed visible revision-one attempt by deadline."""
        eligible = [
            attempt for attempt in self.attempts
            if attempt.revision == 1 and attempt.visible_at is not None
            and utc(attempt.visible_at) <= utc(attempt.origin.deadline)
        ]
        return min(eligible, key=lambda row: utc(row.visible_at), default=None)


def _series(series: Series) -> tuple:
    identifier(series.sku)
    identifier(series.store)
    validate_measurement(series.measurement)
    return series.sku, series.store


def _key(row: ForecastRow) -> tuple:
    return row.series.sku, row.series.store, row.lead


def validate_row(row: ForecastRow, origin: Origin) -> None:
    shape(row, ForecastRow)
    validate_origin(origin)
    require(row.scope == origin.scope, "SCOPE")
    identifier(row.snapshot_id)
    _series(row.series)
    require(row.target == origin.target, "TARGET")
    require(row.day == target_day(origin, row.lead), "TARGET_DAY")
    values = (row.p10, row.p50, row.p90)
    if row.state is ForecastState.PROVIDED:
        require(row.reason is None and all(value is not None for value in values),
                "FORECAST_STATE")
        for value in values:
            quantity(value)
        require(row.p10 <= row.p50 <= row.p90, "QUANTILE_ORDER")
    else:
        require(all(value is None for value in values) and row.reason == row.state.value,
                "FORECAST_STATE")


@dataclass(frozen=True)
class SnapshotRegistry:
    """Trusted synthetic cohort and independent publication receipts."""

    cohort: Cohort
    ledger: Ledger
    receipts: tuple[SnapshotReceipt, ...]

    def __post_init__(self):
        require(type(self.ledger) is Ledger, "TYPE")
        shape(self.cohort, Cohort)
        shape(self.receipts, tuple[SnapshotReceipt, ...])
        require(self.cohort.version == VERSION, "SCHEMA_VERSION")
        require(canonical_bytes(self.cohort.origin) == canonical_bytes(self.ledger.attempts[0].origin),
                "COHORT_ORIGIN")
        series = {_series(item) for item in self.cohort.series}
        require(bool(series) and len(series) == len(self.cohort.series), "DUPLICATE_KEY")
        snapshot_ids = set()
        attempt_ids = set()
        content_revisions = set()
        for receipt in self.receipts:
            identifier(receipt.snapshot_id)
            identifier(receipt.evidence_ref)
            digest(receipt.rows_sha256)
            require(receipt.version == VERSION, "SCHEMA_VERSION")
            require(receipt.cohort_sha256 == self.cohort_sha256, "COHORT_PIN")
            attempt = self.ledger.attempt(receipt.attempt_id)
            require(receipt.revision == attempt.revision, "RECEIPT_ATTEMPT")
            require(attempt.state is not RunState.ATTEMPTED, "ATTEMPT_STATE")
            require(receipt.snapshot_id not in snapshot_ids
                    and attempt.attempt_id not in attempt_ids, "DUPLICATE_RECEIPT")
            if attempt.state is not RunState.FAILED:
                require(attempt.revision not in content_revisions, "DUPLICATE_RECEIPT")
                content_revisions.add(attempt.revision)
            snapshot_ids.add(receipt.snapshot_id)
            attempt_ids.add(attempt.attempt_id)

    @property
    def cohort_sha256(self) -> str:
        return content_digest((self.cohort,))

    def receipt(self, snapshot_id: str) -> SnapshotReceipt:
        result = next((item for item in self.receipts if item.snapshot_id == snapshot_id), None)
        require(result is not None, "SNAPSHOT_IDENTITY")
        return result


def validate_snapshot(snapshot: Snapshot, registry: SnapshotRegistry, inputs: Inputs) -> None:
    require(type(registry) is SnapshotRegistry, "TYPE")
    shape(snapshot, Snapshot)
    identifier(snapshot.snapshot_id)
    digest(snapshot.rows_sha256)
    require(snapshot.version == VERSION, "SCHEMA_VERSION")
    receipt = registry.receipt(snapshot.snapshot_id)
    attempt = registry.ledger.attempt(receipt.attempt_id)
    require(canonical_bytes(snapshot.attempt) == canonical_bytes(attempt), "RECEIPT_ATTEMPT")
    require(snapshot.series == registry.cohort.series, "COHORT_MEMBERSHIP")
    origin = snapshot.attempt.origin
    require(inputs.scope == origin.scope, "SCOPE")
    require(snapshot.attempt.inputs_sha256 == inputs.fingerprint(origin.cutoff), "INPUT_PIN")
    if snapshot.attempt.last_closed_actual is not None:
        require(inputs.has_actual(snapshot.attempt.last_closed_actual, origin.cutoff),
                "ACTUAL_PIN")
    series = {_series(item): item for item in registry.cohort.series}
    expected = {(sku, store, lead) for sku, store in series for lead in LEADS}
    seen = set()
    for row in snapshot.rows:
        validate_row(row, origin)
        require(row.snapshot_id == snapshot.snapshot_id, "SNAPSHOT")
        key = _key(row)
        require(series.get(key[:2]) == row.series, "SERIES")
        require(key not in seen, "DUPLICATE_KEY")
        seen.add(key)
        status = inputs.forecast_eligibility(
            row.series, row.day, origin.cutoff, origin.timezone,
        )
        if status in INELIGIBLE:
            require(row.state == status, "FORECAST_ELIGIBILITY")
        elif attempt.state is RunState.FAILED:
            require(row.state is ForecastState.FAILED, "FORECAST_ELIGIBILITY")
        elif status is None:
            require(row.state in (ForecastState.MISSING, ForecastState.UNSUPPORTED),
                    "FORECAST_ELIGIBILITY")
        else:
            require(row.state not in (*INELIGIBLE, ForecastState.FAILED), "FORECAST_ELIGIBILITY")
    require(seen == expected, "LEAD_GRID")
    require(content_digest(snapshot.rows) == snapshot.rows_sha256, "CONTENT_DIGEST")
    require(snapshot.rows_sha256 == receipt.rows_sha256, "SNAPSHOT_CONTENT_PIN")


class Coverage(StrEnum):
    COMPLETE = "complete"
    PARTIAL = "partial"
    NO_ELIGIBLE = "no-eligible"
    MISSING = "missing"
    INCOMPATIBLE = "incompatible"


@dataclass(frozen=True)
class PointSum:
    """A sum of compatible P50 points with an explicit coverage basis."""

    coverage: Coverage
    expected: int
    eligible: int
    included: int
    p50_point_sum: Decimal | None
    measurement: Measurement | None


def p50_point_sum(
    snapshot: Snapshot, registry: SnapshotRegistry, inputs: Inputs, series: tuple[Series, ...],
    horizon: int, *, window: bool,
) -> PointSum:
    validate_snapshot(snapshot, registry, inputs)
    shape(series, tuple[Series, ...])
    require(len(set(series)) == len(series) and set(series) <= set(snapshot.series),
            "COVERAGE_SELECTION")
    dates = horizon_dates(snapshot.attempt.origin, horizon, window=window)
    selected = [row for row in snapshot.rows if row.series in series and row.day in dates]
    expected = len(series) * len(dates)
    eligible = [row for row in selected if row.state not in INELIGIBLE]
    included = [row.p50 for row in eligible if row.state is ForecastState.PROVIDED]
    units = {row.series.measurement for row in eligible}
    if len(units) > 1:
        return PointSum(Coverage.INCOMPATIBLE, expected, len(eligible), len(included), None, None)
    unit = next(iter(units), None)
    if not eligible:
        return PointSum(Coverage.NO_ELIGIBLE, expected, 0, 0, None, unit)
    if not included:
        return PointSum(Coverage.MISSING, expected, len(eligible), 0, None, unit)
    coverage = Coverage.COMPLETE if len(included) == len(eligible) else Coverage.PARTIAL
    precision = 24 + len(str(len(included)))
    with localcontext(Context(prec=precision, traps=[Inexact])):
        total = sum(included, Decimal(0))
    return PointSum(coverage, expected, len(eligible), len(included), total, unit)
