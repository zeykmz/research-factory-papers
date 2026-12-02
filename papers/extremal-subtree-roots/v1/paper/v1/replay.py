"""Replay the paper's scalar certificates and both independent technical examinations."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]


def read(path):
    return json.loads((ROOT / path).read_bytes())


def execute(script, *arguments):
    return subprocess.check_output(
        [sys.executable, "-I", "-B", str(ROOT / script), *arguments], cwd=ROOT, text=True
    )


def compare(label, observed, expected):
    if observed != expected:
        raise ValueError(f"{label} differs from the sealed value")


def main():
    rows = execute("exploration/phase-certificate.py").splitlines()
    compare("certificate orders", [row.partition(" ")[0] for row in rows],
            [f"n={n}" for n in range(5, 64, 2)])
    print("30 exact scalar certificates passed.")
    for script, arg, stdout, reference in [
        ("review-small/radii.py", "blind/small-packet.json", "review-small/radii.json", "blind/small-reference.json"),
        ("review-shapes/independent.py", "blind/shape-inputs.json", "review-shapes/stdout.json", "blind/shape-reference.json"),
    ]:
        observed = json.loads(execute(script, arg))
        compare("independent output and negative controls", observed, read(stdout))
        compare("reference answers", observed["results"], read(reference))
        print(f"{len(observed['results'])} exact radii and {len(observed['negative_controls'])} mutations reproduced.")
    strata = json.loads(execute("review-small/domain.py", "blind/small-domain.json"))
    compare("independent finite domain", strata, read("review-small/domain.json"))
    identities = sorted(key for cases in strata["strata"].values() for key in cases)
    compare("domain identities", identities, sorted(read("blind/small-reference.json")))
    print("All 297 finite-domain identities reproduced.")


if __name__ == "__main__":
    main()
