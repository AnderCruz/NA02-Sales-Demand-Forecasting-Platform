"""Handwritten DS-07 cases with fixed dates and no external inputs."""

from dataclasses import replace
from datetime import UTC, date, datetime, time, timedelta
from decimal import Decimal

from na02.domain.contracts import (
    TARGET,
    VERSION,
    Adjustment,
    AdjustmentKind,
    Assortment,
    Attempt,
    AttemptKind,
    Availability,
    Cohort,
    ForecastRow,
    ForecastState,
    Manifest,
    Measurement,
    Origin,
    PlanKind,
    PricePromotion,
    Product,
    RunState,
    Sale,
    SalesState,
    Scale,
    Scope,
    Series,
    Snapshot,
    SnapshotReceipt,
    Span,
    Stock,
    Store,
    TradingDay,
    Vintage,
)
from na02.domain.forecasts import LEADS, Ledger, SnapshotRegistry
from na02.domain.inputs import Inputs, Partition, content_digest

SCOPE = Scope("fixture-workspace", "track-a", "ds-07", "literal-v1")
D = date(2026, 12, 7)
PREVIOUS = D - timedelta(days=1)
FUTURE = D + timedelta(days=7)
SPAN = Span(D - timedelta(days=30), D + timedelta(days=40))
UNIT = Measurement(Scale.SELLING, "pack", "pack-v1", "sku-pack-500g", False)
NORMALISED = Measurement(Scale.NORMALISED, "index", "index-v1", "fixture-index", True)
STORE = "fixture-store"
SERIES = Series("fixture-sku", STORE, UNIT)
SERIES_B = Series("fixture-sku-b", STORE, UNIT)
SERIES_C = Series("fixture-sku-c", STORE, UNIT)
SERIES_N = Series("fixture-sku-n", STORE, NORMALISED)


def moment(day, hour, minute=0):
    return datetime.combine(day, time(hour, minute), tzinfo=UTC)


EARLY = moment(D - timedelta(days=50), 9)
CUTOFF = moment(D, 6)
DEADLINE = moment(D, 8)
MATURE = moment(PREVIOUS, 21)
EVALUATED = moment(D + timedelta(days=35), 23)


def vintage(at=EARLY, revision=1, *, proof=True, delay=0):
    return Vintage(revision, at, at if proof else None, at + timedelta(minutes=delay),
                   at - timedelta(minutes=1), "fixture-receipt" if proof else None)


def sale(
    day=PREVIOUS, state=SalesState.OBSERVED, completed=Decimal(8), series=SERIES,
    vintage_at=None,
):
    mature = moment(day, 21) if completed is not None else None
    return Sale(SCOPE, series.sku, series.store, day, TARGET, series.measurement, state,
                completed, mature is not None, mature, vintage(vintage_at or moment(day, 22)))


def trading(day, opened=True):
    return TradingDay(SCOPE, STORE, day, "fixture-calendar", opened,
                      moment(day, 8) if opened else None, moment(day, 20), vintage())


def partition(entity, *rows, suffix="default", **changes):
    receipt = max((row.vintage.received_at for row in rows), default=EARLY)
    manifest = Manifest(SCOPE, entity, suffix, VERSION, content_digest(rows), len(rows),
                        "synthetic", "engineering-test", "own-11", "ds-07-fixture-only",
                        "fixture-review", "na02-steward", "literal-v1",
                        moment(D + timedelta(days=100), 0), vintage(receipt))
    return Partition(replace(manifest, **changes), rows)


def partitions(
    *, closed=(), unranged=(), extra=(), current=None, future=None,
):
    series = (SERIES, SERIES_B, SERIES_C, SERIES_N)
    product = tuple(Product(SCOPE, item.sku, "fixture-category", item.measurement, SPAN,
                            vintage()) for item in series)
    store = Store(SCOPE, STORE, "fixture-region", "fixture-calendar", "Europe/London",
                  SPAN, vintage())
    assortment = tuple(Assortment(SCOPE, item.sku, STORE, item.sku not in unranged, SPAN,
                                  vintage()) for item in series)
    dates = (PREVIOUS, D, *(D + timedelta(days=lead) for lead in LEADS))
    days = tuple(trading(day, day not in closed) for day in dates)
    plan = PricePromotion(SCOPE, SERIES.sku, STORE, Span(FUTURE, FUTURE + timedelta(days=1)),
                          PlanKind.ISSUED, Decimal("3.50"), True, UNIT, vintage())
    realised = replace(plan, kind=PlanKind.REALISED, gbp_per_unit=Decimal("3.75"),
                       vintage=vintage(moment(FUTURE, 22)))
    adjustments = tuple(
        Adjustment(SCOPE, SERIES.sku, STORE, event, PREVIOUS, kind, UNIT, Decimal(count),
                   vintage(MATURE))
        for event, kind, count in (
            ("fixture-return", AdjustmentKind.RETURN, "2"),
            ("fixture-cancel", AdjustmentKind.CANCELLATION, "1"),
            ("fixture-void", AdjustmentKind.VOID, "1"),
        )
    )
    return (
        partition("product", *product), partition("store", store),
        partition("assortment", *assortment), partition("trading-day", *days),
        partition("price-promotion", plan, suffix="issued"),
        partition("price-promotion", realised, suffix="realised"),
        partition("sale", current or sale(), suffix="initial"),
        partition("sale", future or sale(FUTURE), suffix="future"),
        partition("adjustment", *adjustments),
        *extra,
    )


def inputs(**kwargs):
    return Inputs(SCOPE, partitions(**kwargs), EVALUATED)


def original(registry=None):
    registry = registry or inputs()
    origin = Origin(SCOPE, "fixture-origin", "fixture-cohort", "Europe/London", D,
                    moment(D, 7), CUTOFF, DEADLINE, TARGET, "london-test-policy")
    return Attempt(origin, "fixture-attempt", None, 1, AttemptKind.ORIGINAL,
                   RunState.VISIBLE, moment(D, 6), moment(D, 7, 25), moment(D, 7, 30),
                   moment(D, 7, 35), "fixture-readback", None, None, registry.fingerprint(CUTOFF),
                   "dataset-v1", "manual-v1",
                   "config-v1", "actuals-v1", PREVIOUS)


def restamp(snapshot, rows):
    return replace(snapshot, rows=tuple(rows), rows_sha256=content_digest(tuple(rows)))


def receipt_for(snapshot_id, attempt, cohort, rows):
    return SnapshotReceipt(snapshot_id, VERSION, attempt.attempt_id, attempt.revision,
                           content_digest((cohort,)), content_digest(tuple(rows)),
                           "fixture-snapshot-receipt")


def forecast(series=(SERIES,), states=None, points=None, attempt=None, registry=None,
             ledger=None, snapshot_id="fixture-snapshot", *, flat=False):
    attempt = attempt or original(registry)
    cohort = Cohort(VERSION, attempt.origin, series)
    rows = []
    states = states or {}
    points = points or {}
    for item in series:
        for lead in LEADS:
            state = states.get((item.sku, lead), ForecastState.PROVIDED)
            point = points.get(item.sku, Decimal(3))
            values = (None, None, None)
            if state is ForecastState.PROVIDED:
                values = (point, point, point) if flat else (
                    max(Decimal(0), point - Decimal("0.5")), point, point + Decimal("0.5"),
                )
            rows.append(ForecastRow(SCOPE, snapshot_id, item, TARGET,
                                    attempt.origin.day + timedelta(days=lead), lead,
                                    state, None if state is ForecastState.PROVIDED else state.value,
                                    *values))
    receipt = receipt_for(snapshot_id, attempt, cohort, rows)
    binding = SnapshotRegistry(cohort, ledger or Ledger((attempt,)), (receipt,))
    snapshot = Snapshot(snapshot_id, attempt, VERSION, "", series, ())
    return restamp(snapshot, rows), binding


def evidence(state):
    if state is Availability.UNKNOWN:
        return Stock(SCOPE, SERIES.sku, STORE, PREVIOUS, state, None, None, None, None,
                     None, None, vintage(MATURE))
    available_count = {Availability.FULL: 12, Availability.PARTIAL: 4,
                       Availability.UNAVAILABLE: 0}[state]
    return Stock(SCOPE, SERIES.sku, STORE, PREVIOUS, state, moment(PREVIOUS, 8),
                 moment(PREVIOUS, 20), 12, 12, available_count, "fixture-mask", vintage(MATURE))
