"""Reproduce the frozen ordinal audit and finite strict-ranking checks (Python 3.11+)."""

import argparse
import csv
import hashlib
import io
import json
import math
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from http.client import HTTPException
from itertools import combinations
from pathlib import Path
from runpy import run_path
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parents[1]
ORDERS = "falsification/interval-orders.json"
DOMAIN = "falsification/interval-domain.json"
PANEL = "falsification/panel-packet.json"
BALLOTS = "falsification/ballot-packet.json"
MANIFEST = "exploration/interval-input.json"
TOTALS = "exploration/denominators/correct_totals.csv"
SIZES_URL = "https://www.cs.ucr.edu/~eamonn/time_series_data_2018/DataSummary.csv"
SIZES_HASH = "7fe2428588c5d513b88df2c480d71e25e4f113e8ad695e21ee2057dfac53c3ac"
WITNESS = {"HouseTwenty", "Meat", "MoteStrain", "PigAirwayPressure"}

# Byte digests of original protocol inputs and outputs, including their line endings.
FROZEN = {
    ORDERS: "0fcfed18ddbee25d7b65db893683c68a19e3705c4286de4b1b919d79efc82f8f",
    DOMAIN: "d08ac0b17079e4c251f19336d223db07f1797c6fbd7acb78f8e499f519397449",
    PANEL: "6e1aeb04d23664e521cbf7f41d9cda31a5a65d4f8d474052039843a400317a79",
    BALLOTS: "56d0d36d5a75664eebc390252c4f6d56d7d048cd0e5deb15998f3d5b149b1459",
    MANIFEST: "ec0dc6502fb6bbbeced1efa0fe904c5758fefd8ab547af90b692559ef33190b2",
    "falsification/ballot-inputs.json": "275762c5a442a8cb44cca78a433714777822b7337c8bdb0cc8b74599d3937941",
    "falsification/ballot-expected.json": "acfba33e5a9c46fe4a3b31abb17be18fbe0f315c666ea1e464a0ef84358a0669",
    "falsification/panel-expected.json": "1fe67a0fa871fec94ee4d9ac8fa9817ad042000195a2cb606b5305c676e3f693",
    "verify-interval/check.py": "68832397bb8865820bc52953b7d477a9a0fb5a11e70a61c77b30057b87136e20",
    "verify-interval/domain.py": "40556da148471bad01ec53b5a08ae4f221580d7383b9feb5a4327f56b6eeca02",
    "verify-interval/run/stdout.json": "bd685fadbf15a7fc888b6deb1642ed0456deafcc131022609a3ae9400b7b2f9e",
    "verify-interval/domain-run/stdout.json": "fcb0571dbb57c148b68d068bd27b63537ed01f853fbc0d648c403ae1d85207de",
    "verify-interval/post-audit.txt": "dd8d0b5abcfd0af04a91f225e89b470659d157ad55db6f999c829092709434ca",
    "verify-strict/check.py": "2be68e57a6196229d796db2db477583a25e5a191a194fcab08609a6430ad8a7a",
    "verify-strict/run/stdout.json": "c6dd4ada89c3677b1046b20f11582dd78ed20bc7a1e2af12f79f99a2423a7afd",
}
PACKAGE = sorted([
    *FROZEN, "reproduction/run.py", "paper/v1/REPRODUCE.md",
    "falsification/panel_reference.py", "verify-interval/post_audit.py",
    "verify-strict/probe.py", "verify-strict/gadgets.py",
])


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads((ROOT / path).read_bytes())


def run(*args):
    # probe.py imports its sibling check.py, so retain the script's own import path.
    return subprocess.check_output(
        [sys.executable, "-E", "-B", "-X", "utf8", *args], cwd=ROOT, encoding="utf-8"
    )


def rank2(scores, method):
    """Doubled midrank in a larger-is-better row."""
    return 1 + sum(2 * (v > scores[method]) + (v == scores[method]) for v in scores.values())


def check_margins(data):
    models = data["methods"]
    scores = {label: dict(zip(models, (-v for v in order), strict=True))
              for label, order in data["orders"].items()}
    totals = [sum(rank2(row, m) for row in scores.values()) for m in models]
    require(totals == [874, 580, 551, 630, 1251, 1011, 1375], "intact rank sums differ")
    for drop, expected in ((None, [29, 2]), ("STSF", [21, -4])):
        gaps = {}
        for label, row in scores.items():
            retained = {m: v for m, v in row.items() if m != drop}
            gaps[label] = rank2(retained, "DrCIF") - rank2(retained, "QUANT")
        observed = [sum(gaps.values()), sum(v for k, v in gaps.items() if k not in WITNESS)]
        require(observed == expected, "witness rank-sum margin differs")


def check_integer_panel(data, totals, sizes):
    models = data["methods"]
    require(set(totals) == set(sizes) == set(data["orders"]), "dataset labels differ")
    rows = {}
    ties = 0
    smallest = 1
    for label in sorted(totals):
        scores = totals[label]
        denom = 30 * sizes[label]
        require(denom > 0 and set(scores) == set(models), f"incomplete totals: {label}")
        require(all(0 <= v <= denom for v in scores.values()), f"invalid total: {label}")
        rows[label] = [sum(v > scores[m] for v in scores.values()) for m in models]
        for a, b in combinations(scores.values(), 2):
            if a == b:
                ties += 1
            else:
                smallest = min(smallest, Fraction(abs(a - b), denom))
    require(rows == data["orders"], "integer reconstruction differs from frozen ordinal matrix")
    require((len(rows), ties, smallest) == (112, 69, Fraction(1, 82360)), "integer audit differs")
    print("Integer totals reproduce all 112 labelled orders; 69 tied pairs; minimum gap 1/82360.")


def read_totals(path):
    totals, sizes = {}, {}
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            label, model = row["dataset"], row["classifier"]
            size = int(row["test_size"])
            require(sizes.setdefault(label, size) == size, f"inconsistent test size: {label}")
            scores = totals.setdefault(label, {})
            require(model not in scores, f"repeated total: {label}, {model}")
            scores[model] = int(row["correct_over_30_resamples"])
    return totals, sizes


def source_check(source_dir):
    manifest = read_json(MANIFEST)
    models = sorted(manifest["input_sha256"])
    revision = manifest["revision"]
    upstream = f"https://cdn.jsdelivr.net/gh/{manifest['repository']}@{revision}/"

    def read_source(item):
        name, urls, expected = item
        if source_dir:
            raw = (source_dir / name).read_bytes()
        else:
            for url in urls:
                try:
                    with urlopen(url, timeout=45) as response:
                        raw = response.read()
                    break
                except (OSError, HTTPException) as error:
                    last_error = error
            else:
                raise RuntimeError(f"Could not retrieve {name}; supply its pinned bytes with --source-dir") from last_error
        require(hashlib.sha256(raw).hexdigest() == expected, f"source SHA-256 mismatch: {name}")
        return name, io.StringIO(raw.decode("utf-8-sig"))

    sources = [("DataSummary.csv", [SIZES_URL, SIZES_URL], SIZES_HASH)]
    for model in models:
        path = manifest["path_template"].format(model=model)
        raw_url = f"https://raw.githubusercontent.com/{manifest['repository']}/{revision}/{path}"
        sources.append((Path(path).name, [upstream + path, raw_url], manifest["input_sha256"][model]))
    with ThreadPoolExecutor(max_workers=8) as pool:
        inputs = dict(pool.map(read_source, sources))
    sizes = {r["Name"].strip(): int(r["Test "]) for r in csv.DictReader(inputs["DataSummary.csv"])}
    totals, decimal, binary, folds = {}, {}, {}, {}
    worst = Fraction()
    for model in models:
        reader = csv.reader(inputs[f"{model}_accuracy.csv"])
        require(next(reader) == ["Resamples:", *map(str, range(30))], "unexpected resample header")
        for label, *cells in reader:
            for table in (totals, decimal, binary, folds):
                table.setdefault(label, {})
            require(len(cells) == 30 and model not in totals[label], f"malformed score row: {label}")
            values = list(map(Fraction, cells))
            size = sizes[label]
            recovered = [round(x * size) for x in values]
            require(all(0 <= x <= 1 and abs(x - Fraction(k, size)) <= Fraction(1, 2**52)
                        and abs(x * size - k) < Fraction(1, 2)
                        for k, x in zip(recovered, values)), f"ambiguous correct counts: {label}")
            worst = max(worst, *(abs(x * size - k) for x, k in zip(values, recovered)))
            totals[label][model] = sum(recovered)
            folds[label][model] = recovered
            decimal[label][model] = sum(values) / 30
            acc = 0.0
            for cell in cells:
                acc += float(cell)
            binary[label][model] = acc / 30
    orders = {label: [sum(x > scores[m] for x in scores.values()) for m in models]
              for label, scores in sorted(totals.items())}
    data = {"methods": models, "incumbent": manifest["incumbent"], "orders": orders}
    # The frozen packet used compact JSON and a final CRLF on Windows.
    encoded = (json.dumps(data, separators=(",", ":")) + "\r\n").encode("utf-8")
    require(hashlib.sha256(encoded).hexdigest() == FROZEN[ORDERS], "original ordinal digest differs")
    labels = orders.keys()
    check_integer_panel(data, totals, {label: sizes[label] for label in labels})
    check_margins(data)
    require(worst == Fraction("1.6e-12"), "maximum correct-count residual differs")
    live = sorted(labels - WITNESS)
    cardinal = sum(decimal[d]["QUANT"] - decimal[d]["DrCIF"] for d in live) / len(live)
    require(round(100 * cardinal, 3) == Fraction("0.131"), "witness accuracy margin differs")
    fold_gaps = []
    for i in range(30):
        margin = 0
        for label in live:
            scores = {m: folds[label][m][i] for m in models if m != "STSF"}
            margin += rank2(scores, "DrCIF") - rank2(scores, "QUANT")
        fold_gaps.append(margin)
    require(sum(v < 0 for v in fold_gaps) == 22, "witness resample sign count differs")
    classify = run_path(str(ROOT / "falsification/panel_reference.py"))["classify"]
    tolerance = Fraction(manifest["tolerance"])
    for label, means in decimal.items():
        require([sum(x > means[m] + tolerance for x in means.values()) for m in models]
                == data["orders"][label], f"archived tolerance order differs: {label}")
    for table, expected in ((decimal, [4288, 3396]), (binary, [13209, 14905])):
        # classify expects smaller-is-better values. A sign flip preserves exact ties.
        rows = [{m: -x for m, x in row.items()} for row in table.values()]
        outcomes = [classify(rows, [m for m in models if m != drop], data["incumbent"], 4)[4]
                    for drop in models if drop != data["incumbent"]]
        require([sum(row[i] for row in outcomes) for i in (1, 2)] == expected,
                "floating-point or literal-decimal sensitivity differs")
        if table is binary:
            require(classify(rows, models, data["incumbent"], 4)[4][1] == 50,
                    "binary64 row-only strict count differs")
    print("Eight source hashes and 23520 score cells verified; numerical sensitivity reproduced.")
    print("STSF witness: QUANT leads by 0.131 accuracy percentage points; DrCIF leads on ranks on 22 of 30 resamples.")
    return data


def replay():
    for path, expected in FROZEN.items():
        require(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected,
                f"frozen SHA-256 mismatch: {path}")
    strata = json.loads(run("verify-interval/domain.py", DOMAIN))
    require(strata == read_json("verify-interval/domain-run/stdout.json"), "independent domain mismatch")
    cases = [case for group in strata["strata"].values() for case in group]
    require(len(cases) == len(set(cases)) == 35 and cases == read_json(PANEL)["domain"],
            "incomplete or duplicated stratum")
    report = json.loads(run("verify-interval/check.py", PANEL))
    require(report == read_json("verify-interval/run/stdout.json"), "blind panel output mismatch")
    rows = report["results"]
    require(rows == json.loads(run("falsification/panel_reference.py"))
            == read_json("falsification/panel-expected.json"), "panel reference mismatch")
    require(set(cases) == set(rows) and all(sum(rows[c]) == math.comb(112, int(c.rsplit("_", 1)[1]))
                                            for c in cases), "stratum denominator mismatch")
    joint = [rows[group[4]] for name, group in strata["strata"].items() if name != "ALL"]
    require(list(map(sum, zip(*joint))) == [37262083, 983, 1854], "joint configuration count mismatch")
    print("35 strata and eight panel mutations reproduced; 983 strict defeats and 1854 ties in 37264920 configurations.")
    post = run("verify-interval/post_audit.py").splitlines()
    require(post == (ROOT / "verify-interval/post-audit.txt").read_text("utf-8").splitlines(),
            "cross-panel overlap, margins, witnesses or synthetic controls differ")
    print("Four-task subsets: 141 strict for both omissions, 842 strict for at least one.")


def check_ballots():
    strict = json.loads(run("verify-strict/check.py", BALLOTS))
    require(strict == read_json("verify-strict/run/stdout.json")
            and strict["results"] == read_json("falsification/ballot-expected.json"),
            "strict ranking controls or optima differ")
    require(json.loads(run("verify-strict/probe.py")) == {
        "profiles": 2924, "signed_budget_instances": 34044, "sparse_budget_instances": 20190
    }, "frequency-one probe mismatch")
    require(run("verify-strict/gadgets.py").splitlines() == [
        "Balanced source graph and k instances: 42",
        "Doubled frequency-two source graphs: 64 strict yes: 23 strict no: 41"
    ], "finite graph controls differ")
    print("Seven strict profiles and three mutations matched; 20190 sparse cases, 42 biclique and 64 frequency-two graph cases passed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list-files", action="store_true", help="print the complete stand-alone reproduction file list")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--from-source", action="store_true", help="read eight primary CSVs over HTTPS")
    group.add_argument("--source-dir", type=Path, help="read the same eight CSVs from this directory")
    args = parser.parse_args()
    if args.list_files:
        print("\n".join(PACKAGE))
        return
    require(sys.version_info >= (3, 11), "Python 3.11 or newer required")
    replay()
    check_ballots()
    data = read_json(ORDERS)
    check_margins(data)
    if (ROOT / TOTALS).is_file():
        print("Reconstructing from the local dataset-classifier integer totals.")
        check_integer_panel(data, *read_totals(ROOT / TOTALS))
    elif not (args.source_dir or args.from_source):
        print("Input for this replay: frozen ordinal matrix. Use --from-source for score reconstruction.")
    if args.from_source or args.source_dir:
        require(source_check(args.source_dir) == data, "fresh acquisition differs from local orders")
    print("PASS: frozen benchmark and strict-ranking controls.")


if __name__ == "__main__":
    main()
