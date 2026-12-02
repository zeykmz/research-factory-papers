import itertools
import json
import sys
from pathlib import Path


def subsets(values, limit):
    for size in range(min(limit, len(values)) + 1):
        yield from itertools.combinations(values, size)


def minimum_margin(orders, row_budget, name_budget):
    candidates = set(orders[0])
    names = sorted(candidates - {"A", "B"})
    if any(len(order) != len(names) + 2 or set(order) != candidates for order in orders):
        raise ValueError("Every ballot must rank all candidates exactly once")

    margins = []
    for removed_names in subsets(names, name_budget):
        removed_names = set(removed_names)
        reranked = [
            [candidate for candidate in order if candidate not in removed_names]
            for order in orders
        ]
        row_margins = [order.index("B") - order.index("A") for order in reranked]
        for removed_rows in subsets(range(len(orders)), min(row_budget, len(orders) - 1)):
            retained_margin = sum(
                margin for index, margin in enumerate(row_margins) if index not in removed_rows
            )
            margins.append(retained_margin)
    return min(margins)


def solve(profile):
    orders = profile["orders"]
    row_budget, name_budget = profile["r"], profile["c"]
    budget_pairs = ((row_budget, 0), (0, name_budget), (row_budget, name_budget))
    return [minimum_margin(orders, rows, names) for rows, names in budget_pairs]


def main(packet_path):
    packet = json.loads(packet_path.read_text(encoding="utf-8"))
    profiles = json.loads(Path(packet["inputs"][0]).read_text(encoding="utf-8"))
    results = {case: solve(profiles[case]) for case in packet["domain"]}
    changes = {
        "strict": ("Set the name budget to zero", {"c": 0}),
        "signed": (
            "Reverse A and B in the fourth ballot",
            {"orders": [*profiles["signed"]["orders"][:-1], "BAXY"]},
        ),
        "fullRowCap": ("Set the row budget to zero", {"r": 0}),
        "frequencyOne": ("Reduce the name budget to one", {"c": 1}),
        "joint": ("Set the name budget to zero", {"c": 0}),
        "emptyAxis": ("Raise the row budget to one", {"r": 1}),
        "onlyFinalists": ("Set the row budget to zero", {"r": 0}),
    }
    controls = []
    for case in packet["domain"]:
        description, override = changes[case]
        observed = solve({**profiles[case], **override})
        if observed == results[case]:
            raise AssertionError(f"Negative control did not change the result for {case}")
        controls.append({"case": case, "mutation": description, "outcome": "rejected", "observed": observed})
    print(json.dumps({"results": results, "negative_controls": controls}))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
