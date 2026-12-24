"""Synthetic checks for source-native semantics and prefix-only membership."""

from dataclasses import replace
from datetime import date, timedelta
from decimal import Decimal

import pytest

from na02.ds08.staging import (
    FIELD_TYPES,
    CalendarSplit,
    PrefixKey,
    check_schema,
    freeze_prefix,
    source_state,
    stage_row,
)


def sample(**changes):
    return {**dict.fromkeys(FIELD_TYPES), "city_id": 1, "store_id": 2, "product_id": 3,
            "management_group_id": 4, "first_category_id": 5, "second_category_id": 6,
            "third_category_id": 7, "dt": "2020-01-01", **changes}


@pytest.mark.parametrize(("value", "status"), [
    (None, "missing-value"), (0.0, "zero-unreconciled"), (True, "invalid-value"),
    (-1.0, "invalid-value"), (float("nan"), "invalid-value"),
    (float("inf"), "invalid-value"), (1.125, "observed-normalised-unreconciled"),
])
def test_numeric_evidence_remains_unreconciled(value, status):
    row = stage_row(sample(sale_amount=value, hours_stock_status=[1, None, 0]))
    assert source_state(row) == status
    assert source_state(None) == "missing-row"
    assert row.stock_mask == (1, None, 0)
    assert "stock-window-and-polarity" in row.gaps
    assert row.scale == "publisher-normalised"
    if value == 1.125:
        assert row.value == Decimal("1.125")


@pytest.mark.parametrize("changes", [
    {"city_id": None}, {"dt": "20200101"}, {"hours_stock_status": [True]},
    {"stock_hour6_22_cnt": -1}, {"extraneous": 1},
])
def test_invalid_structural_rows_rejected(changes):
    with pytest.raises(ValueError):
        stage_row(sample(**changes))


def test_schema_fails_closed_on_width_and_extra_fields():
    check_schema(FIELD_TYPES)
    with pytest.raises(ValueError, match="source-schema-drift"):
        check_schema({**FIELD_TYPES, "sale_amount": "VARCHAR"})
    with pytest.raises(ValueError, match="source-schema-drift"):
        check_schema({**FIELD_TYPES, "extra": "BIGINT"})


def test_freeze_prefix_is_order_independent_and_keeps_exclusion_counts():
    calendar = CalendarSplit(date(2020, 1, 1))
    keys = [PrefixKey(calendar.start, (1, index % 3, index), (1, 2, 3, index % 2))
            for index in range(12)]
    keys[-1] = replace(keys[-1], copies=2)
    allowed = {key.series for key in keys}
    first = freeze_prefix(keys, calendar, allowed, limit=9)
    second = freeze_prefix(reversed(keys), calendar, allowed, limit=9)
    assert first == second and len(first.members) == 9
    assert first.excluded_duplicate_or_conflicting == 1 and first.candidates == 12
    assert len({item[:2] for item in first.members}) == 3
    assert keys[-1].series not in first.members
    assert (calendar.prefix_end - calendar.start).days == 139
    assert (calendar.validation_end - calendar.prefix_end).days == 56
    assert (calendar.final_end - calendar.validation_end).days == 56
    for block in ("validation", "final"):
        origins = calendar.origins(block)
        end = calendar.validation_end if block == "validation" else calendar.final_end
        assert len(origins) == 5 and origins[-1] + timedelta(days=28) == end
    with pytest.raises(ValueError, match="non-prefix-input"):
        freeze_prefix([replace(keys[0], date_label=calendar.prefix_end + timedelta(days=1))],
                      calendar, allowed)
    with pytest.raises(ValueError, match="series-limit"):
        freeze_prefix(keys, calendar, allowed, limit=1001)
