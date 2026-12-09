"""Calendar, immutable snapshots, point sums and evaluator boundary cases."""

from dataclasses import replace
from datetime import date, datetime, timedelta
from decimal import Decimal
from zoneinfo import ZoneInfo

import pytest
from fixtures import (
    CUTOFF,
    DEADLINE,
    FUTURE,
    SCOPE,
    SERIES,
    SERIES_B,
    SERIES_C,
    SERIES_N,
    D,
    forecast,
    inputs,
    original,
    restamp,
    sale,
)

from na02.domain.contracts import (
    AttemptKind,
    ForecastState,
    RunState,
    SalesState,
    Violation,
)
from na02.domain.forecasts import (
    Coverage,
    Ledger,
    horizon_dates,
    p50_point_sum,
    target_day,
    validate_origin,
    validate_row,
    validate_snapshot,
)


def fails(code):
    return pytest.raises(Violation, match=f"^{code}$")


@pytest.mark.parametrize(("lead", "expected"), [
    (7, date(2026, 12, 14)), (14, date(2026, 12, 21)), (28, date(2027, 1, 4)),
])
def test_point_day_and_window(lead, expected):
    origin = original().origin
    assert horizon_dates(origin, lead, window=False) == (expected,)
    window = horizon_dates(origin, lead, window=True)
    assert window == tuple(D + timedelta(days=h) for h in range(1, lead + 1))


def test_dst_calendar_arithmetic_and_schedule_ambiguity():
    base = original().origin
    tz = ZoneInfo("Europe/London")
    issue = datetime(2026, 10, 24, 7, tzinfo=tz)
    origin = replace(base, day=issue.date(), scheduled_at=issue,
                     cutoff=issue - timedelta(hours=1), deadline=issue + timedelta(hours=1))
    assert target_day(origin, 2) == date(2026, 10, 26)
    assert target_day(origin, 7) == date(2026, 10, 31)
    for fold in (0, 1):
        attempt = datetime(2026, 10, 25, 1, 30, tzinfo=tz, fold=fold)
        with fails("AMBIGUOUS_SCHEDULE"):
            validate_origin(replace(origin, day=attempt.date(), scheduled_at=attempt,
                                    deadline=attempt + timedelta(hours=2)))
    gap = datetime(2026, 3, 29, 1, 30, tzinfo=tz)
    with fails("NONEXISTENT_TIME"):
        validate_origin(replace(origin, day=gap.date(), scheduled_at=gap,
                                cutoff=gap - timedelta(hours=2), deadline=gap + timedelta(hours=2)))
    with fails("ISSUE_CLOCK"):
        validate_origin(replace(base, cutoff=base.scheduled_at + timedelta(minutes=1)))
    with fails("NAIVE_TIME"):
        validate_origin(replace(base, cutoff=base.cutoff.replace(tzinfo=None)))


@pytest.mark.parametrize(("change", "code"), [
    ({"p10": Decimal("3.1")}, "QUANTILE_ORDER"),
    ({"p90": Decimal("NaN")}, "QUANTITY"),
    ({"p10": Decimal(-1)}, "QUANTITY"),
    ({"p50": Decimal("Infinity")}, "QUANTITY"),
    ({"p10": True}, "TYPE"),
    ({"lead": 0}, "LEAD"),
    ({"lead": 29}, "LEAD"),
    ({"day": D}, "TARGET_DAY"),
    ({"state": ForecastState.MISSING}, "FORECAST_STATE"),
    ({"scope": replace(SCOPE, workspace="fixture-other")}, "SCOPE"),
    ({"target": "latent-demand"}, "TARGET"),
])
def test_native_row_denies_invalid_values(change, code):
    snapshot, _ = forecast()
    with fails(code):
        validate_row(replace(snapshot.rows[0], **change), snapshot.attempt.origin)


def test_snapshot_requires_complete_unique_grid_pins_and_correct_units():
    snapshot, ledger = forecast()
    registry = inputs()
    validate_snapshot(snapshot, ledger, registry)
    assert len(snapshot.rows) == 28
    assert snapshot.rows[0].p10 == Decimal("2.5")
    with fails("LEAD_GRID"):
        validate_snapshot(restamp(snapshot, snapshot.rows[1:]), ledger, registry)
    with fails("DUPLICATE_KEY"):
        validate_snapshot(restamp(snapshot, (*snapshot.rows, snapshot.rows[0])), ledger, registry)
    with fails("SNAPSHOT"):
        validate_snapshot(restamp(snapshot, (replace(snapshot.rows[0], snapshot_id="other"),
                                             *snapshot.rows[1:])), ledger, registry)
    wrong_attempt = replace(snapshot.attempt, inputs_sha256="0" * 64)
    with fails("RECEIPT_ATTEMPT"):
        validate_snapshot(replace(snapshot, attempt=wrong_attempt), ledger, registry)
    wrong_snapshot, wrong_pin = forecast(attempt=wrong_attempt)
    with fails("INPUT_PIN"):
        validate_snapshot(wrong_snapshot, wrong_pin, registry)
    with fails("CONTENT_DIGEST"):
        validate_snapshot(replace(snapshot, rows_sha256="1" * 64), ledger, registry)
    invalid_series = replace(SERIES, measurement=SERIES_N.measurement)
    invalid, invalid_pin = forecast((invalid_series,))
    with fails("UNIT_MISMATCH"):
        validate_snapshot(invalid, invalid_pin, registry)


def test_reasoned_grid_for_missing_closed_and_unranged():
    states = {(SERIES.sku, 7): ForecastState.CLOSED, (SERIES.sku, 8): ForecastState.MISSING}
    states.update({(SERIES_C.sku, lead): ForecastState.UNRANGED for lead in range(1, 29)})
    states[(SERIES_C.sku, 7)] = ForecastState.CLOSED
    registry = inputs(closed=(FUTURE,), unranged=(SERIES_C.sku,),
                      future=sale(FUTURE, state=SalesState.CLOSED, completed=None))
    snapshot, ledger = forecast((SERIES, SERIES_C), states, registry=registry)
    validate_snapshot(snapshot, ledger, registry)
    regular, ledger = forecast(registry=registry)
    with fails("FORECAST_ELIGIBILITY"):
        validate_snapshot(regular, ledger, registry)


def test_attempt_retries_schedule_revisions_and_on_time_visibility():
    first = original()
    failed = replace(first, state=RunState.FAILED, ready_at=None, published_at=None,
                     visible_at=None, visibility_ref=None, failure_code="validation-failed",
                     terminal_at=first.started_at)
    retry = replace(first, kind=AttemptKind.RETRY, attempt_id="retry", parent_id=first.attempt_id)
    assert Ledger((failed, retry)).original_view() == retry
    late = replace(retry, visible_at=DEADLINE + timedelta(minutes=1))
    assert Ledger((failed, late)).original_view() is None
    correction = replace(late, attempt_id="correction", kind=AttemptKind.CORRECTION,
                         parent_id=first.attempt_id, revision=2, config_version="config-v2",
                         started_at=first.visible_at, ready_at=DEADLINE,
                         published_at=DEADLINE)
    assert Ledger((first, correction)).original_view() == first
    assert target_day(first.origin, 28) == target_day(correction.origin, 28)
    with fails("ORIGIN_IMMUTABLE"):
        Ledger((failed, replace(retry, origin=replace(first.origin,
                                                    cutoff=CUTOFF - timedelta(minutes=1)))))
    with fails("RETRY_IMMUTABLE"):
        Ledger((failed, replace(retry, actuals_version="later-actuals")))
    with fails("ATTEMPT_CLOCK"):
        Ledger((replace(first, published_at=CUTOFF),))
    with fails("RETRY_PREDECESSOR"):
        Ledger((first, retry))
    with fails("VISIBILITY_PROOF"):
        Ledger((replace(first, visibility_ref=None),))
    with fails("FUTURE_ACTUAL"):
        Ledger((replace(first, last_closed_actual=D),))


def test_compatible_point_sums_partial_and_ineligible():
    series = (SERIES, SERIES_B, SERIES_C)
    points = {SERIES.sku: Decimal(3), SERIES_B.sku: Decimal(5)}
    snapshot, ledger = forecast(series, {(SERIES_C.sku, 7): ForecastState.MISSING}, points)
    result = p50_point_sum(snapshot, ledger, inputs(), series, 7, window=False)
    assert (result.coverage, result.included, result.eligible, result.expected,
            result.p50_point_sum) == (Coverage.PARTIAL, 2, 3, 3, Decimal(8))
    states = {(SERIES_C.sku, lead): ForecastState.UNRANGED for lead in range(1, 29)}
    registry = inputs(unranged=(SERIES_C.sku,))
    snapshot, ledger = forecast(series, states, points, registry=registry)
    result = p50_point_sum(snapshot, ledger, registry,
                           series, 7, window=False)
    assert (result.coverage, result.included, result.eligible, result.expected,
            result.p50_point_sum) == (Coverage.COMPLETE, 2, 2, 3, Decimal(8))
    assert not hasattr(result, "p10") and not hasattr(result, "p90")
    result = p50_point_sum(snapshot, ledger, registry,
                           series, 7, window=True)
    assert (result.expected, result.eligible, result.p50_point_sum) == (21, 14, Decimal(56))


def test_incompatible_units_and_missing_differ_from_zero():
    series = (SERIES, SERIES_N)
    snapshot, ledger = forecast(series)
    registry = inputs()
    result = p50_point_sum(snapshot, ledger, registry, series, 7, window=False)
    assert (result.coverage, result.p50_point_sum) == (Coverage.INCOMPATIBLE, None)
    missing, ledger = forecast(states={(SERIES.sku, 7): ForecastState.MISSING})
    result = p50_point_sum(missing, ledger, registry, (SERIES,), 7, window=False)
    assert (result.coverage, result.p50_point_sum) == (Coverage.MISSING, None)
    zero, ledger = forecast(points={SERIES.sku: Decimal(0)})
    result = p50_point_sum(zero, ledger, registry, (SERIES,), 7, window=False)
    assert (result.coverage, result.p50_point_sum) == (Coverage.COMPLETE, Decimal(0))
    empty = p50_point_sum(zero, ledger, registry, (), 7, window=False)
    assert (empty.coverage, empty.p50_point_sum) == (Coverage.NO_ELIGIBLE, None)
