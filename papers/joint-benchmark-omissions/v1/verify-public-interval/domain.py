import json
import sys
from pathlib import Path


def main():
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    no_omission = spec["no_method_removed_label"]
    incumbent = spec["incumbent"]
    maximum = spec["maximum_omitted_tasks"]
    labels = [no_omission, *(method for method in spec["methods"] if method != incumbent)]
    strata = {f"omit_{label}": [f"{label}_{size}" for size in range(maximum + 1)]
              for label in labels}
    strata["paired_omissions"] = [f"paired_{maximum}"]
    cases = [case for stratum in strata.values() for case in stratum]
    if len(cases) != len(labels) * (maximum + 1) + 1 or len(cases) != len(set(cases)):
        raise ValueError("Case labels must uniquely partition the independent domain")
    print(json.dumps({"strata": strata}, sort_keys=True))


if __name__ == "__main__":
    main()
