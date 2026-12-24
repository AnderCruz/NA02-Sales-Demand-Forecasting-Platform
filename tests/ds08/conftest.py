"""Give each synthetic experiment one independent, pre-existing control ledger."""

import pytest

from na02.ds08 import acquisition


@pytest.fixture(autouse=True)
def synthetic_control(tmp_path, monkeypatch):
    path = tmp_path / "custody.ledger"
    path.touch(mode=0o600, exist_ok=False)
    monkeypatch.setattr(acquisition, "_CONTROL_LEDGER", path)
    return path
