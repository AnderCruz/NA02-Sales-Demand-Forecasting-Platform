"""Admission, actual-state and vintage regression cases."""

from dataclasses import asdict, replace
from datetime import timedelta
from decimal import Decimal

import pytest
from fixtures import (
    CUTOFF,
    EVALUATED,
    FUTURE,
    PREVIOUS,
    SCOPE,
    SERIES,
    SERIES_N,
    SPAN,
    evidence,
    inputs,
    partition,
    partitions,
    sale,
    vintage,
)

from na02.domain.contracts import (
    AdjustmentKind,
    Availability,
    Manifest,
    Sale,
    SalesState,
    Span,
    Violation,
    from_fields,
)
from na02.domain.inputs import (
    Inputs,
    censored,
    content_digest,
    guard_evidence,
    observed_target,
    validate_manifest,
    validate_record,
)


def fails(code):
    return pytest.raises(Violation, match=f"^{code}$")


def test_manifest_and_fixture_are_deterministic():
    left = partitions()
    assert left == partitions()
    assert content_digest(tuple(item.manifest for item in left)) == content_digest(
        tuple(item.manifest for item in partitions())
    )
    assert all(item.manifest.evidence == "synthetic" for item in left)
    validate_manifest(left[0].manifest, left[0].records, EVALUATED)


@pytest.mark.parametrize(("change", "code"), [
    ({"version": "9.0"}, "SCHEMA_VERSION"),
    ({"sha256": "0" * 64}, "CONTENT_DIGEST"),
    ({"authority": "unapproved"}, "PURPOSE_AUTHORITY"),
    ({"purpose": "predictive"}, "PURPOSE_AUTHORITY"),
    ({"rights_ref": "unknown"}, "PURPOSE_AUTHORITY"),
    ({"retention_ref": "unset"}, "RETENTION_AUTHORITY"),
    ({"record_count": 0}, "ROW_COUNT"),
    ({"scenario": "literal-v2"}, "SCENARIO_VERSION"),
    ({"expires_at": EVALUATED}, "EXPIRED"),
    ({"scope": replace(SCOPE, source="ds-08")}, "SCOPE_AUTHORITY"),
    ({"scope": replace(SCOPE, track="track-b")}, "SCOPE_AUTHORITY"),
])
def test_manifest_denies_invalid_claims(change, code):
    item = partitions()[0]
    with fails(code):
        validate_manifest(replace(item.manifest, **change), item.records, EVALUATED)


def test_exact_fields_and_redacted_errors():
    manifest = partitions()[0].manifest
    data = {key: getattr(manifest, key) for key in asdict(manifest)}
    assert from_fields(Manifest, data) == manifest
    with fails("FIELDS") as extra:
        from_fields(Manifest, {**data, "private-fixture-field": "dummy-marker"})
    assert "dummy-marker" not in str(extra.value)
    with fails("FIELDS"):
        from_fields(Manifest, {key: value for key, value in data.items() if key != "authority"})
    with fails("TYPE"):
        from_fields(Manifest, {**data, "record_count": True})


def test_batch_rejects_duplicate_keys_conflicts_and_missing_references():
    original = sale()
    with fails("DUPLICATE_KEY"):
        inputs(extra=(partition("sale", original, suffix="duplicate"),))
    with fails("DUPLICATE_PARTITION"):
        inputs(extra=(partition("sale", original, suffix="initial"),))
    with fails("REFERENCE"):
        inputs(current=replace(original, sku="fixture-absent"))
    with fails("SCOPE"):
        inputs(current=replace(original, scope=replace(SCOPE, workspace="fixture-other")))
    with fails("REFERENCE"):
        Inputs(SCOPE, tuple(p for p in partitions() if p.manifest.entity != "assortment"),
               EVALUATED)


def test_effective_overlap_and_incompatible_pack():
    product = partitions()[0].records[0]
    overlap = replace(product, validity=replace(SPAN, start=SPAN.start + timedelta(days=1)))
    with fails("EFFECTIVE_OVERLAP"):
        inputs(extra=(partition("product", overlap, suffix="overlap"),))
    change = replace(sale(), measurement=replace(SERIES.measurement, unit_version="pack-v2"))
    with fails("UNIT_MISMATCH"):
        inputs(current=change)


def test_sales_target_and_separate_adjustments():
    registry = inputs()
    row = registry.actual(SERIES.sku, SERIES.store, PREVIOUS, CUTOFF)
    assert observed_target(row) == Decimal(8)
    for kind, count in (("return", 2), ("cancel", 1), ("void", 1)):
        adjustment = registry.adjustment(f"fixture-{kind}", PREVIOUS, CUTOFF)
        assert adjustment.amount == Decimal(count)
    assert registry.adjustment("fixture-return", PREVIOUS, CUTOFF).kind == (
        AdjustmentKind.RETURN
    )
    assert row.measurement.basis == "sku-pack-500g"


@pytest.mark.parametrize("state", [SalesState.MISSING, SalesState.INVALID])
def test_no_data_is_not_zero(state):
    row = sale(state=state, completed=None)
    assert observed_target(row) is None
    assert inputs(current=row).actual(row.sku, row.store, row.day, CUTOFF) is None
    with fails("SALES_STATE"):
        inputs(current=replace(row, completed=Decimal(0)))


def test_closed_unranged_and_zero_with_stockout():
    zero = sale(state=SalesState.ZERO, completed=Decimal(0))
    stockout = evidence(Availability.UNAVAILABLE)
    registry = inputs(current=zero, extra=(partition("stock", stockout),))
    actual = registry.actual(zero.sku, zero.store, zero.day, CUTOFF)
    assert observed_target(actual) == 0
    assert censored(registry.stock(zero.sku, zero.store, zero.day, CUTOFF)) is True
    assert censored(evidence(Availability.UNKNOWN)) is None
    assert censored(evidence(Availability.FULL)) is False
    assert censored(evidence(Availability.PARTIAL)) is True
    for state in (SalesState.CLOSED, SalesState.UNRANGED):
        row = sale(state=state, completed=None)
        with fails("SALES_ELIGIBILITY"):
            inputs(current=row)
        changes = {"closed": (PREVIOUS, FUTURE)} if state is SalesState.CLOSED else {
            "unranged": (SERIES.sku,),
        }
        registry = inputs(current=row, future=sale(FUTURE, state=state, completed=None), **changes)
        assert registry.actual(row.sku, row.store, row.day, CUTOFF) is None


@pytest.mark.parametrize(("value", "code"), [
    (True, "TYPE"), (Decimal(-1), "QUANTITY"), (Decimal("NaN"), "QUANTITY"),
    (Decimal("Infinity"), "QUANTITY"), (Decimal("0.5"), "FRACTIONAL_UNIT"),
])
def test_bad_actuals(value, code):
    row = sale(completed=value)
    with fails(code):
        validate_record(row, Sale, SCOPE)


def test_fractional_normalised_actual():
    row = sale(series=SERIES_N, completed=Decimal("0.5"))
    registry = inputs(current=row)
    assert registry.actual(row.sku, row.store, row.day, CUTOFF) == row


def test_maturity_and_stock_counts():
    row = sale()
    with fails("ACTUAL_MATURITY"):
        inputs(current=replace(row, mature_at=row.mature_at - timedelta(hours=2)))
    with fails("SALES_COVERAGE"):
        inputs(current=replace(row, reconciled=False))
    stock = evidence(Availability.FULL)
    with fails("STOCK_STATE"):
        inputs(extra=(partition("stock", replace(stock, observed_intervals=11,
                                                available_intervals=11)),))
    with fails("STOCK_WINDOW"):
        inputs(extra=(partition("stock", replace(stock, window_end=stock.window_end
                                                + timedelta(minutes=1))),))


def test_as_of_late_revision_receipt_and_future():
    row = sale()
    v2 = replace(row, completed=Decimal(9), vintage=vintage(
        CUTOFF - timedelta(minutes=2), 2, delay=5,
    ))
    registry = inputs(extra=(partition("sale", v2, suffix="revision"),))
    assert registry.actual(row.sku, row.store, PREVIOUS, CUTOFF) == row
    assert registry.actual(row.sku, row.store, PREVIOUS, CUTOFF + timedelta(minutes=3)) == v2
    assert registry.actual(row.sku, row.store, FUTURE, CUTOFF) is None
    assert registry.actual(row.sku, row.store, FUTURE, sale(FUTURE).vintage.received_at) is None


def test_unproven_vintage_and_late_partition_fail_closed():
    row = sale()
    unproven = replace(row, vintage=vintage(row.vintage.published_at, proof=False))
    assert inputs(current=unproven).actual(row.sku, row.store, row.day, CUTOFF) is None
    item = partition("sale", row, vintage=vintage(CUTOFF + timedelta(minutes=1)))
    registry = Inputs(SCOPE, tuple(p for p in partitions() if p.manifest.partition != "initial")
                      + (item,), EVALUATED)
    assert registry.actual(row.sku, row.store, row.day, CUTOFF) is None
    naive = replace(row, vintage=replace(row.vintage, received_at=CUTOFF.replace(tzinfo=None)))
    with fails("NAIVE_TIME"):
        validate_record(naive, Sale, SCOPE)
    with fails("PARTITION_RECEIPT"):
        validate_manifest(replace(item.manifest, vintage=vintage(row.mature_at)),
                          item.records, EVALUATED)


def test_parent_mapping_revision_does_not_rewrite_prior_as_of():
    original = partitions()[0].records[0]
    later = replace(original, category="fixture-new-category",
                    vintage=vintage(CUTOFF + timedelta(minutes=1), 2))
    registry = inputs(extra=(partition("product", later, suffix="later-category"),))
    assert registry.actual(SERIES.sku, SERIES.store, PREVIOUS, CUTOFF) == sale()


def test_future_issued_plan_and_realised_exclusion():
    registry = inputs()
    row = registry.issued_plan(SERIES.sku, SERIES.store, FUTURE, CUTOFF)
    assert row.gbp_per_unit == Decimal("3.50")
    assert registry.issued_plan(SERIES.sku, SERIES.store, FUTURE, EVALUATED) == row
    assert registry.issued_plan(SERIES.sku, SERIES.store, FUTURE + timedelta(days=1), CUTOFF) is None
    late_day = FUTURE + timedelta(days=1)
    late = replace(row, validity=Span(late_day, late_day + timedelta(days=1)),
                   vintage=vintage(CUTOFF + timedelta(minutes=1)))
    registry = inputs(extra=(partition("price-promotion", late, suffix="late"),))
    assert registry.issued_plan(SERIES.sku, SERIES.store, late_day, CUTOFF) is None


@pytest.mark.parametrize("split", ["provider-eval", "final-holdout"])
def test_withheld_splits_are_denied(split):
    with fails("WITHHELD_SPLIT"):
        guard_evidence("synthetic", "engineering-test", split)


def test_synthetic_purpose_cannot_be_promoted():
    for purpose in ("pilot", "predictive", "fit"):
        with fails("EVIDENCE_PURPOSE"):
            guard_evidence("synthetic", purpose, "fixture")
    guard_evidence("synthetic", "engineering-test", "fixture")
