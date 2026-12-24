"""OWN-29. A point comparator for admitted synthetic v0.2 inputs only."""

from dataclasses import dataclass
from datetime import date, datetime, timedelta
from decimal import Decimal
from fractions import Fraction

from .domain.contracts import (
    ActualState,
    Comparator,
    ComparatorKind,
    ForecastState,
    Origin,
    Scale,
    Series,
    Vintage,
    require,
    shape,
)
from .domain.forecasts import LEADS, target_day, validate_origin
from .domain.inputs import Inputs, censored, utc, validate_measurement

VERSION = "own29-v1"


@dataclass(frozen=True)
class Reference:
    lead: int
    day: date
    status: str
    source_day: date | None
    constrained: bool | None
    skipped: tuple[tuple[date, str], ...]
    comparator: Comparator | None


@dataclass(frozen=True)
class Pair:
    origin: date
    reference: Reference
    actual_state: ActualState
    actual: Decimal | None
    actual_constrained: bool | None


def _lookup(inputs: Inputs, series: Series, origin: Origin, start: date, day: date):
    # Start strictly before the issue day. Never use the unfinished local day.
    offset = (origin.day.weekday() - day.weekday()) % 7 or 7
    skipped = []
    while offset <= (origin.day - start).days:
        candidate = origin.day - timedelta(days=offset)
        key = (series.sku, series.store, candidate, origin.cutoff)
        selection = inputs.actual_selection(*key)
        if selection.state is ActualState.ELIGIBLE:
            sale = selection.actual
            require(sale.measurement == series.measurement, "UNIT_MISMATCH")
            flag = censored(inputs.stock(*key))
            return candidate, sale.completed, flag, tuple(skipped)
        skipped.append((candidate, selection.state.value))
        offset += 7
    return None, None, None, tuple(skipped)


def forecast(
    inputs: Inputs, series: Series, origin: Origin, start: date,
) -> tuple[Reference, ...]:
    """Freeze 28 references without consulting any target outcome."""
    validate_origin(origin)
    require(inputs.scope == origin.scope, "SCOPE")
    shape(start, date)
    shape(series, Series)
    require(start < origin.day, "HISTORY")
    validate_measurement(series.measurement)
    require(series.measurement.scale is Scale.SELLING, "UNIT_MISMATCH")
    cut = origin.cutoff
    # A synthetic issue receipt, distinct from the selected sale's vintage.
    stamp = Vintage(1, cut, cut, cut, cut, "own29-synthetic-issue")
    by_weekday = {}
    result = []
    for lead in LEADS:
        day = target_day(origin, lead)
        state = inputs.forecast_eligibility(series, day, cut, origin.timezone)
        if state is not ForecastState.PROVIDED:
            reason = state.value if state is not None else "unknown-eligibility"
            result.append(Reference(lead, day, reason, None, None, (), None))
            continue
        weekday = day.weekday()
        if weekday not in by_weekday:
            by_weekday[weekday] = _lookup(inputs, series, origin, start, day)
        source, value, flag, skipped = by_weekday[weekday]
        comparator = None
        status = "no-eligible-weekday"
        if value is not None:
            comparator = Comparator(
                origin.scope, origin.origin_id, series, origin.target, day, lead,
                ComparatorKind.SEASONAL_NAIVE, VERSION, value, stamp,
            )
            status = "fallback" if skipped else "latest"
        result.append(Reference(lead, day, status, source, flag, skipped, comparator))
    return tuple(result)


def evaluate(
    inputs: Inputs, series: Series, origins: tuple[Origin, ...],
    start: date, as_of: datetime,
) -> tuple[Pair, ...]:
    """Evaluate one fixed synthetic series. Keep every expected cell."""
    shape(as_of, datetime)
    require(len(origins) == 5, "ORIGINS")
    require(len({o.origin_id for o in origins}) == 5, "ORIGIN_ID")
    for pos, origin in enumerate(origins):
        validate_origin(origin)
        require(origin.day - start == timedelta(days=139 + 7 * pos), "ORIGIN_GRID")
        require(origin.cohort == origins[0].cohort
                and origin.timezone == origins[0].timezone
                and origin.calendar_policy == origins[0].calendar_policy, "COHORT")
        require(utc(origin.deadline) <= utc(as_of), "AS_OF")
    frozen = tuple(forecast(inputs, series, o, start) for o in origins)
    outcomes = {}
    pairs = []
    for origin, path in zip(origins, frozen, strict=True):
        for ref in path:
            if ref.day not in outcomes:
                key = (series.sku, series.store, ref.day, as_of)
                selected = inputs.actual_selection(*key)
                actual = None
                if selected.state is ActualState.ELIGIBLE:
                    require(selected.actual.measurement == series.measurement, "UNIT_MISMATCH")
                    actual = selected.actual.completed
                outcomes[ref.day] = selected.state, actual, censored(inputs.stock(*key))
            pairs.append(Pair(origin.day, ref, *outcomes[ref.day]))
    return tuple(pairs)


def summarise(pairs: tuple[Pair, ...]) -> dict:
    """Summarise a group from one evaluation. Ratios use exact rational text."""
    require(bool(pairs), "EMPTY_GRID")
    matched = eligible = 0
    total = signed = absolute = Fraction(0)
    for pair in pairs:
        if pair.actual is None:
            continue
        eligible += 1
        if pair.reference.comparator is None:
            continue
        matched += 1
        observed = Fraction(pair.actual)
        error = Fraction(pair.reference.comparator.value) - observed
        total += observed
        signed += error
        absolute += abs(error)
    return {
        "expected": len(pairs),
        "eligible": eligible,
        "matched": matched,
        "coverage": str(Fraction(matched, len(pairs))),
        "matched_among_eligible": str(Fraction(matched, eligible)) if eligible else None,
        "mae": str(absolute / matched) if matched else None,
        "signed_units": str(signed) if matched else None,
        "bias": str(signed / total) if total else None,
        "status": "no-match" if not matched else "ok" if total else "zero-total",
    }
