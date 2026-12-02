"""Recover every case ID from the raw domain axes."""
import json
import sys
from pathlib import Path


def derive(spec):
    incumbent = spec["incumbent"]
    methods = spec["methods"]
    assert len(methods) == len(set(methods)) and incumbent in methods and "ALL" not in methods
    assert spec["alternative_axis"] == "none or exactly one non-incumbent method"
    assert spec["label"] == "<omitted method or ALL>_<number of tasks omitted>"
    limits = range(spec["maximum_omitted_tasks"] + 1)
    return {
        omitted: [f"{omitted}_{k}" for k in limits]
        for omitted in ["ALL", *(name for name in methods if name != incumbent)]
    }


if __name__ == "__main__":
    raw = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps({"strata": derive(raw)}))
