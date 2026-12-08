import importlib.metadata
import tomllib
from pathlib import Path

import na02

ROOT = Path(__file__).resolve().parents[1]


def test_editable_package_uses_src_layout():
    assert importlib.metadata.version("na02") == "0.1.0"
    assert Path(na02.__file__).resolve() == ROOT / "src" / "na02" / "__init__.py"


def test_scaffold_configuration_preserves_local_limits():
    with (ROOT / "config" / "defaults.toml").open("rb") as stream:
        defaults = tomllib.load(stream)
    with (ROOT / "config" / "local.example.toml").open("rb") as stream:
        local = tomllib.load(stream)

    assert defaults["runtime"] == {"profile": "local", "device": "cpu", "max_workers": 4}
    assert defaults["resources"] == {
        "target_combined_rss_gib": 6,
        "stop_or_reduce_rss_gib": 8,
        "storage_reserve_min_gib": 10,
        "storage_reserve_max_gib": 20,
    }
    assert defaults["serving"]["host"] == "127.0.0.1"
    assert local["paths"] == {"data_root": "", "runtime_root": ""}
