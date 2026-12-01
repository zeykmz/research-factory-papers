"""Offline scientific replay. Run python -B reproduce.py from any directory."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent
ORACLE_SHA256 = "bf87cd0a4d2ca0d708e9d96ccfe9179947b74a7aa7674985a73161b28e131e20"
AUTHOR_RUNS = ("blind/reference.py", "scout_formula.py", "reduction_check.py", "frontier_check.py")


def verify(condition, message):
    if not condition:
        raise ValueError(message)


def read(name):
    return json.loads((ROOT / name).read_bytes())


def digest(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


def run(script, *args, directory=ROOT, isolated=False):
    mode = "-I" if isolated else "-E"
    return subprocess.check_output(
        [sys.executable, mode, "-B", "-X", "utf8", script, *args],
        cwd=directory, stdin=subprocess.DEVNULL, encoding="utf-8",
    ).strip()


def check_fixtures():
    cases = read("blind/instances.json")
    ids = [case["id"] for case in cases]
    expected = read("blind/expected.json")
    verify(len(ids) == len(set(ids)) and set(ids) == set(expected), "fixture identity mismatch")
    for packet_file in ("blind/problem.json", "blind/question-v2.json"):
        packet = read(packet_file)
        verify(packet["domain"] == ids and packet["inputs"] == ["blind/instances.json"],
               f"domain or input path mismatch in {packet_file}")
    return expected


def check_authors(expected):
    receipt = read("author-runs.json")
    verify(set(receipt["runs"]) == set(AUTHOR_RUNS), "author run list mismatch")
    verify(set(receipt["inputs_sha256"]) == set(AUTHOR_RUNS) | {
        "blind/problem.json", "blind/instances.json", "blind/expected.json"
    }, "author input digest list mismatch")
    for name, claimed in receipt["inputs_sha256"].items():
        verify(digest(name) == claimed, f"author input digest mismatch in {name}")
    for script in AUTHOR_RUNS:
        actual = run(script)
        record = receipt["runs"][script]
        if not isinstance(record["stdout"], str):
            actual = json.loads(actual)
        verify(record["exit_code"] == 0 and actual == record["stdout"], f"receipt differs for {script}")
        if script == "blind/reference.py":
            verify(actual == expected, "author answer differs from frozen results")
        print(f"{script} passed")


def check_frontier_and_width():
    verify(digest("positional_oracle.py") == ORACLE_SHA256, "public positional oracle digest mismatch")
    census = {name: int(value) for name, value in
              (line.split(": ") for line in run("frontier.py").splitlines())}
    verify(census == {
        "physical words": 206, "public positional comparisons": 206,
        "words with label patterns": 26452, "four-wire six-gate labelled sorters": 14032,
        "label subsets enumerated": 177920, "weighted comparisons": 52904,
        "infinite optimum": 1012, "zero optimum": 31571, "positive optimum": 20321,
        "extra boundary and tightness instances": 11,
    }, "frontier census differs")
    print("frontier.py passed (52,904 weighted comparisons and 11 additional cases)")
    width = run("scout_width.py").splitlines()
    verify(width == [
        "leaves=1 reachable function counts by wire number {2: 2}",
        "leaves=2 reachable function counts by wire number {2: 2, 3: 6}",
        "leaves=3 reachable function counts by wire number {2: 2, 3: 15, 4: 17}",
        "minimum-width checks=53",
        "three-wire 121 unsorted permutation counts by live mask 0..7 [5, 4, 4, 2, 4, 4, 2, 0]",
    ], "width census differs")
    print("scout_width.py passed (53 read-once formulas and eight sorting-control masks)")


def check_validator(expected, required):
    if not (ROOT / "validator").exists():
        verify(not required, "validator package required and absent")
        print("Independent validator package absent in this copy")
        return
    transcript = read("validator/run/receipt.json")
    checker = "validator/independent.py"
    verify(digest(checker) == transcript["implementation_sha256"], "independent checker digest mismatch")
    packets = [name for name in ("blind/problem.json", "blind/question-v2.json")
               if digest(name) == transcript["packet_sha256"]]
    verify(len(packets) == 1, "no unique packet matches independent replay")
    packet = packets[0]
    inputs = read(packet)["inputs"]
    verify([digest(name) for name in inputs] == transcript["inputs_sha256"], "blind input digest mismatch")
    with tempfile.TemporaryDirectory(prefix="rf-comparator-blind-") as temporary:
        directory = Path(temporary)
        for name in (packet, checker, *inputs):
            (directory / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, directory / name)
        result = json.loads(run(checker, packet, directory=directory, isolated=True))
    verify(result == read("validator/run/stdout.json"), "independent rerun differs from recorded output")
    verify(result["results"] == transcript["results"] == expected, "independent answer differs")
    controls = result["negative_controls"]
    verify(controls and controls == transcript["negative_controls"], "independent control results differ")
    for control in controls:
        verify(control["case"] in expected and control["outcome"] == "rejected"
               and control["observed"] != expected[control["case"]], "invalid negative control")
    print(f"Independent checker passed on {len(expected)} cases and {len(controls)} negative controls")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-validator", action="store_true", help="require independent replay materials")
    args = parser.parse_args()
    frozen_results = check_fixtures()
    check_authors(frozen_results)
    check_frontier_and_width()
    check_validator(frozen_results, args.require_validator)
