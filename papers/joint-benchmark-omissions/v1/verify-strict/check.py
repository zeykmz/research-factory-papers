"""Blind exhaustive reranking of the raw strict ballots. Run from project root."""

import itertools
import json
import sys
from pathlib import Path


def choices(items, limit):
    for size in range(min(limit, len(items)) + 1):
        yield from itertools.combinations(items, size)


def minimum(orders, row_budget, name_budget, reserve=1):
    third_names = sorted(set(orders[0]) - {"A", "B"})
    optimum = None
    for hidden in choices(third_names, name_budget):
        reranked = [[name for name in ballot if name not in hidden] for ballot in orders]
        margins = [ballot.index("B") - ballot.index("A") for ballot in reranked]
        for dropped in choices(range(len(orders)), min(row_budget, len(orders) - reserve)):
            value = sum(margin for row, margin in enumerate(margins) if row not in dropped)
            if optimum is None or value < optimum:
                optimum = value
    return optimum


def triple(case, reserve=1):
    rows, r, c = case["orders"], case["r"], case["c"]
    return [minimum(rows, rb, cb, reserve) for rb, cb in ((r, 0), (0, c), (r, c))]


def main():
    packet = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    data = json.loads(Path(packet["inputs"][0]).read_text(encoding="utf-8"))
    results = {label: triple(data[label]) for label in packet["domain"]}
    modifications = [
        ("fullRowCap", "permit deleting the final ballot", triple(data["fullRowCap"], reserve=0)),
        ("strict", "forbid name deletions", triple(dict(data["strict"], c=0))),
        ("signed", "exchange finalist identities in all orders",
         triple(dict(data["signed"], orders=[row.translate(str.maketrans("AB", "BA"))
                                              for row in data["signed"]["orders"]]))),
    ]
    controls = []
    for label, change, output in modifications:
        if results[label] == output:
            raise ValueError(f"Mutation was undetected for {label}")
        controls.append(dict(case=label, mutation=change, outcome="rejected", observed=output))
    print(json.dumps(dict(results=results, negative_controls=controls), sort_keys=True))


if __name__ == "__main__":
    main()
