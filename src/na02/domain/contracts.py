"""Typed v0.2 contracts independent of storage and transport."""

import re
from dataclasses import dataclass, fields, is_dataclass
from datetime import UTC, date, datetime
from decimal import Decimal
from enum import StrEnum
from types import UnionType
from typing import get_args, get_origin, get_type_hints

VERSION = "0.2"
TARGET = "gross-observed-sales-v1"
IDENTIFIER = r"^[a-z][a-z0-9_-]{0,63}$"
DIGEST = r"^[0-9a-f]{64}$"


class Violation(ValueError):
    """Stable failure code with no record values or paths."""

    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


def require(condition: bool, code: str) -> None:
    if not condition:
        raise Violation(code)


def identifier(value: str) -> None:
    require(re.fullmatch(IDENTIFIER, value) is not None, "IDENTIFIER")


def digest(value: str) -> None:
    require(re.fullmatch(DIGEST, value) is not None, "DIGEST")


def aware(value: datetime) -> bool:
    return value.tzinfo is not None and value.utcoffset() is not None


def shape(value: object, expected: type) -> None:
    """Check exact native types, including nested records and nullable fields."""
    origin = get_origin(expected)
    args = get_args(expected)
    if origin is UnionType:
        expected_type = next((option for option in args if type(value) is option), None)
        require(expected_type is not None, "TYPE")
        shape(value, expected_type)
        return
    if origin is tuple:
        require(type(value) is tuple, "TYPE")
        for item in value:
            shape(item, args[0])
        return
    require(type(value) is expected, "TYPE")
    if isinstance(value, datetime):
        require(aware(value), "NAIVE_TIME")
        roundtrip = value.astimezone(UTC).astimezone(value.tzinfo)
        require(roundtrip.replace(tzinfo=None) == value.replace(tzinfo=None), "NONEXISTENT_TIME")
    if is_dataclass(value):
        for name, annotation in get_type_hints(expected).items():
            shape(getattr(value, name), annotation)


def from_fields(record: type, values: dict):
    """Construct a typed record from an exact native field mapping."""
    require(type(values) is dict, "TYPE")
    require(values.keys() == {field.name for field in fields(record)}, "FIELDS")
    result = record(**values)
    shape(result, record)
    return result


def quantity(value: Decimal, *, fractional: bool = True) -> None:
    shape(value, Decimal)
    require(value.is_finite() and value >= 0, "QUANTITY")
    # Bound the draft wire representation before exact arithmetic or serialisation.
    digits = value.as_tuple()
    require(len(digits.digits) <= 18 and -6 <= digits.exponent <= 17
            and value.adjusted() <= 17, "DECIMAL_PRECISION")
    require(fractional or value == value.to_integral_value(), "FRACTIONAL_UNIT")


def decimal_text(value: Decimal) -> str:
    """Return exact, context-independent text for an admitted native quantity."""
    quantity(value)
    if value.is_zero():
        return "0"
    text = format(value, "f")
    return text.rstrip("0").rstrip(".") if "." in text else text


class Scale(StrEnum):
    SELLING = "retail-selling-unit"
    NORMALISED = "benchmark-normalised"


class Availability(StrEnum):
    FULL = "full"
    PARTIAL = "partial"
    UNAVAILABLE = "unavailable"
    UNKNOWN = "unknown"


class SalesState(StrEnum):
    OBSERVED = "observed"
    ZERO = "known-zero"
    MISSING = "missing"
    INVALID = "invalid"
    CLOSED = "closed"
    UNRANGED = "unranged"


class PlanKind(StrEnum):
    ISSUED = "as-issued"
    REALISED = "realised"


class AdjustmentKind(StrEnum):
    RETURN = "return"
    VOID = "void"
    CANCELLATION = "cancellation"


@dataclass(frozen=True)
class Scope:
    workspace: str
    track: str
    source: str
    release: str


@dataclass(frozen=True)
class Vintage:
    revision: int
    published_at: datetime
    proven_at: datetime | None
    received_at: datetime
    revised_at: datetime
    proof_ref: str | None


@dataclass(frozen=True)
class Span:
    start: date
    end: date | None


@dataclass(frozen=True)
class Manifest:
    scope: Scope
    entity: str
    partition: str
    version: str
    sha256: str
    record_count: int
    evidence: str
    purpose: str
    authority: str
    rights_ref: str
    retention_ref: str
    steward: str
    scenario: str
    expires_at: datetime
    vintage: Vintage


@dataclass(frozen=True)
class Measurement:
    scale: Scale
    unit: str
    unit_version: str
    basis: str
    fractional_actual: bool


@dataclass(frozen=True)
class Product:
    scope: Scope
    sku: str
    category: str
    measurement: Measurement
    validity: Span
    vintage: Vintage


@dataclass(frozen=True)
class Store:
    scope: Scope
    store: str
    region: str
    calendar: str
    timezone: str
    validity: Span
    vintage: Vintage


@dataclass(frozen=True)
class Assortment:
    scope: Scope
    sku: str
    store: str
    ranged: bool
    validity: Span
    vintage: Vintage


@dataclass(frozen=True)
class TradingDay:
    scope: Scope
    store: str
    day: date
    calendar: str
    is_open: bool
    opens_at: datetime | None
    closes_at: datetime
    vintage: Vintage


@dataclass(frozen=True)
class PricePromotion:
    scope: Scope
    sku: str
    store: str
    validity: Span
    kind: PlanKind
    gbp_per_unit: Decimal | None
    promotion: bool
    measurement: Measurement
    vintage: Vintage


@dataclass(frozen=True)
class Sale:
    scope: Scope
    sku: str
    store: str
    day: date
    target: str
    measurement: Measurement
    state: SalesState
    completed: Decimal | None
    reconciled: bool
    mature_at: datetime | None
    vintage: Vintage


@dataclass(frozen=True)
class Adjustment:
    scope: Scope
    sku: str
    store: str
    event: str
    day: date
    kind: AdjustmentKind
    measurement: Measurement
    amount: Decimal
    vintage: Vintage


@dataclass(frozen=True)
class Stock:
    scope: Scope
    sku: str
    store: str
    day: date
    state: Availability
    window_start: datetime | None
    window_end: datetime | None
    expected_intervals: int | None
    observed_intervals: int | None
    available_intervals: int | None
    mask_ref: str | None
    vintage: Vintage


class AttemptKind(StrEnum):
    ORIGINAL = "original"
    RETRY = "retry"
    CORRECTION = "correction"


class RunState(StrEnum):
    FAILED = "failed"
    ATTEMPTED = "attempted"
    READY = "ready"
    PUBLISHED = "published"
    VISIBLE = "visible"


class ForecastState(StrEnum):
    PROVIDED = "provided"
    MISSING = "missing"
    CLOSED = "closed"
    UNRANGED = "unranged"
    QUARANTINED = "quarantined"
    FAILED = "failed"
    UNSUPPORTED = "unsupported"


@dataclass(frozen=True)
class Origin:
    scope: Scope
    origin_id: str
    cohort: str
    timezone: str
    day: date
    scheduled_at: datetime
    cutoff: datetime
    deadline: datetime
    target: str
    calendar_policy: str


@dataclass(frozen=True)
class Attempt:
    origin: Origin
    attempt_id: str
    parent_id: str | None
    revision: int
    kind: AttemptKind
    state: RunState
    started_at: datetime
    ready_at: datetime | None
    published_at: datetime | None
    visible_at: datetime | None
    visibility_ref: str | None
    failure_code: str | None
    terminal_at: datetime | None
    inputs_sha256: str
    dataset_version: str
    logic_version: str
    config_version: str
    actuals_version: str
    last_closed_actual: date | None


@dataclass(frozen=True)
class Series:
    sku: str
    store: str
    measurement: Measurement


@dataclass(frozen=True)
class ForecastRow:
    scope: Scope
    snapshot_id: str
    series: Series
    target: str
    day: date
    lead: int
    state: ForecastState
    reason: str | None
    p10: Decimal | None
    p50: Decimal | None
    p90: Decimal | None


@dataclass(frozen=True)
class Snapshot:
    snapshot_id: str
    attempt: Attempt
    version: str
    rows_sha256: str
    series: tuple[Series, ...]
    rows: tuple[ForecastRow, ...]


@dataclass(frozen=True)
class Cohort:
    version: str
    origin: Origin
    series: tuple[Series, ...]


@dataclass(frozen=True)
class SnapshotReceipt:
    snapshot_id: str
    version: str
    attempt_id: str
    revision: int
    cohort_sha256: str
    rows_sha256: str
    evidence_ref: str


class ActualState(StrEnum):
    ELIGIBLE = "eligible"
    MISSING = "missing"
    IMMATURE = "immature"
    UNPROVEN = "unproven"
    INELIGIBLE = "ineligible"


@dataclass(frozen=True)
class ActualSelection:
    state: ActualState
    actual: Sale | None


class ComparatorKind(StrEnum):
    INCUMBENT = "incumbent"
    SEASONAL_NAIVE = "seasonal-naive"


class Exclusion(StrEnum):
    FORECAST_ABSENT = "forecast-absent"
    COMPARATOR_ABSENT = "comparator-absent"
    COMPARATOR_LATE = "comparator-late"
    COMPARATOR_UNPROVEN = "comparator-unproven"
    ACTUAL_INELIGIBLE = "actual-ineligible"
    ACTUAL_MISSING = "actual-missing"
    ACTUAL_IMMATURE = "actual-immature"
    ACTUAL_UNPROVEN = "actual-unproven"


@dataclass(frozen=True)
class Comparator:
    scope: Scope
    origin_id: str
    series: Series
    target: str
    day: date
    lead: int
    kind: ComparatorKind
    version: str
    value: Decimal
    vintage: Vintage


@dataclass(frozen=True)
class EvaluationRow:
    forecast: ForecastRow
    actual_state: ActualState
    actual: Sale | None
    comparator: Comparator | None
    exclusion: Exclusion | None


@dataclass(frozen=True)
class EvaluationPin:
    version: str
    view_id: str
    snapshot_id: str
    cohort_sha256: str
    actuals_as_of: datetime
    actual_policy: str
    actual_inputs_sha256: str
    actuals_sha256: str
    comparator_kind: ComparatorKind
    comparator_version: str
    comparator_deadline: datetime
    comparators: tuple[Comparator, ...]
    evidence_ref: str


@dataclass(frozen=True)
class EvaluationView:
    version: str
    scope: Scope
    view_id: str
    snapshot_id: str
    origin_id: str
    evidence: str
    purpose: str
    comparator_kind: ComparatorKind
    comparator_version: str
    comparator_deadline: datetime
    comparators_sha256: str
    cohort_sha256: str
    actuals_as_of: datetime
    actual_policy: str
    actuals_sha256: str
    expected: int
    included: int
    excluded: int
    rows: tuple[EvaluationRow, ...]


RECORDS = (
    Scope, Vintage, Span, Manifest, Measurement, Product, Store, Assortment,
    TradingDay, PricePromotion, Sale, Adjustment, Stock, Origin, Attempt, Series,
    ForecastRow, Snapshot, Cohort, SnapshotReceipt, ActualSelection, Comparator,
    EvaluationPin, EvaluationRow, EvaluationView,
)
