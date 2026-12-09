"""Generate portable structural schemas from the native contract definitions."""

import json
from argparse import ArgumentParser
from datetime import date, datetime
from decimal import Decimal
from enum import StrEnum
from types import UnionType
from typing import get_args, get_origin, get_type_hints

from .contracts import RECORDS, VERSION

SCALAR = {
    str: {"type": "string"},
    bool: {"type": "boolean"},
    int: {"type": "integer"},
    date: {"type": "string", "format": "date"},
    datetime: {"type": "string", "format": "date-time"},
    Decimal: {
        "type": "string",
        "pattern": r"^(?:0|[1-9][0-9]{0,17})(?:\.[0-9]{0,5}[1-9])?$",
        "description": "Canonical exact decimal text. Python validators enforce the native decimal envelope.",
    },
    type(None): {"type": "null"},
}


def _schema(annotation) -> dict:
    origin = get_origin(annotation)
    if origin is UnionType:
        return {"anyOf": [_schema(option) for option in get_args(annotation)]}
    if origin is tuple:
        return {"type": "array", "items": _schema(get_args(annotation)[0])}
    if annotation in SCALAR:
        return SCALAR[annotation].copy()
    if issubclass(annotation, StrEnum):
        return {"type": "string", "enum": [state.value for state in annotation]}
    return {"$ref": f"#/$defs/{annotation.__name__}"}


def catalogue() -> dict:
    """Describe every native record in a single reusable JSON Schema catalogue."""
    definitions = {}
    for record in RECORDS:
        properties = {name: _schema(annotation)
                      for name, annotation in get_type_hints(record).items()}
        if record.__name__ in {
            "Manifest", "Snapshot", "Cohort", "SnapshotReceipt", "EvaluationPin", "EvaluationView",
        }:
            properties["version"] = {"const": VERSION}
        definitions[record.__name__] = {
            "type": "object",
            "additionalProperties": False,
            "required": list(properties),
            "properties": properties,
        }
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": f"NA02 canonical contract catalogue v{VERSION}",
        "description": "Select an entry in $defs and apply the documented Python semantic checks.",
        "$defs": definitions,
    }


def dictionary_inventory() -> str:
    """Render the structural portion of the versioned field dictionary."""
    lines = [
        "| Record | Required fields (explicit null indicated by ?) |",
        "|---|---|",
    ]
    for record in RECORDS:
        fields = [
            f"`{name}{'?' if type(None) in get_args(annotation) else ''}`"
            for name, annotation in get_type_hints(record).items()
        ]
        lines.append(f"| {record.__name__} | {', '.join(fields)} |")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = ArgumentParser(description="Render the NA02 contract structure.")
    parser.add_argument("--dictionary-inventory", action="store_true")
    args = parser.parse_args()
    print(dictionary_inventory() if args.dictionary_inventory else json.dumps(catalogue(), indent=2))
