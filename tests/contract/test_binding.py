"""Regressions for governed snapshots, temporal identity and exact precision."""

from dataclasses import replace
from datetime import UTC, datetime, timedelta, timezone
from decimal import Context, Decimal, localcontext
from zoneinfo import ZoneInfo

import pytest
from fixtures import (
    CUTOFF,
    DEADLINE,
    EVALUATED,
    SERIES,
    SERIES_B,
    forecast,
    inputs,
    original,
    restamp,
)
from test_evaluation import fixture_view

from na02.domain.contracts import (
    AttemptKind,
    ForecastState,
    RunState,
    Violation,
    decimal_text,
)
from na02.domain.evaluation import validate_evaluation
from na02.domain.forecasts import (
    Coverage,
    Ledger,
    horizon_dates,
    p50_point_sum,
    validate_origin,
    validate_snapshot,
)
from na02.domain.inputs import canonical_bytes, content_digest


def fails(code):
    return pytest.raises(Violation, match=f"^{code}$")


def test_f02_v01_p50_replacement_with_self_hash_is_refused():
    snapshot, binding = forecast()
    registry = inputs()
    altered = restamp(snapshot, (*snapshot.rows[:6], replace(snapshot.rows[6], p50=Decimal("3.4")),
                                 *snapshot.rows[7:]))
    assert altered.rows_sha256 != snapshot.rows_sha256
    with fails("SNAPSHOT_CONTENT_PIN"):
        validate_snapshot(altered, binding, registry)
    with fails("SNAPSHOT_CONTENT_PIN"):
        p50_point_sum(altered, binding, registry, (SERIES,), 7, window=False)


def test_f02_v01_reduced_cohort_and_wrong_identity_are_refused():
    snapshot, binding = forecast((SERIES, SERIES_B))
    registry = inputs()
    reduced = restamp(replace(snapshot, series=(SERIES,)),
                      tuple(row for row in snapshot.rows if row.series == SERIES))
    assert len(snapshot.rows) == 56 and len(reduced.rows) == 28
    with fails("COHORT_MEMBERSHIP"):
        validate_snapshot(reduced, binding, registry)
    with fails("SNAPSHOT_IDENTITY"):
        validate_snapshot(replace(snapshot, snapshot_id="other"), binding, registry)
    with fails("SCHEMA_VERSION"):
        validate_snapshot(replace(snapshot, version="0.1"), binding, registry)
    for receipt in (binding.receipts[0], replace(binding.receipts[0], snapshot_id="second-id")):
        with fails("DUPLICATE_RECEIPT"):
            replace(binding, receipts=(*binding.receipts, receipt))
    with fails("COHORT_PIN"):
        replace(binding, receipts=(replace(binding.receipts[0], cohort_sha256="0" * 64),))


def test_f02_distinct_correction_preserves_original_and_failed_grid():
    registry = inputs()
    first = original(registry)
    late = DEADLINE + timedelta(minutes=1)
    correction = replace(first, attempt_id="fixture-correction", parent_id=first.attempt_id,
                         revision=2, kind=AttemptKind.CORRECTION, started_at=late,
                         ready_at=late, published_at=late, visible_at=late)
    ledger = Ledger((first, correction))
    initial, binding = forecast(attempt=first, ledger=ledger)
    revised, later = forecast(attempt=correction, ledger=ledger, snapshot_id="fixture-revised")
    binding = replace(binding, receipts=(*binding.receipts, *later.receipts))
    validate_snapshot(initial, binding, registry)
    validate_snapshot(revised, binding, registry)
    with fails("RECEIPT_ATTEMPT"):
        validate_snapshot(replace(initial, attempt=correction), binding, registry)
    view, pin = fixture_view(initial, binding, registry)
    validate_evaluation(view, initial, binding, registry, pin)
    with fails("OPERATIONAL_VIEW"):
        validate_evaluation(view, revised, binding, registry, pin)
    failed = replace(first, state=RunState.FAILED, ready_at=None, published_at=None,
                     visible_at=None, visibility_ref=None, terminal_at=first.started_at,
                     failure_code="validation-failed")
    rows = {(SERIES.sku, lead): ForecastState.FAILED for lead in range(1, 29)}
    absent, absence_pin = forecast(states=rows, attempt=failed)
    validate_snapshot(absent, absence_pin, registry)
    total = p50_point_sum(absent, absence_pin, registry, (SERIES,), 7, window=True)
    assert (total.coverage, total.expected, total.included) == (Coverage.MISSING, 7, 0)


def fold_attempts():
    tz = ZoneInfo("Europe/London")
    fold = datetime(2026, 10, 25, 1, 30, tzinfo=tz, fold=0)
    scheduled = fold.replace(hour=7)
    base = original()
    origin = replace(base.origin, day=fold.date(), cutoff=fold, scheduled_at=scheduled,
                     deadline=scheduled + timedelta(hours=1))
    first = replace(base, origin=origin, state=RunState.FAILED, started_at=scheduled,
                    last_closed_actual=None, ready_at=scheduled + timedelta(minutes=10),
                    published_at=None, visible_at=None, visibility_ref=None,
                    failure_code="validation-failed", terminal_at=scheduled + timedelta(minutes=15))
    retry = replace(first, origin=replace(origin, cutoff=fold.astimezone(UTC)),
                    attempt_id="fixture-retry", parent_id=first.attempt_id, kind=AttemptKind.RETRY,
                    state=RunState.ATTEMPTED, started_at=first.terminal_at, ready_at=None,
                    failure_code=None, terminal_at=None)
    return first, retry


def test_f03_v01_cutoff_fold_change_rejected_and_equivalent_offsets_accepted():
    first, retry = fold_attempts()
    assert canonical_bytes(first.origin) == canonical_bytes(retry.origin)
    assert Ledger((first, retry)).attempts[1] == retry
    second_fold = first.origin.cutoff.replace(fold=1)
    assert (first.origin.cutoff.astimezone(UTC).hour, second_fold.astimezone(UTC).hour) == (0, 1)
    with fails("ORIGIN_IMMUTABLE"):
        Ledger((first, replace(retry, origin=replace(retry.origin, cutoff=second_fold))))
    assert len(horizon_dates(first.origin, 28, window=True)) == 28
    with fails("NAIVE_TIME"):
        canonical_bytes(first.origin.cutoff.replace(tzinfo=None))
    nonexistent = datetime(2026, 3, 29, 1, 30, tzinfo=ZoneInfo("Europe/London"))
    with fails("NONEXISTENT_TIME"):
        content_digest((nonexistent,))
    snapshot, binding = forecast()
    equivalent = replace(snapshot.attempt, origin=replace(snapshot.attempt.origin,
                         cutoff=CUTOFF.astimezone(timezone(timedelta(hours=3)))))
    validate_snapshot(replace(snapshot, attempt=equivalent), binding, inputs())


def test_f03_v01_retry_before_readiness_or_terminal_is_refused():
    first, retry = fold_attempts()
    for timestamp in (first.ready_at - timedelta(minutes=1), first.ready_at,
                      first.terminal_at - timedelta(microseconds=1)):
        with fails("ATTEMPT_SEQUENCE"):
            Ledger((first, replace(retry, started_at=timestamp)))
    with fails("TERMINAL_PROOF"):
        Ledger((replace(first, terminal_at=None), retry))
    with fails("ATTEMPT_CLOCK"):
        Ledger((replace(first, terminal_at=first.ready_at - timedelta(seconds=1)), retry))


def test_f03_v01_deadline_beyond_local_day_rejected_and_boundaries_checked():
    origin = original().origin
    midnight = datetime.combine(origin.day + timedelta(days=1), datetime.min.time(), tzinfo=UTC)
    for deadline in (EVALUATED, midnight):
        with fails("DEADLINE_DAY"):
            validate_origin(replace(origin, deadline=deadline))
    validate_origin(replace(origin, deadline=midnight - timedelta(microseconds=1)))
    validate_origin(replace(origin, cutoff=origin.scheduled_at, deadline=origin.scheduled_at))
    with fails("ISSUE_CLOCK"):
        validate_origin(replace(origin, deadline=origin.scheduled_at - timedelta(seconds=1)))


@pytest.mark.parametrize(("value", "expected"), [
    ("999999999999999999", "999999999999999999"),
    ("999999999999.999999", "999999999999.999999"),
    ("1E+17", "100000000000000000"),
    ("0.000001", "0.000001"),
    ("1.0", "1"), ("1.00", "1"), ("10E-1", "1"), ("-0.000000", "0"), ("0", "0"),
])
def test_f04_wire_decimal_round_trip_and_canonical_digest(value, expected):
    with localcontext(Context(prec=2, Emax=2, Emin=-2)):
        decimal = Decimal(value)
        assert decimal_text(decimal) == expected
        assert Decimal(decimal_text(decimal)) == decimal
        assert content_digest((decimal,)) == content_digest((Decimal(expected),))


@pytest.mark.parametrize(("value", "code"), [
    (Decimal("0.0000001"), "DECIMAL_PRECISION"),
    (Decimal(1000000000000000000), "DECIMAL_PRECISION"),
    (Decimal("9999999999999.999999"), "DECIMAL_PRECISION"),
    (Decimal("1.0000000"), "DECIMAL_PRECISION"),
    (Decimal("-0.000001"), "QUANTITY"),
    (Decimal("NaN"), "QUANTITY"),
    (Decimal("Infinity"), "QUANTITY"),
    (False, "TYPE"),
])
def test_f04_out_of_envelope_quantities_are_rejected(value, code):
    with fails(code):
        decimal_text(value)


def test_f04_sum_exact_independent_of_decimal_context():
    series = (SERIES, SERIES_B)
    points = {SERIES.sku: Decimal(999999999999999999), SERIES_B.sku: Decimal("0.000001")}
    snapshot, binding = forecast(series, points=points, flat=True)
    with localcontext(Context(prec=2, Emax=2, Emin=-2)):
        result = p50_point_sum(snapshot, binding, inputs(), series, 7, window=False)
    assert result.p50_point_sum == Decimal("999999999999999999.000001")
