"""Offline comparison of all committed scientific outputs. Run from any directory."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def run(script, source):
    output = subprocess.check_output(
        [sys.executable, "-I", "-B", str(ROOT / script), str(ROOT / source)], cwd=ROOT
    )
    return json.loads(output)


def require(label, actual, expected):
    if actual != expected:
        raise ValueError(f"{label} differs from the committed output")


def main():
    for name, folder, count in (("rules", "blind-rule-check", 256),
                                ("projection", "blind-projection-check", 13)):
        packet = f"blind/{name}-packet.json"
        expected = read(f"blind/{name}-reference.json")
        require(f"{name} case count", len(expected), count)
        require(f"{name} author replay", run("blind/author_reference.py", packet), expected)
        independent = run(f"{folder}/check.py", packet)
        require(f"{name} independent results", independent["results"], expected)
        require(f"{name} negative controls and values", independent, read(f"{folder}/run/stdout.json"))
        print(f"{name}: {count} results, {len(independent['negative_controls'])} negative controls")
    domain = run("blind-rule-check/domain.py", "blind/rule-space.json")
    require("independent input space", domain, read("blind-rule-check/domain-run/stdout.json"))
    require("distinct truth-table identities", sorted(domain["strata"]["all"]),
            sorted(read("blind/rules-reference.json")))
    print("Independent rule domain complete.")


if __name__ == "__main__":
    main()
