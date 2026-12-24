"""DS-07 source readiness v1. Only deterministic engineering fixtures are in scope."""

from collections import Counter
from dataclasses import dataclass, replace
from datetime import UTC, date, datetime, time, timedelta
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256

from na02.domain.contracts import (
    TARGET,
    VERSION,
    ActualState,
    Adjustment,
    AdjustmentKind,
    Assortment,
    Availability,
    Manifest,
    Measurement,
    Product,
    Sale,
    SalesState,
    Scale,
    Scope,
    Span,
    Stock,
    Store,
    TradingDay,
    Vintage,
    require,
)
from na02.domain.inputs import (
    Inputs,
    Partition,
    canonical_bytes,
    censored,
    content_digest,
)

SCOPE = Scope("fixture-workspace", "track-a", "ds-07", "readiness-v1")
RULE = "prior-mature-v1"
UNIT = Measurement(Scale.SELLING, "pack", "pack-v1", "sku-pack-500g", False)
START = date(2024, 1, 1)
DAYS = 196
STORES = ("store-a", "store-b")
SKUS = ("sku-1", "sku-2", "sku-3")
SERIES = tuple((store, sku) for store in STORES for sku in SKUS)
KEYS = tuple((n, *pair) for n in range(1, DAYS + 1) for pair in SERIES)
DIAGNOSTIC = 133
CALENDAR = "fixture-calendar"
RETURN = "fixture-return"


def trading_date(n: int) -> date:
    return START + timedelta(days=n - 1)


def moment(n: int, hour: int = 6) -> datetime:
    return datetime.combine(trading_date(n), time(hour), tzinfo=UTC)


def stamp(at: datetime, revision: int = 1) -> Vintage:
    return Vintage(revision, at, at, at, at - timedelta(minutes=1), "fixture-receipt")


EARLY = stamp(moment(0))
PERIOD = Span(START, trading_date(DAYS + 1))
ISSUES = (moment(140), moment(147))
REVIEW_AT = moment(DAYS + 1)


def partition(entity: str, name: str, rows: tuple) -> Partition:
    """Bind a receipt to its exact ordered content. Never backdate a batch."""
    require(bool(rows), "EMPTY_PARTITION")
    received = max(row.vintage.received_at for row in rows)
    manifest = Manifest(
        SCOPE, entity, name, VERSION, content_digest(rows), len(rows), "synthetic",
        "engineering-test", "own-11", "ds-07-fixture-only", "fixture-review",
        "na02-steward", SCOPE.release, moment(201), stamp(received),
    )
    return Partition(manifest, rows)


def _masters() -> tuple[Partition, ...]:
    products = tuple(Product(SCOPE, s, "pantry", UNIT, PERIOD, EARLY) for s in SKUS)
    stores = tuple(Store(SCOPE, s, "region", CALENDAR, "UTC", PERIOD, EARLY) for s in STORES)
    ranges = []
    for store, sku in SERIES:
        if (store, sku) == SERIES[4]:
            for start, end, ranged in ((1, 128, True), (128, 129, False), (129, 197, True)):
                span = Span(trading_date(start), trading_date(end))
                ranges.append(Assortment(SCOPE, sku, store, ranged, span, EARLY))
        else:
            ranges.append(Assortment(SCOPE, sku, store, True, PERIOD, EARLY))
    calendar = []
    for n in range(1, DAYS + 1):
        for store in STORES:
            opened = (store, n) != (STORES[0], 126)
            calendar.append(TradingDay(
                SCOPE, store, trading_date(n), CALENDAR, opened,
                moment(n, 8) if opened else None, moment(n, 20), EARLY,
            ))
    return (
        partition("product", "products", products),
        partition("store", "stores", stores),
        partition("assortment", "ranges", tuple(ranges)),
        partition("trading-day", "calendar", tuple(calendar)),
    )


def _sale(n: int, i: int) -> Sale:
    store, sku = SERIES[i]
    units = 2 + i + (n - 1) % 7
    if n == DIAGNOSTIC:
        units = (0, 6, 12, 9, 0, 3)[i]
    state = SalesState.OBSERVED if units else SalesState.ZERO
    if n == 126 and store == STORES[0]:
        state = SalesState.CLOSED
    elif (n, i) == (128, 4):
        state = SalesState.UNRANGED
    elif (n, i) == (130, 5):
        state = SalesState.MISSING
    measured = state in (SalesState.OBSERVED, SalesState.ZERO)
    vintage = stamp(moment(n, 22))
    if (n, i) == (DIAGNOSTIC, 3):
        vintage = replace(vintage, received_at=moment(143, 9))
    return Sale(
        SCOPE, sku, store, trading_date(n), TARGET, UNIT, state,
        Decimal(units) if measured else None, measured, moment(n, 21) if measured else None,
        vintage,
    )


def _stock(n: int, i: int) -> Stock:
    store, sku = SERIES[i]
    state = Availability.FULL
    if n == DIAGNOSTIC:
        state = {2: Availability.UNKNOWN, 4: Availability.UNAVAILABLE,
                 5: Availability.PARTIAL}.get(i, state)
    evidence = (None,) * 6
    if state != Availability.UNKNOWN:
        count = {Availability.UNAVAILABLE: 0, Availability.PARTIAL: 4}.get(state, 12)
        evidence = (moment(n, 8), moment(n, 20), 12, 12, count, "hourly-mask")
    return Stock(SCOPE, sku, store, trading_date(n), state, *evidence, stamp(moment(n, 21)))


def fixture() -> tuple[Partition, ...]:
    """Generate independent receipts for stock, same-day sales and delayed sales."""
    parts = list(_masters())
    for n in range(1, DAYS + 1):
        sales = []
        stocks = []
        for i in range(len(SERIES)):
            sale = _sale(n, i)
            if sale.vintage.received_at.date() != sale.day:
                parts.append(partition("sale", "late-b1", (sale,)))
            else:
                sales.append(sale)
            if sale.state not in (SalesState.CLOSED, SalesState.UNRANGED):
                stocks.append(_stock(n, i))
        parts.append(partition("sale", f"sales-{n:03d}", tuple(sales)))
        parts.append(partition("stock", f"stock-{n:03d}", tuple(stocks)))
    event = Adjustment(
        SCOPE, SKUS[1], STORES[0], RETURN, trading_date(DIAGNOSTIC),
        AdjustmentKind.RETURN, UNIT, Decimal(2), stamp(moment(DIAGNOSTIC, 22)),
    )
    parts.append(partition("adjustment", "returns", (event,)))
    return tuple(parts)


@dataclass(frozen=True)
class Cell:
    n: int
    store: str
    sku: str
    source: str | None = None
    evidence: str = "not-due"
    gross: Decimal | None = None
    stock: str | None = None
    constrained: bool | None = None
    intervals: int | None = None
    received: datetime | None = None
    returned: Decimal | None = None

    @property
    def reason(self) -> str:
        if self.evidence in ("eligible", "ineligible", "missing") and self.source:
            return self.source
        return "no-receipt" if self.evidence == "missing" else self.evidence


@dataclass(frozen=True)
class Summary:
    expected: int
    observed: int
    zeroes: int
    total: Decimal

    @property
    def mean(self) -> Fraction | None:
        return Fraction(self.total) / self.observed if self.observed else None


def summarise(cells: tuple[Cell, ...]) -> Summary:
    quantities = [c.gross for c in cells if c.gross is not None]
    # Selling packs are integral under the fixture contract. Sum without context rounding.
    require(all(q == int(q) for q in quantities), "FRACTIONAL_PACK")
    return Summary(len(cells), len(quantities), quantities.count(0),
                   Decimal(sum(map(int, quantities))))


@dataclass(frozen=True)
class View:
    cutoff: datetime
    inputs: str
    rows: tuple[Cell, ...]

    def __post_init__(self) -> None:
        require(tuple((c.n, c.store, c.sku) for c in self.rows) == KEYS, "PANEL_KEYS")

    def day(self, n: int = DIAGNOSTIC) -> tuple[Cell, ...]:
        require(1 <= n <= DAYS, "PANEL_DAY")
        return self.rows[(n - 1) * len(SERIES):n * len(SERIES)]

    @property
    def reasons(self) -> dict[str, int]:
        return dict(sorted(Counter(c.reason for c in self.rows).items()))

    @property
    def digest(self) -> str:
        identity = (SCOPE, RULE, TARGET, VERSION, UNIT, START, self.cutoff, self.inputs)
        return sha256(canonical_bytes((*identity, content_digest(self.rows)))).hexdigest()


def snapshot(registry: Inputs, cutoff: datetime) -> View:
    """Resolve only prior dates. All later positions are empty calendar keys."""
    require(registry.scope == SCOPE and cutoff in ISSUES, "PANEL_SCOPE")
    cutoff = cutoff.astimezone(UTC)
    fingerprint = registry.fingerprint(cutoff)
    cells = []
    event = registry.adjustment(RETURN, trading_date(DIAGNOSTIC), cutoff)
    for n, store, sku in KEYS:
        day = trading_date(n)
        if day >= cutoff.date():
            cells.append(Cell(n, store, sku))
            continue
        choice = registry.actual_selection(sku, store, day, cutoff)
        row = choice.actual
        require(row is None or row.measurement == UNIT, "UNIT_MISMATCH")
        require(row is None or row.state != SalesState.INVALID, "INVALID_SALE")
        stock = registry.stock(sku, store, day, cutoff)
        quantity = row.completed if choice.state == ActualState.ELIGIBLE else None
        returned = None
        if event and (event.sku, event.store, event.day) == (sku, store, day):
            require(event.measurement == UNIT and event.kind == AdjustmentKind.RETURN,
                    "RETURN_MISMATCH")
            returned = event.amount
        cells.append(Cell(
            n, store, sku, row.state.value if row else None, choice.state.value,
            quantity, stock.state.value if stock else None, censored(stock),
            stock.available_intervals if stock else None,
            row.vintage.received_at if row else None, returned,
        ))
    return View(cutoff, fingerprint, tuple(cells))
