"""Deterministic OWN-29 cases. No files, external services or real observations."""

from datetime import UTC, date, datetime, time, timedelta
from decimal import Decimal

from na02.domain.contracts import (
    TARGET,
    VERSION,
    Assortment,
    Availability,
    Manifest,
    Measurement,
    Origin,
    Product,
    Sale,
    SalesState,
    Scale,
    Scope,
    Series,
    Span,
    Stock,
    Store,
    TradingDay,
    Vintage,
)
from na02.domain.inputs import Inputs, Partition, canonical_bytes, content_digest
from na02.seasonal_naive import evaluate, summarise

START = date(2024, 1, 1)
SCOPE = Scope("own29-fixture", "track-a", "ds-07", "weekday-v1")
UNIT = Measurement(Scale.SELLING, "pack", "pack-v1", "fixture-pack", False)
SERIES = Series("sku-01", "shop-01", UNIT)
SKU, SHOP = SERIES.sku, SERIES.store


def day(n: int) -> date:
    return START + timedelta(days=n - 1)


def at(n: int, hour: int) -> datetime:
    return datetime.combine(day(n), time(hour), UTC)


def stamp(ts: datetime, receipt: datetime | None = None) -> Vintage:
    return Vintage(1, ts, ts, receipt or ts, ts, "fixture-proof")


EARLY = stamp(at(0, 0))
AS_OF = at(197, 9)
DEFAULT_RECEIPT = at(141, 0)
ORIGINS = tuple(
    Origin(SCOPE, f"origin-{n}", "frozen", "UTC", day(n), at(n, 7),
           at(n, 6), at(n, 8), TARGET, "fixed-utc")
    for n in (140, 147, 154, 161, 168)
)


def partition(entity: str, name: str, rows: tuple) -> Partition:
    arrived = max(row.vintage.received_at for row in rows)
    # The v0.2 manifest retains the original synthetic source policy.
    manifest = Manifest(
        SCOPE, entity, name, VERSION, content_digest(rows), len(rows),
        "synthetic", "engineering-test", "own-11", "ds-07-fixture-only",
        "fixture-review", "na02-steward", SCOPE.release, at(210, 0), stamp(arrived),
    )
    return Partition(manifest, rows)


def registry(*, overrides: dict[int, int] | None = None,
             receipt: datetime = DEFAULT_RECEIPT) -> Inputs:
    span = Span(START, day(197))  # Exclusive end of the 196-day calendar.
    calendar = tuple(
        TradingDay(SCOPE, SHOP, day(n), "calendar", True, at(n, 8), at(n, 20), EARLY)
        for n in range(1, 197)
    )
    parts = [
        partition("store", "shops", (
            Store(SCOPE, SHOP, "region", "calendar", "UTC", span, EARLY),
        )),
        partition("product", "items", (Product(SCOPE, SKU, "category", UNIT, span, EARLY),)),
        partition("assortment", "range", (Assortment(SCOPE, SKU, SHOP, True, span, EARLY),)),
        partition("trading-day", "calendar", calendar),
    ]
    for n in range(1, 197):
        week, weekday = divmod(n - 1, 7)
        if n in (134, 142, 196) or (weekday == 2 and n <= 168):
            continue
        value = (week + 1) * 10 + weekday
        if weekday == 3:
            value = 0 if n > 137 else 9
        amount = Decimal((overrides or {}).get(n, value))
        sale = Sale(
            SCOPE, SKU, SHOP, day(n), TARGET, UNIT,
            SalesState.OBSERVED if amount else SalesState.ZERO,
            amount, True, at(n, 21), stamp(at(n, 22), receipt if n == 135 else None),
        )
        parts.append(partition("sale", f"daily-{n}", (sale,)))
        if n in (138, 145):
            stock = Stock(
                SCOPE, SKU, SHOP, day(n), Availability.PARTIAL, at(n, 8), at(n, 20),
                12, 12, 7, "fixture-mask", stamp(at(n, 22)),
            )
            parts.append(partition("stock", f"stock-{n}", (stock,)))
    return Inputs(SCOPE, tuple(parts), AS_OF)


def report() -> bytes:
    inputs = registry()
    pairs = evaluate(inputs, SERIES, ORIGINS, START, AS_OF)
    dates = len({row.reference.day for row in pairs})
    return canonical_bytes({
        "exercise": "own29-v1",
        "purpose": "synthetic-engineering-only",
        "series": SERIES,
        "origins": ORIGINS,
        "first_date": START,
        "scored_as_of": AS_OF,
        "manifest_sha256": inputs.fingerprint(AS_OF),
        "distinct_targets": dates,
        "repeated_occurrences": len(pairs) - dates,
        "overall": summarise(pairs),
        "by_lead": [
            {"lead": lead, **summarise(tuple(p for p in pairs if p.reference.lead == lead))}
            for lead in range(1, 29)
        ],
        "pairs": pairs,
    }) + b"\n"


if __name__ == "__main__":
    import sys

    sys.stdout.buffer.write(report())
