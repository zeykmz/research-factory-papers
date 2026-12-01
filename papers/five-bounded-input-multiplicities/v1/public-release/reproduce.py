"""Replay the five-label threshold calculations with Python 3.11 or newer."""
import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PROOF_SHA = "64fef542b6e384d1126036175b10f59148006d41996943732fbf6b543104ba72"


def load(path):
    return json.loads((ROOT / path).read_bytes())


def run(script, *args, siblings=False):
    flags = ["-E", "-s"] if siblings else ["-I"]
    return subprocess.run(
        [sys.executable, *flags, "-B", "-X", "utf8", script, *args],
        cwd=ROOT, check=True, stdout=subprocess.PIPE, text=True, encoding="utf-8",
    ).stdout


def equal(actual, expected, label):
    # Keep JSON Booleans distinct from integers.
    if json.dumps(actual, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError(f"{label} disagrees with its expected value")


def proof():
    raw = (HERE / "order-exclusions.txt").read_bytes()
    equal(sha256(raw).hexdigest(), PROOF_SHA, "uncompressed certificate")
    with TemporaryDirectory() as scratch:
        path = Path(scratch) / "proof.gz"
        with gzip.open(path, "wb", compresslevel=1) as stream:
            stream.write(raw)
        summary = json.loads(run("lift-upper/upper_certificate.py", "--jobs", "4", path))
    summary.pop("seconds")
    equal(summary, {"excluded_thresholds": {"3": 192, "4": 293}, "orders": 485,
                    "rup_steps": 244512}, "RUP proof")
    run("lift-upper/negative_controls.py", siblings=True)
    print("Verified 485 proof rows, 244512 RUP steps and corruption controls.", flush=True)


def independent(name, packet, spec, checker, separate):
    directory = f"verify-{name}-current"
    cases = load(f"blind/{packet}-packet.json")["domain"]
    reference = load(f"blind/{packet}-reference.json")
    predictions = load(f"{directory}/run/stdout.json")
    domain = load(f"{directory}/domain-run/stdout.json")
    equal(sorted(cases), sorted(reference), f"{name} packet case list")
    equal(sorted(cases), sorted(case for group in domain["strata"].values() for case in group),
          f"{name} input generator coverage")
    equal(predictions["results"], reference, f"{name} withheld reference")
    if not separate:
        equal(json.loads(run(f"{directory}/{checker}", f"blind/{packet}-packet.json")),
              predictions, f"{name} independent findings and mutations")
        equal(json.loads(run(f"{directory}/domain.py", f"blind/{spec}.json")), domain,
              f"{name} independent input domain")
    print(f"Matched {len(cases)} {name} case identities and reference answers.", flush=True)


def support():
    equal(run("lift/lower.py"), (ROOT / "lift/observed.txt").read_text(encoding="utf-8"),
          "physical construction")
    physical = json.loads(run("lift/check/check.py"))
    equal(physical, load("lift/check/results.json"), "physical audit")
    equal(sum(row["assignments"] for row in physical["physical_networks"]), 32736,
          "physical assignment count")
    core = json.loads(run("static-review/only/check_contacts.py"))
    equal(core["M4_contact_deleted_lost"], [19, 21, 22, 25, 26, 28], "singleton deletion")
    census = load("lift-upper/feasible-orders.json")
    static = load("verify-static-current/run/stdout.json")["results"]
    for i, k in enumerate(("3", "4")):
        actual = sorted(case.removeprefix("order-") for case, answers in static.items()
                        if case.startswith("order-") and answers[i])
        equal(actual, census[k], f"feasible threshold-{k} orders")
    rows = json.loads(run("lift/geodesic/three_rows.py"))
    equal(rows["feasible_three_orders"], census["3"], "three-row construction")
    run("lift/staircase_control.py")
    stress = json.loads(run("lift/hand-audit/stress.py"))
    equal([stress["three"]["masks"], stress["four"]["endpoint_pairs"], stress["four"]["valid_bypasses"]],
          [27648, 1999, 0], "straddling checks")
    graph = json.loads(run("lift-upper/subgraphs.py"))
    equal([graph["subsets"], graph["exact_subgraph_counts"]],
          [262144, {"3": 1, "4": 0, "5": 225}], "base-graph deletion control")
    costs = json.loads(run("uniform_prices.py", "price-input.json"))
    equal(costs, load("price-output.json"), "staircase prices")
    width = json.loads(run("capacity/compact_width.py"))
    equal([width["cases"], width["mask_checks"], width["final_widths"]], [20, 640, [9, 10]],
          "compacted chronological witnesses")
    small = run("verify-chron-current/small.py", siblings=True).splitlines()
    equal(small, ["physical threshold/word comparisons 182", "physical path/reversal comparisons 36228"],
          "physical chronology controls")
    chron = json.loads(run("verify-chron-current/disclosure_checks.py"))
    equal(chron, dict(positive_witness_inputs=64, removed_protected_mismatches=[13, 21, 25, 28, 29],
                      staircase_rows=8194, price_checks=6015, lifted_subset_checks=4128,
                      before_reversal={"A": [945, 0], "B": [945, 16], "C": [3780, 4]}),
          "chronological post-disclosure checks")
    explicit = json.loads(run("verify-static-current/disclosure_checks.py", siblings=True))
    equal(explicit["rows"], {"words": 945, "row_templates": 18, "row_truth_entries": 576},
          "static post-disclosure row checks")
    for n, counts in explicit["outside_copies_by_n"].items():
        equal(counts, physical["physical_networks"][int(n)-5]["occurrences"][5:],
              f"outside contact counts at n={n}")
    print("Matched physical constructions, order censuses, capacity witnesses and mutation checks.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registered-separately", action="store_true",
                        help="the edition builder runs the two independent searches and two generators separately")
    args = parser.parse_args()
    proof()
    independent("chron", "reversal", "reversal-domain", "check_packet.py", args.registered_separately)
    independent("static", "static", "static-spec", "check.py", args.registered_separately)
    support()
