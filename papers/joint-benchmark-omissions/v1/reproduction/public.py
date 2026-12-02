"""Audit a frozen panel using histograms of doubled rank margins (Python 3.11+)."""

import argparse
import hashlib
import json
import math
from collections import Counter
from pathlib import Path
from runpy import run_path


ROOT = Path(__file__).resolve().parents[1]
shared = run_path(str(ROOT / "reproduction/run.py"))
read_json, require, run = (shared[k] for k in ("read_json", "require", "run"))
HISTOGRAM = "reproduction/margins.json"
PUBLIC = sorted([
    "reproduction/public.py", "reproduction/run.py", HISTOGRAM, "paper/v1/REPRODUCE.md",
    "falsification/interval-domain.json", "verify-interval/domain.py",
    "verify-interval/domain-run/stdout.json", "falsification/panel-expected.json",
    "falsification/panel_reference.py", "exploration/interval-input.json",
    "falsification/ballot-inputs.json", "falsification/ballot-expected.json",
    "falsification/ballot-packet.json", "verify-strict/check.py", "verify-strict/run/stdout.json",
    "verify-strict/probe.py", "verify-strict/gadgets.py",
])


def derive(data):
    """Construct the archived aggregates from the primary ordinal inputs."""
    models, leader = data["methods"], data["incumbent"]
    margins, four = {}, {}
    for omitted in ["ALL", *(m for m in models if m != leader)]:
        indices = [i for i, name in enumerate(models) if name != omitted]
        columns = {models[i]: [] for i in indices if models[i] != leader}
        for row in data["orders"].values():
            ranks = {models[i]: 1 + sum(2 * (row[j] < row[i]) + (row[j] == row[i])
                                        for j in indices) for i in indices}
            for m, col in columns.items():
                col.append(ranks[m] - ranks[leader])
        margins[omitted] = {m: [list(x) for x in sorted(Counter(col).items())]
                            for m, col in columns.items()}
        if omitted in ("STSF", "TSF"):
            four[omitted] = columns["DrCIF"]
    joint = Counter(zip(four["STSF"], four["TSF"], strict=True))
    return {
        "task_count": len(data["orders"]), "incumbent": leader,
        "ordinate": "twice rival midrank minus twice incumbent midrank",
        "panel_rival_histograms": margins,
        "joint_DrCIF_STSF_TSF": [[a, b, count] for (a, b), count in sorted(joint.items())],
    }


def parse_histogram(records, dimension, n):
    freq = {}
    for row in records:
        key, count = tuple(row[:-1]), row[-1]
        require(len(key) == dimension and all(type(v) is int for v in row), "invalid histogram bin")
        require(count > 0 and key not in freq, "duplicate bin or nonpositive multiplicity")
        freq[key] = count
    require(sum(freq.values()) == n, "margin multiplicities do not sum to the task count")
    return freq


def subset_sums(freq, budget):
    """Coefficient of t^k in product_v (1 + t x^v)^freq[v], also for vector v."""
    zero = (0,) * len(next(iter(freq)))
    ways = [Counter({zero: 1})] + [Counter() for _ in range(budget)]
    for vector, count in freq.items():
        for k in range(budget, 0, -1):
            for j in range(1, min(k, count) + 1):
                mult = math.comb(count, j)
                for prev, ways_before in ways[k-j].items():
                    key = tuple(a + j*b for a, b in zip(prev, vector))
                    ways[k][key] += mult * ways_before
    return ways


def min_gaps(freq, budget):
    values = sorted((v for (v,), count in freq.items() for _ in range(count)), reverse=True)
    return [sum(values) - sum(values[:k]) for k in range(budget + 1)]


def empirical(hist, strata):
    spec = read_json(shared["DOMAIN"])
    n, budget, leader = hist["task_count"], spec["maximum_omitted_tasks"], spec["incumbent"]
    require((n, budget, hist["incumbent"]) == (112, 4, leader), "panel dimensions differ")
    panels = hist["panel_rival_histograms"]
    require(set(panels) == set(strata), "omitted-method domain differs")
    outcomes, cross = {}, {}
    for omitted, rivals in panels.items():
        require(set(rivals) == set(spec["methods"]) - {omitted, leader}, "rival domain differs")
        possible = {}
        for rival, bins in rivals.items():
            freq = parse_histogram(bins, 1, n)
            minima = min_gaps(freq, budget)
            if min(minima) <= 0:
                possible[rival] = freq
        # A single marginal is sufficient only when the sharp bounds eliminate
        # every other rival at every exact k. Enforce that property on these data.
        expected = {"DrCIF"} if omitted in ("STSF", "TSF") else set()
        require(possible.keys() == expected, f"sharp per-rival screen differs: {omitted}")
        if possible:
            col = possible["DrCIF"]
            cross[omitted] = col
            margin = sum(v * count for (v,), count in col.items())
            ways = subset_sums(col, budget)
        for k, case in enumerate(strata[omitted]):
            count = math.comb(n, k)
            lost = tied = 0
            if possible:
                require(sum(ways[k].values()) == count, f"labelled subset total differs: {case}")
                lost = sum(mult for (v,), mult in ways[k].items() if v > margin)
                tied = ways[k][(margin,)]
            outcomes[case] = [count - lost - tied, lost, tied]
    require(outcomes == read_json("falsification/panel-expected.json"), "frozen 35-cell count table differs")
    at_four = [outcomes[group[4]] for m, group in strata.items() if m != "ALL"]
    require(list(map(sum, zip(*at_four))) == [37262083, 983, 1854], "joint totals differ")
    print("35 strata; all rival bounds checked; 983 strict defeats and 1854 ties in 37264920 configurations.")

    both = parse_histogram(hist["joint_DrCIF_STSF_TSF"], 2, n)
    totals = []
    for index, omitted in enumerate(("STSF", "TSF")):
        projected = Counter()
        for pair, count in both.items():
            projected[(pair[index],)] += count
        require(projected == cross[omitted], "paired and univariate marginal counts differ")
        totals.append(sum(v * count for (v,), count in projected.items()))
    signs = Counter()
    for vector, count in subset_sums(both, budget)[budget].items():
        sign = tuple((a > b) - (a < b) for a, b in zip(totals, vector))
        signs[sign] += count
    expected = [141, 60, 339, 65, 117, 957, 237, 538, 6208366]
    require([signs[(a,b)] for a in (-1, 0, 1) for b in (-1, 0, 1)] == expected,
            "paired 3 x 3 outcome table differs")
    union = sum(count for pair, count in signs.items() if -1 in pair)
    require(sum(signs.values()) == math.comb(n, 4) and union == 842, "distinct-subset tally differs")
    print("Paired four-task subsets: 141 strict for both omissions; 842 strict for at least one.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list-files", action="store_true", help="list every public replay file")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--from-source", action="store_true", help="reconstruct all ordinates from eight pinned source tables over HTTPS")
    source.add_argument("--source-dir", type=Path, help="read hash-checked source tables from this directory")
    source.add_argument("--orders", type=Path, help="verify histograms from a locally supplied ordinal panel")
    args = parser.parse_args()
    if args.list_files:
        print("\n".join(PUBLIC))
        return
    for name in PUBLIC:
        if name in shared["FROZEN"]:
            require(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == shared["FROZEN"][name],
                    f"frozen input or reference digest differs: {name}")
    hist = read_json(HISTOGRAM)
    domain = json.loads(run("verify-interval/domain.py", shared["DOMAIN"]))
    require(domain == read_json("verify-interval/domain-run/stdout.json"), "independent domain differs")
    empirical(hist, domain["strata"])
    shared["check_ballots"]()
    if args.orders or args.from_source or args.source_dir:
        if args.orders:
            content = args.orders.read_bytes()
            require(hashlib.sha256(content).hexdigest() == shared["FROZEN"][shared["ORDERS"]],
                    "supplied ordinal file differs from the frozen input")
            data = json.loads(content)
        else:
            data = shared["source_check"](args.source_dir)
        require(derive(data) == hist, "rebuilt histograms differ")
        print("All public histograms matched the reconstructed frozen labelled ordinal matrix.")
    print("PASS: aggregate benchmark and strict-ranking controls.")


if __name__ == "__main__":
    main()
