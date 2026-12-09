"""Check that the delivered structural artefact matches the executing records."""

import json
from pathlib import Path

from na02.domain.contracts import RECORDS
from na02.domain.schema import catalogue, dictionary_inventory

ROOT = Path(__file__).resolve().parents[2]


def test_catalogue_is_reproducible_and_dictionary_covers_every_record():
    actual = json.loads((ROOT / "docs/contracts/schema-v0.2.json").read_text(encoding="utf-8"))
    assert actual == catalogue()
    dictionary = (ROOT / "docs/contracts/data-dictionary-v0.2.md").read_text(encoding="utf-8")
    assert dictionary.split("## Generated structural field inventory\n\n", 1)[1].rstrip() == (
        dictionary_inventory()
    )
    for name in ("Manifest", "Snapshot", "Cohort", "SnapshotReceipt", "EvaluationPin",
                 "EvaluationView"):
        assert actual["$defs"][name]["properties"]["version"] == {"const": "0.2"}
    for record in RECORDS:
        row, = [line for line in dictionary.splitlines()
                if line.startswith(f"| {record.__name__} |")][-1:]
        schema = actual["$defs"][record.__name__]
        assert schema["additionalProperties"] is False
        assert set(schema["properties"]) == set(schema["required"])
        assert all(f"`{name}`" in row or f"`{name}?`" in row for name in schema["required"])
