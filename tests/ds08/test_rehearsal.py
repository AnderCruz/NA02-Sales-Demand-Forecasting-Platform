"""Calendar-only checks. No sales outcomes or actual final labels are generated."""

import json
from datetime import timedelta

import pytest

from na02.ds08 import rehearsal as r


def test_frozen_replay_and_support(tmp_path):
    receipt = tmp_path / "registered"
    r.register(receipt)
    frozen = receipt.read_bytes()
    with pytest.raises(FileExistsError):
        r.register(receipt)
    result = r.replay(receipt)
    assert r.replay(receipt) == result and frozen == receipt.read_bytes()
    identity = json.loads(frozen)["eligibility"]
    assert identity["selected"] == 12 and identity["expected_cells"] == 3024
    assert identity["candidates"] == 15 and identity["conflicted"] == 1
    full, fewer = result["support"]
    assert (
        full["membership_sha256"]
        == fewer["membership_sha256"]
        == identity["membership_sha256"]
    )
    assert full["expected"] == fewer["expected"] == full["supported"] == 672
    assert fewer["missing"] == 56 and fewer["later_entrants_ignored"] == 1
    assert len(result["validation"]) == 5 and result["distinct_dates"] == 56
    assert (
        result["adjacent_overlaps"] == [21] * 4 and result["repeated_occurrences"] == 84
    )
    assert result["denied_markers"] == ["2020-07-15", "2020-09-08"]
    assert result["final_labels_read"] == 0 and not result["blinded"]


@pytest.mark.parametrize(
    "key",
    [
        "policy",
        "membership_sha256",
        "input_sha256",
        "population_sha256",
        "validation_cells",
        "origins",
    ],
)
def test_drift_stops_before_later_support(tmp_path, monkeypatch, key):
    path = tmp_path / "receipt"
    r.register(path)
    body = json.loads(path.read_bytes())
    target = body if key in body else body["eligibility"]
    target[key] = "changed"
    path.write_bytes(r._encode(body) + b"\n")
    monkeypatch.setattr(r, "_schedule", lambda: pytest.fail("reached validation"))
    with pytest.raises(ValueError, match="registration-drift"):
        r.replay(path)


@pytest.mark.parametrize("kind", ["weather", "promotion", "hourly"])
def test_cutoff_and_target_day(kind):
    for origin in r.ORIGINS:
        cutoff = r._clock(origin, 18)
        prior = origin - r.DAY
        assert r.available(kind, prior, cutoff, cutoff, origin)
        assert not r.available(
            kind, prior, cutoff, cutoff + timedelta(microseconds=1), origin
        )
        assert not r.available(kind, prior, None, cutoff, origin)
        assert not r.available(kind, prior, cutoff, cutoff.replace(tzinfo=None), origin)
        assert not r.available(
            kind, prior, cutoff, cutoff - timedelta(seconds=1), origin
        )
        assert not r.available(kind, origin + r.DAY, cutoff, cutoff, origin)


def test_boundaries_and_hypothetical_exposure():
    last = r.CALENDAR.validation_end
    r.check_marker(last)
    for marker in (r.CALENDAR.prefix_end, last + r.DAY, r.CALENDAR.final_end):
        with pytest.raises(ValueError, match="outside-validation"):
            r.check_marker(marker)
    simulated = [(last + r.DAY, last + 2 * r.DAY)]
    assert r.overlaps_exposure(last + r.DAY, r.CALENDAR.final_end, simulated)
    assert not r.overlaps_exposure(last - r.DAY, last, simulated)
    assert r.overlaps_exposure(last, last + r.DAY, [(None, None)])
