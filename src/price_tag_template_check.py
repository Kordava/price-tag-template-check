"""Price Tag Template Check."""
import argparse
import json
import sys
from pathlib import Path
from string import Template


def run(spec):
    """Validate all placeholders before rendering one complete price label."""
    template = Template(spec["template"])
    fields = spec["fields"]
    if not template.is_valid():
        raise ValueError("invalid placeholder syntax")
    missing = [field for field in template.get_identifiers() if field not in fields]
    if missing:
        raise ValueError("missing fields: " + ", ".join(missing))
    return {"text": template.substitute(fields)}


def main():
    """Read one JSON scenario and print its result."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = run(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0
