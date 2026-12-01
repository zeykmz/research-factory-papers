"""Exercise the rejection paths of the RUP checker with small falsifications."""
import os
from pathlib import Path
import subprocess
import sys

from upper_certificate import check_proof, input_rows, verify_row


def rejected(action):
    try:
        action()
    except (AssertionError, ValueError):
        return
    raise AssertionError("tampering was accepted")


def main():
    rejected(lambda: input_rows(["first"], ["a", "b"]))
    rejected(lambda: input_rows(["first", "last"], ["a"]))
    rejected(lambda: verify_row(('["a",3,[[]]]', "b")))
    rejected(lambda: check_proof([[1]], 1, [[]]))
    rejected(lambda: check_proof([[1], [-1]], 1, [[True], []]))
    rejected(lambda: check_proof([[1], [-1]], 1, [[], []]))
    # A nontrivial valid derivation yields a unit, then the empty clause.
    formula = [[1, 2], [1, -2], [-1, 2], [-1, -2]]
    check_proof(formula, 2, [[1], []])
    rejected(lambda: check_proof(formula, 2, [[]]))
    script = Path(__file__).with_name("upper_certificate.py")
    for args, env in [(["-O"], {}), ([], {"PYTHONOPTIMIZE": "1"})]:
        run = subprocess.run([sys.executable, *args, "-B", str(script), "--help"],
                             env={**os.environ, **env}, capture_output=True)
        assert run.returncode != 0 and b"require Python assertions" in run.stderr
    print("Rejected missing/extra/wrong rows, non-RUP steps, invalid literals, "
          "early empty clause and optimized mode. Positive two-step proof accepted.")


if __name__ == "__main__":
    main()
