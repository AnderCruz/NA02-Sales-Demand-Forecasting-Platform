"""Admission, scoped referential integrity and point-in-time inputs."""

import json
from dataclasses import asdict, dataclass, is_dataclass
from datetime import UTC, date, datetime
from decimal import Decimal
from hashlib import sha256
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from .contracts import (
    TARGET,
    VERSION,
    ActualSelection,
    ActualState,
    Adjustment,
    Assortment,
    Availability,
    ForecastState,
    Manifest,
    Measurement,
    PlanKind,
    PricePromotion,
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
    Violation,
    decimal_text,
    digest,
    identifier,
    quantity,
    require,
    shape,
)


def _wire(value: object) -> object:
    if is_dataclass(value):
        return asdict(value)
    if isinstance(value, datetime):
        shape(value, datetime)
        return value.astimezone(UTC).isoformat()
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, Decimal):
        return decimal_text(value)
    raise TypeError("Unsupported contract value")


def canonical_bytes(value: object) -> bytes:
    """Encode a validated native value using canonical instant and decimal identity."""
    return json.dumps(value, sort_keys=True, default=_wire, ensure_ascii=True,
                      allow_nan=False, separators=(",", ":")).encode("ascii")


def content_digest(records: tuple) -> str:
    """Fingerprint the ordered canonical JSON lines supplied for admission."""
    hash_value = sha256()
    for row in records:
        hash_value.update(canonical_bytes(row) + b"\n")
    return hash_value.hexdigest()


def utc(value: datetime) -> datetime:
    return value.astimezone(UTC)


def zone(value: str) -> ZoneInfo:
    try:
        return ZoneInfo(value)
    except (ValueError, ZoneInfoNotFoundError):
        raise Violation("TIMEZONE") from None


def validate_scope(scope: Scope) -> None:
    shape(scope, Scope)
    for name in (scope.workspace, scope.release):
        identifier(name)
    require(scope.track == "track-a" and scope.source == "ds-07", "SCOPE_AUTHORITY")


def validate_vintage(vintage: Vintage) -> None:
    shape(vintage, Vintage)
    require(vintage.revision >= 1, "REVISION")
    require(
        utc(vintage.revised_at) <= utc(vintage.published_at) <= utc(vintage.received_at),
        "VINTAGE_CHRONOLOGY",
    )
    require((vintage.proven_at is None) == (vintage.proof_ref is None), "PROOF_PAIR")
    if vintage.proven_at is not None:
        identifier(vintage.proof_ref)
        require(utc(vintage.published_at) <= utc(vintage.proven_at), "VINTAGE_CHRONOLOGY")


def available(vintage: Vintage, cutoff: datetime) -> bool:
    validate_vintage(vintage)
    shape(cutoff, datetime)
    return vintage.proven_at is not None and max(
        utc(vintage.proven_at), utc(vintage.received_at)
    ) <= utc(cutoff)


def validate_measurement(measurement: Measurement) -> None:
    shape(measurement, Measurement)
    for name in (measurement.unit, measurement.unit_version, measurement.basis):
        identifier(name)


def _span(span: Span) -> None:
    require(span.end is None or span.start < span.end, "EFFECTIVE_RANGE")


def contains(span: Span, day: date) -> bool:
    return span.start <= day and (span.end is None or day < span.end)


def _overlap(left: Span, right: Span) -> bool:
    return (left.end is None or right.start < left.end) and (
        right.end is None or left.start < right.end
    )


ENTITIES = {
    "product": Product,
    "store": Store,
    "assortment": Assortment,
    "trading-day": TradingDay,
    "price-promotion": PricePromotion,
    "sale": Sale,
    "adjustment": Adjustment,
    "stock": Stock,
}


def validate_manifest(manifest: Manifest, records: tuple, at: datetime) -> None:
    """Admit exact fixture partitions under the single approved source policy."""
    shape(manifest, Manifest)
    shape(at, datetime)
    validate_scope(manifest.scope)
    require(manifest.version == VERSION, "SCHEMA_VERSION")
    require(manifest.entity in ENTITIES, "ENTITY")
    require(
        (manifest.evidence, manifest.purpose, manifest.authority, manifest.rights_ref)
        == ("synthetic", "engineering-test", "own-11", "ds-07-fixture-only"),
        "PURPOSE_AUTHORITY",
    )
    for name in (manifest.partition, manifest.retention_ref, manifest.steward, manifest.scenario):
        identifier(name)
    require(
        (manifest.retention_ref, manifest.steward) == ("fixture-review", "na02-steward"),
        "RETENTION_AUTHORITY",
    )
    require(manifest.scope.release == manifest.scenario, "SCENARIO_VERSION")
    digest(manifest.sha256)
    require(available(manifest.vintage, at), "AS_OF")
    require(utc(at) < utc(manifest.expires_at), "EXPIRED")
    require(type(records) is tuple and manifest.record_count == len(records), "ROW_COUNT")
    for row in records:
        validate_record(row, ENTITIES[manifest.entity], manifest.scope)
        require(utc(row.vintage.received_at) <= utc(manifest.vintage.received_at),
                "PARTITION_RECEIPT")
    require(content_digest(records) == manifest.sha256, "CONTENT_DIGEST")


def _validate_sale(sale: Sale) -> None:
    require(sale.target == TARGET, "TARGET")
    measured = sale.state in (SalesState.OBSERVED, SalesState.ZERO)
    require((sale.completed is not None) == measured, "SALES_STATE")
    if measured:
        require(sale.reconciled and sale.mature_at is not None, "SALES_COVERAGE")
        quantity(sale.completed, fractional=sale.measurement.fractional_actual)
        require((sale.completed == 0) == (sale.state is SalesState.ZERO), "SALES_STATE")
    else:
        require(not sale.reconciled and sale.mature_at is None, "SALES_COVERAGE")


def _validate_stock(stock: Stock) -> None:
    if stock.state is Availability.UNKNOWN:
        require(
            all(value is None for value in (
                stock.window_start, stock.window_end, stock.expected_intervals,
                stock.observed_intervals, stock.available_intervals, stock.mask_ref,
            )),
            "STOCK_EVIDENCE",
        )
        return
    require(
        stock.window_start is not None and stock.window_end is not None
        and utc(stock.window_start) < utc(stock.window_end) and stock.mask_ref is not None
        and stock.expected_intervals is not None and stock.observed_intervals is not None
        and stock.available_intervals is not None,
        "STOCK_EVIDENCE",
    )
    identifier(stock.mask_ref)
    expected, observed, in_stock = (
        stock.expected_intervals, stock.observed_intervals, stock.available_intervals
    )
    require(0 <= in_stock <= observed <= expected and observed > 0, "STOCK_COUNTS")
    if stock.state is Availability.FULL:
        require(in_stock == observed == expected, "STOCK_STATE")
    elif stock.state is Availability.UNAVAILABLE:
        require(in_stock == 0 and observed == expected, "STOCK_STATE")
    else:
        require(0 < in_stock < observed, "STOCK_STATE")


def validate_record(row: object, record: type, scope: Scope) -> None:
    require(record in ENTITIES.values(), "ENTITY")
    shape(row, record)
    validate_scope(scope)
    require(row.scope == scope, "SCOPE")
    validate_vintage(row.vintage)
    for field in ("sku", "store", "category", "region", "event", "calendar"):
        if hasattr(row, field):
            identifier(getattr(row, field))
    if hasattr(row, "validity"):
        _span(row.validity)
    if hasattr(row, "measurement"):
        validate_measurement(row.measurement)
    if isinstance(row, Store):
        zone(row.timezone)
    elif isinstance(row, TradingDay):
        require(row.is_open == (row.opens_at is not None), "TRADING_STATE")
        if row.opens_at is not None:
            require(utc(row.opens_at) < utc(row.closes_at), "TRADING_CLOCK")
    elif isinstance(row, PricePromotion) and row.gbp_per_unit is not None:
        require(row.measurement.scale is Scale.SELLING, "UNIT_MISMATCH")
        quantity(row.gbp_per_unit)
    elif isinstance(row, Sale):
        _validate_sale(row)
    elif isinstance(row, Adjustment):
        quantity(row.amount, fractional=row.measurement.fractional_actual)
        require(row.amount > 0, "QUANTITY")
    elif isinstance(row, Stock):
        _validate_stock(row)


def latest(records: tuple, cutoff: datetime):
    """Select the newest eligible revision of one checked logical key."""
    eligible = [row for row in records if available(row.vintage, cutoff)]
    return max(eligible, key=lambda row: row.vintage.revision, default=None)


def _grain(row: object) -> tuple:
    if isinstance(row, Product):
        return (row.sku,)
    if isinstance(row, Store):
        return (row.store,)
    if isinstance(row, TradingDay):
        return (row.store, row.day)
    if isinstance(row, Adjustment):
        return (row.event,)
    if isinstance(row, PricePromotion):
        return (row.sku, row.store, row.kind)
    if isinstance(row, Assortment):
        return (row.sku, row.store)
    return (row.sku, row.store, row.day)


def _check_keys(records: tuple) -> None:
    groups = {}
    for row in records:
        span = getattr(row, "validity", None)
        key = (_grain(row), span)
        revisions = groups.setdefault(key, {})
        require(row.vintage.revision not in revisions, "DUPLICATE_KEY")
        revisions[row.vintage.revision] = row
    for (grain, span), revisions in groups.items():
        published = [
            utc(revisions[rev].vintage.published_at) for rev in sorted(revisions)
        ]
        require(published == sorted(published) and len(set(published)) == len(published),
                "REVISION_ORDER")
        if span is not None:
            require(
                not any(other_grain == grain and other != span and _overlap(span, other)
                        for other_grain, other in groups),
                "EFFECTIVE_OVERLAP",
            )


@dataclass(frozen=True)
class Partition:
    manifest: Manifest
    records: tuple


class Inputs:
    """An admitted synthetic registry with validated effective joins."""

    def __init__(self, scope: Scope, partitions: tuple[Partition, ...], at: datetime):
        validate_scope(scope)
        shape(at, datetime)
        self.scope = scope
        self._admitted_at = utc(at)
        self._receipts = {}
        self._manifests = tuple(partition.manifest for partition in partitions)
        self._rows = {entity: () for entity in ENTITIES}
        seen = set()
        for partition in partitions:
            manifest, records = partition.manifest, partition.records
            require(manifest.scope == scope, "SCOPE")
            key = (manifest.entity, manifest.partition)
            require(key not in seen, "DUPLICATE_PARTITION")
            seen.add(key)
            validate_manifest(manifest, records, at)
            self._rows[manifest.entity] += records
            self._receipts.update((id(row), manifest) for row in records)
        for records in self._rows.values():
            _check_keys(records)
        for entity in ("assortment", "trading-day", "price-promotion", "sale", "adjustment", "stock"):
            for row in self._rows[entity]:
                receipt = self._receipts[id(row)].vintage
                milestones = (
                    row.vintage.received_at, row.vintage.proven_at,
                    receipt.received_at, receipt.proven_at,
                )
                known_at = max(utc(value) for value in milestones if value is not None)
                self._join(row, min(known_at, self._admitted_at))

    def fingerprint(self, cutoff: datetime) -> str:
        shape(cutoff, datetime)
        require(utc(cutoff) <= self._admitted_at, "AS_OF")
        return content_digest(tuple(
            item for item in sorted(self._manifests, key=lambda p: (p.entity, p.partition))
            if utc(cutoff) < utc(item.expires_at) and available(item.vintage, cutoff)
        ))

    def has_actual(self, day: date, cutoff: datetime) -> bool:
        keys = {(row.sku, row.store) for row in self._rows["sale"] if row.day == day}
        return any(self.actual(sku, store, day, cutoff) is not None for sku, store in keys)

    def _at(self, entity: str, grain: tuple, day: date, cutoff: datetime):
        shape(day, date)
        shape(cutoff, datetime)
        require(utc(cutoff) <= self._admitted_at, "AS_OF")
        require(entity in ENTITIES, "ENTITY")
        records = tuple(
            row for row in self._rows[entity]

            if _grain(row) == grain
            and utc(cutoff) < utc(self._receipts[id(row)].expires_at)
            and available(self._receipts[id(row)].vintage, cutoff)
            and (not hasattr(row, "day") or row.day == day)
            and (not hasattr(row, "validity") or contains(row.validity, day))
        )
        return latest(records, cutoff)

    def _resolved(self, entity: str, grain: tuple, day: date, cutoff: datetime):
        result = self._at(entity, grain, day, cutoff)
        require(result is not None, "REFERENCE")
        return result

    def _joins_for_day(self, row: object, day: date, cutoff: datetime) -> None:
        store = self._resolved("store", (row.store,), day, cutoff)
        if hasattr(row, "sku"):
            product = self._resolved("product", (row.sku,), day, cutoff)
            if hasattr(row, "measurement"):
                require(product.measurement == row.measurement, "UNIT_MISMATCH")
        if isinstance(row, TradingDay):
            require(store.calendar == row.calendar, "CALENDAR")
            tz = zone(store.timezone)
            require(
                row.closes_at.astimezone(tz).date() == day
                and (row.opens_at is None or row.opens_at.astimezone(tz).date() == day),
                "TRADING_CLOCK",
            )
        if isinstance(row, (Sale, Stock)):
            calendar = self._resolved("trading-day", (row.store, day), day, cutoff)
            assortment = self._resolved("assortment", (row.sku, row.store), day, cutoff)
            if isinstance(row, Sale):
                if not calendar.is_open:
                    require(row.state is SalesState.CLOSED, "SALES_ELIGIBILITY")
                elif not assortment.ranged:
                    require(row.state is SalesState.UNRANGED, "SALES_ELIGIBILITY")
                else:
                    require(row.state not in (SalesState.CLOSED, SalesState.UNRANGED),
                            "SALES_ELIGIBILITY")
                if row.mature_at is not None:
                    require(
                        utc(calendar.closes_at) <= utc(row.mature_at)
                        <= utc(row.vintage.published_at), "ACTUAL_MATURITY",
                    )
            if isinstance(row, Stock) and row.state is not Availability.UNKNOWN:
                require(
                    calendar.is_open and assortment.ranged
                    and utc(calendar.opens_at) <= utc(row.window_start)
                    < utc(row.window_end) <= utc(calendar.closes_at)
                    and utc(row.window_end) <= utc(row.vintage.published_at),
                    "STOCK_WINDOW",
                )
                if row.state in (Availability.FULL, Availability.UNAVAILABLE):
                    require(utc(row.window_start) == utc(calendar.opens_at)
                            and utc(row.window_end) == utc(calendar.closes_at), "STOCK_WINDOW")

    def _join(self, row: object, cutoff: datetime) -> None:
        if not hasattr(row, "validity"):
            self._joins_for_day(row, row.day, cutoff)
            return
        # Recheck at every boundary that could change a parent before this span ends.
        boundaries = {row.validity.start}
        for parent in self._rows["store"] + self._rows["product"]:
            for boundary in (parent.validity.start, parent.validity.end):
                if boundary is not None and contains(row.validity, boundary):
                    boundaries.add(boundary)
        for day in sorted(boundaries):
            self._joins_for_day(row, day, cutoff)

    def actual_selection(
        self, sku: str, store: str, day: date, cutoff: datetime,
    ) -> ActualSelection:
        calendar = self._at("trading-day", (store, day), day, cutoff)
        assortment = self._at("assortment", (sku, store), day, cutoff)
        row = self._at("sale", (sku, store, day), day, cutoff)
        if row is not None:
            self._join(row, cutoff)
        if (calendar is not None and not calendar.is_open) or (
            assortment is not None and not assortment.ranged
        ):
            return ActualSelection(ActualState.INELIGIBLE, row)
        if row is None:
            provisional = any(
                (item.sku, item.store, item.day) == (sku, store, day)
                and available(self._receipts[id(item)].vintage, cutoff)
                and utc(cutoff) < utc(self._receipts[id(item)].expires_at)
                and utc(item.vintage.received_at) <= utc(cutoff)
                for item in self._rows["sale"]
            )
            if provisional or calendar is None or assortment is None:
                return ActualSelection(ActualState.UNPROVEN, None)
            return ActualSelection(ActualState.MISSING, None)
        if row.state is SalesState.MISSING:
            return ActualSelection(ActualState.MISSING, row)
        if row.completed is None:
            return ActualSelection(ActualState.INELIGIBLE, row)
        location = self._resolved("store", (store,), day, cutoff)
        if day >= cutoff.astimezone(zone(location.timezone)).date() or (
            utc(row.mature_at) > utc(cutoff)
        ):
            return ActualSelection(ActualState.IMMATURE, row)
        return ActualSelection(ActualState.ELIGIBLE, row)

    def actual(self, sku: str, store: str, day: date, cutoff: datetime) -> Sale | None:
        selection = self.actual_selection(sku, store, day, cutoff)
        return selection.actual if selection.state is ActualState.ELIGIBLE else None

    def issued_plan(self, sku: str, store: str, day: date, cutoff: datetime):
        row = self._at("price-promotion", (sku, store, PlanKind.ISSUED), day, cutoff)
        if row is not None:
            self._join(row, cutoff)
        return row

    def forecast_eligibility(
        self, series: Series, day: date, cutoff: datetime, timezone: str,
    ) -> ForecastState | None:
        product = self._at("product", (series.sku,), day, cutoff)
        store = self._at("store", (series.store,), day, cutoff)
        if product is None or store is None:
            return None
        require(series.measurement == product.measurement, "UNIT_MISMATCH")
        require(store.timezone == timezone, "CALENDAR")
        calendar = self._at("trading-day", (series.store, day), day, cutoff)
        assortment = self._at("assortment", (series.sku, series.store), day, cutoff)
        if calendar is None:
            return None
        self._join(calendar, cutoff)
        if not calendar.is_open:
            return ForecastState.CLOSED
        if assortment is None:
            return None
        if not assortment.ranged:
            return ForecastState.UNRANGED
        return ForecastState.PROVIDED

    def adjustment(self, event: str, day: date, cutoff: datetime) -> Adjustment | None:
        row = self._at("adjustment", (event,), day, cutoff)
        if row is None:
            return None
        store = self._resolved("store", (row.store,), day, cutoff)
        if day >= cutoff.astimezone(zone(store.timezone)).date():
            return None
        self._join(row, cutoff)
        return row

    def stock(self, sku: str, store: str, day: date, cutoff: datetime) -> Stock | None:
        row = self._at("stock", (sku, store, day), day, cutoff)
        if row is None:
            return None
        location = self._resolved("store", (store,), day, cutoff)
        if day >= cutoff.astimezone(zone(location.timezone)).date():
            return None
        self._join(row, cutoff)
        return row


def observed_target(sale: Sale) -> Decimal | None:
    validate_record(sale, Sale, sale.scope)
    return sale.completed


def censored(stock: Stock | None) -> bool | None:
    """Return an observed stockout flag. Unknown evidence stays unknown."""
    if stock is None:
        return None
    validate_record(stock, Stock, stock.scope)
    if stock.state is Availability.UNKNOWN:
        return None
    return stock.state in (Availability.PARTIAL, Availability.UNAVAILABLE)


def guard_evidence(evidence: str, purpose: str, split: str) -> None:
    require(type(evidence) is type(purpose) is type(split) is str, "TYPE")
    require(split not in ("provider-eval", "final-holdout"), "WITHHELD_SPLIT")
    require(
        (evidence, purpose) == ("synthetic", "engineering-test") and split == "fixture",
        "EVIDENCE_PURPOSE",
    )
