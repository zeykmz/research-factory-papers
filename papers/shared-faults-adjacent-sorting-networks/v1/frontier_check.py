"""Author-side exact weighted DP with full commitment on each active label."""

import json
from itertools import permutations
from pathlib import Path
from random import Random

from blind.reference import output, solve
from reduction_check import compare_all, input_columns


def frontier_margin(n, gates, prices):
    # Backward path states store (left moves, right moves, failed active labels).
    first, last = {}, {}
    for t, (_, j) in enumerate(gates):
        if j is not None and j >= 0:
            first.setdefault(j, t)
            last[j] = t
    width = max((sum(first[j] <= t < last[j] for j in first) for t in range(len(gates))), default=0)
    best = None
    for k in range(1, n):
        states = {(0, 0, 0): 0}
        for t in reversed(range(len(gates))):
            gap, label = gates[t]
            gap += 1  # The backward path runs through prefix indices 1,...,n-1.
            token = 0 if label is None or label < 0 else 1 << label
            entering = bool(token and last[label] == t)
            leaving = bool(token and first[label] == t)
            next_states = {}
            for (left, right, mask), cost in states.items():
                options = [(mask, cost)]
                if entering:
                    options.append((mask | token, cost + prices[label]))
                for active, price in options:
                    committed = active & ~token if leaving else active
                    if gap != k - left + right or active & token:
                        targets = [(left, right)]
                    else:
                        targets = []
                        if left + 1 < k:
                            targets.append((left + 1, right))
                        if right + 1 < n - k:
                            targets.append((left, right + 1))
                    for a, b in targets:
                        key = (a, b, committed)
                        if key not in next_states or price < next_states[key]:
                            next_states[key] = price
            states = next_states
        if states:
            value = min(states.values())
            if best is None or value < best:
                best = value
    return best, width


def position_charging(case):
    prices, gates = [], []
    for i, j in case["gates"]:
        if j is None or j < 0:
            gates.append((i, j))
        else:
            gates.append((i, len(prices)))
            prices.append(case["prices"][j])
    return frontier_margin(case["n"], gates, prices)[0]


def exhaustive(n, gates, prices, check_permutations=False):
    columns = input_columns(n)
    best = size = None
    perms = list(permutations(range(n))) if check_permutations else []
    count = 0
    for mask in range(1 << len(prices)):
        failed = {j for j in range(len(prices)) if mask & (1 << j)}
        good = compare_all(columns, gates, failed)
        if check_permutations:
            correct = True
            for perm in perms:
                count += 1
                result = output(perm, gates, failed)
                if result != sorted(perm):
                    correct = False
            assert good == correct
        if not good:
            price = sum(prices[j] for j in failed)
            best = price if best is None else min(price, best)
            size = len(failed) if size is None else min(size, len(failed))
    return best, size, count


def run():
    base = Path(__file__).parent / "blind"
    cases = json.loads((base / "instances.json").read_bytes())
    expected = json.loads((base / "expected.json").read_bytes())
    checks = {"named_cases":len(cases), "named_label_masks":0, "named_permutation_runs":0}
    mutations = {}
    for case in cases:
        n, gates, prices = case["n"], case["gates"], case["prices"]
        best, size, count = exhaustive(n, gates, prices, True)
        assert solve(case) == expected[case["id"]] == {"cost":best, "size":size}
        assert frontier_margin(n, gates, prices)[0] == best
        checks["named_permutation_runs"] += count
        checks["named_label_masks"] += 1 << len(prices)
        positional = position_charging(case)
        if positional != best:
            mutations[case["id"]] = {"physical_label_cost":best, "independent_position_cost":positional}
    seed = 20261201
    rng = Random(seed)
    widths = {}
    checks.update({"random_cases":0, "random_label_masks":0, "random_binary_words":0,
                   "random_finite_positive":0,"random_zero":0,"random_unbreakable":0})
    for case_index in range(600):
        n, q = rng.randrange(2, 7), rng.randrange(8)
        prices = [rng.choice((0, 1, 2, 5, 13, 97)) for _ in range(q)]
        gaps = [rng.randrange(n - 1) for _ in range(rng.randrange(2 * n + 1))]
        if case_index % 2:
            gaps += [i for limit in range(n - 1, 0, -1) for i in range(limit)]
        gates = [(i, rng.randrange(-1, q)) for i in gaps]
        best = exhaustive(n, gates, prices)[0]
        got, width = frontier_margin(n, gates, prices)
        assert got == best, (n, gates, prices, got, best)
        widths[width] = widths.get(width, 0) + 1
        checks["random_cases"] += 1
        checks["random_label_masks"] += 1 << q
        checks["random_binary_words"] += 1 << (q + n)
        name = "unbreakable" if best is None else ("zero" if best == 0 else "finite_positive")
        checks["random_" + name] += 1
    return {"seed":seed,"counts":checks,"observed_cut_width_counts":widths,"position_cost_mutants":mutations}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
