"""Generate the rule domain using only the raw truth-table specification."""

from itertools import product
import json
from pathlib import Path
import sys


def generate(spec):
    if spec["index"] != "4*color + 2*sees_a + sees_b":
        raise ValueError("unknown row index")
    if spec["table_id"] != (
        "rule-NNN, decimal zero-padded bit mask with output of input i stored at bit i"
    ):
        raise ValueError("unknown table ID encoding")
    dimensions = [spec[key] for key in ("colors", "opposite_bits_a", "opposite_bits_b")]
    positions = sorted(4 * c + 2 * a + b for c, a, b in product(*dimensions))
    if positions != list(range(8)) or sorted(spec["truth_values"]) != [0, 1]:
        raise ValueError("expected eight distinct Boolean rows with Boolean outputs")
    masks = sorted(
        sum(output << position for position, output in zip(positions, outputs, strict=True))
        for outputs in product(spec["truth_values"], repeat=len(positions))
    )
    return {"strata": {"all": [f"rule-{mask:03d}" for mask in masks]}}


if __name__ == "__main__":
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(generate(spec), sort_keys=True))
