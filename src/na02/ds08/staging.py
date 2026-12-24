"""Source-native observations and training-prefix cohort freezing."""

import hashlib
import json
import math
from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal

from .acquisition import REVISION

_UNVERIFIED_PREFIX = hashlib.sha256(b"synthetic-prefix-without-source-receipt").hexdigest()

MAPPING_REVISION = "ds08-staging-1"
FIELD_TYPES = {
    "city_id": "BIGINT", "store_id": "BIGINT", "management_group_id": "BIGINT",
    "first_category_id": "BIGINT", "second_category_id": "BIGINT", "third_category_id": "BIGINT",
    "product_id": "BIGINT", "dt": "VARCHAR", "sale_amount": "DOUBLE", "hours_sale": "DOUBLE[]",
    "stock_hour6_22_cnt": "INTEGER", "hours_stock_status": "INTEGER[]", "discount": "DOUBLE",
    "holiday_flag": "INTEGER", "activity_flag": "INTEGER", "precpt": "DOUBLE",
    "avg_temperature": "DOUBLE", "avg_humidity": "DOUBLE", "avg_wind_level": "DOUBLE",
}


def check_schema(observed: dict[str, str]) -> None:
    if observed != FIELD_TYPES:
        raise ValueError("source-schema-drift")


def _codes(*values):
    if not all(type(value) is int and -(1 << 63) <= value < (1 << 63) for value in values):
        raise ValueError("invalid-source-key")
    return values


def _day(value):
    if type(value) is not str:
        raise ValueError("invalid-source-date")
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        raise ValueError("invalid-source-date") from None
    if value != parsed.isoformat():
        raise ValueError("invalid-source-date")
    return parsed


def _quantity(value):
    if value is None:
        return None, "missing-value"
    if (type(value) not in (int, float) or value < 0
            or (type(value) is float and not math.isfinite(value))
            or (type(value) is int and value >= 1 << 63)):
        return None, "invalid-value"
    amount = Decimal(str(value))
    if not amount:
        return amount, "zero-unreconciled"
    return amount, "observed-normalised-unreconciled"


@dataclass(frozen=True)
class FixtureReceipt:
    """Fingerprint of a synthetic decoded record, never a supplier receipt."""

    revision: str
    row_sha256: str


def fixture_receipt(row: dict) -> FixtureReceipt:
    if row.keys() != FIELD_TYPES.keys():
        raise ValueError("source-schema-drift")
    body = json.dumps(row, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return FixtureReceipt("synthetic-json-v1", hashlib.sha256(body.encode()).hexdigest())


@dataclass(frozen=True)
class StagedObservation:
    """Candidate source values and explicit evidence gaps before canonical admission."""

    series: tuple[int, int, int]
    category: tuple[int, int, int, int]
    date_label: date
    value: Decimal | None
    status: str
    stock_mask: tuple[int | None, ...] | None
    stock_hour6_22_cnt: int | None
    gaps: tuple[str, ...]
    fixture: FixtureReceipt | None = None
    mapping_revision: str = MAPPING_REVISION
    scale: str = "publisher-normalised"

    @property
    def provenance(self) -> str:
        return "synthetic" if self.fixture is not None else "unverified"

    @property
    def source_revision(self) -> str | None:
        return self.fixture.revision if self.fixture is not None else None

    @property
    def raw_sha256(self) -> None:
        return None

    @property
    def eligible_for_real_admission(self) -> bool:
        return False


def stage_row(row: dict, *, receipt: FixtureReceipt | None = None) -> StagedObservation:
    """Stage a decoded row without asserting eligibility, canonical units or vintage."""
    if row.keys() != FIELD_TYPES.keys():
        raise ValueError("source-schema-drift")
    if receipt is not None and (
        type(receipt) is not FixtureReceipt
        or type(receipt.revision) is not str
        or type(receipt.row_sha256) is not str
        or receipt != fixture_receipt(row)
    ):
        raise ValueError("fixture-receipt")
    series = _codes(row["city_id"], row["store_id"], row["product_id"])
    category = _codes(*(row[f] for f in (
        "management_group_id", "first_category_id", "second_category_id", "third_category_id",
    )))
    day = _day(row["dt"])
    amount, status = _quantity(row["sale_amount"])
    mask = row["hours_stock_status"]
    count = row["stock_hour6_22_cnt"]
    if mask is not None and (type(mask) not in (list, tuple)
                             or any(type(v) is not int and v is not None for v in mask)):
        raise ValueError("invalid-stock-mask-structure")
    if count is not None and (type(count) is not int or count < 0):
        raise ValueError("invalid-stock-count-structure")
    return StagedObservation(
        series, category, day, amount, status, tuple(mask) if mask is not None else None, count,
        ("calendar-and-assortment", "maturity-and-vintage", "gross-and-adjustments",
         "normalisation-coefficient", "stock-window-and-polarity", "no-as-issued-covariates"),
        fixture=receipt,
    )


def source_state(row: StagedObservation | None) -> str:
    """Differentiate an absent row from a present value."""
    return "missing-row" if row is None else row.status


@dataclass(frozen=True)
class CalendarSplit:
    """A proposal parameterised by an independently evidenced calendar start."""

    start: date

    @property
    def prefix_end(self):
        return self.start + timedelta(days=139)

    @property
    def validation_end(self):
        return self.start + timedelta(days=195)

    @property
    def final_end(self):
        return self.start + timedelta(days=251)

    def origins(self, block):
        first = {"validation": self.prefix_end, "final": self.validation_end}[block]
        return tuple(first + timedelta(days=7 * week) for week in range(5))


@dataclass(frozen=True)
class PrefixKey:
    date_label: date
    series: tuple[int, int, int]
    category: tuple[int, int, int, int]
    copies: int = 1


@dataclass(frozen=True)
class PrefixSummary:
    """One group per scoped series, retaining conflicts across all prefix dates."""

    date_label: date
    last: date
    series: tuple[int, int, int]
    category: tuple[int, int, int, int]
    days: int
    copies: int
    conflicting_category: bool


@dataclass(frozen=True)
class EligibilityReceipt:
    """Freeze this separately under steward control before any later checks."""

    source_sha256: str
    policy: str
    population_sha256: str
    input_sha256: str
    membership_sha256: str
    permitted: int
    candidates: int
    conflicted: int
    prefix_keys: int
    selected: int
    expected_cells: int


@dataclass(frozen=True)
class FrozenCohort:
    members: tuple[tuple[int, ...], ...]
    fingerprint: str
    prefix_keys: int
    excluded_duplicate_or_conflicting: int
    candidates: int
    receipt: EligibilityReceipt


def _frame(*parts):
    encoded = (str(value).encode("ascii") for value in parts)
    return b"".join(len(value).to_bytes(4, "big") + value for value in encoded)


def _order(values):
    return hashlib.sha256(_frame(MAPPING_REVISION, REVISION, *values)).digest(), values


def freeze_prefix(keys, calendar: CalendarSplit, allowed, limit=1000, *,
                  source_sha256=_UNVERIFIED_PREFIX):
    """Freeze eligible prefix members before later support or outcomes are accessible."""
    if type(limit) is not int or not 1 <= limit <= 1000:
        raise ValueError("series-limit")
    if (len(source_sha256) != 64 or any(c not in "0123456789abcdef" for c in source_sha256)):
        raise ValueError("source-digest")
    allowed = frozenset(allowed)
    population = hashlib.sha256()
    for series in sorted(allowed):
        if len(series) != 3:
            raise ValueError("invalid-source-key")
        population.update(_frame(*_codes(*series)))
    categories = defaultdict(set)
    found = Counter()
    conflicted = set()
    summaries = {}
    for key in keys:
        if not calendar.start <= key.date_label <= calendar.prefix_end:
            raise ValueError("non-prefix-input")
        if len(key.series) != 3 or len(key.category) != 4:
            raise ValueError("invalid-source-key")
        _codes(*key.series, *key.category)
        if type(key.copies) is not int or key.copies < 1:
            raise ValueError("invalid-copy-count")
        if isinstance(key, PrefixSummary):
            if (found or key.series in summaries or type(key.days) is not int
                    or type(key.conflicting_category) is not bool
                    or not key.date_label <= key.last <= calendar.prefix_end
                    or not 1 <= key.days <= min(key.copies, (key.last - key.date_label).days + 1)):
                raise ValueError("invalid-prefix-summary")
            summaries[key.series] = key
            if key.days != key.copies or key.conflicting_category:
                conflicted.add(key.series)
        elif isinstance(key, PrefixKey) and not summaries:
            found[key.series, key.date_label] += key.copies
        else:
            raise ValueError("invalid-prefix-input")
        categories[key.series].add(key.category)
    conflicted.update(series for (series, _), count in found.items() if count != 1)
    conflicted.update(series for series, values in categories.items() if len(values) != 1)
    prefix_keys = len(found) + sum(k.days for k in summaries.values())
    inputs = hashlib.sha256(_frame(MAPPING_REVISION, REVISION, source_sha256))
    for series, values in sorted(categories.items()):
        for category in sorted(values):
            inputs.update(_frame(*series, *category))
        if summaries:
            group = summaries[series]
            inputs.update(_frame(group.date_label, group.last, group.days, group.copies,
                                 group.conflicting_category))
    for (series, day), copies in sorted(found.items()):
        inputs.update(_frame(*series, day, copies))
    groups = defaultdict(lambda: defaultdict(list))
    for series, values in categories.items():
        if series in allowed and series not in conflicted:
            groups[series[:2]][next(iter(values))].append(series)
    pools = []
    for store in sorted(groups, key=_order):
        category_pools = deque(
            deque(sorted(groups[store][category], key=_order))
            for category in sorted(groups[store], key=_order)
        )
        pools.append(category_pools)
    stores = deque(pools)
    selected = []
    while stores and len(selected) < limit:
        group = stores.popleft()
        category = group.popleft()
        selected.append(category.popleft())
        if category:
            group.append(category)
        if group:
            stores.append(group)
    digest = hashlib.sha256(_frame(MAPPING_REVISION, REVISION, calendar.start, calendar.prefix_end,
                                   calendar.validation_end, calendar.final_end, limit))
    for item in selected:
        digest.update(_frame(*item))
    receipt = EligibilityReceipt(
        source_sha256, "ds08-prefix-v2:140/56/56:store-category-round-robin",
        population.hexdigest(), inputs.hexdigest(), digest.hexdigest(), len(allowed),
        len(categories), len(conflicted), prefix_keys, len(selected), 252 * len(selected),
    )
    return FrozenCohort(tuple(selected), digest.hexdigest(), prefix_keys, len(conflicted),
                        len(categories), receipt)


def verify_frozen(expected: EligibilityReceipt, keys, calendar, allowed, limit=1000, *,
                  source_sha256=_UNVERIFIED_PREFIX) -> FrozenCohort:
    """Recompute against an independently retained receipt, never candidate metadata."""
    result = freeze_prefix(keys, calendar, allowed, limit, source_sha256=source_sha256)
    if type(expected) is not EligibilityReceipt or result.receipt != expected:
        raise ValueError("eligibility-receipt")
    return result
