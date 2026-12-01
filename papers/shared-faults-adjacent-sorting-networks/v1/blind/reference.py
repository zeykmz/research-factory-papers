"""Author's finite oracle. Enumerate label masks and execute binary inputs."""

import json
from itertools import product
from pathlib import Path


def output(values, gates, failed):
    values = list(values)
    for gap, label in gates:
        if label in failed:
            continue
        if values[gap] > values[gap + 1]:
            values[gap], values[gap + 1] = values[gap + 1], values[gap]
    return values


def solve(case):
    n, gates, prices = case["n"], case["gates"], case["prices"]
    best_cost = best_size = None
    inputs = [(bits, sorted(bits)) for bits in product((0, 1), repeat=n)]
    for mask in range(1 << len(prices)):
        failed = {i for i in range(len(prices)) if mask & (1 << i)}
        if any(output(bits, gates, failed) != target for bits, target in inputs):
            price = sum(prices[i] for i in failed)
            if best_cost is None or price < best_cost:
                best_cost = price
            if best_size is None or len(failed) < best_size:
                best_size = len(failed)
    return {"cost": best_cost, "size": best_size}


if __name__ == "__main__":
    data = json.loads(Path(__file__).with_name("instances.json").read_bytes())
    print(json.dumps({case["id"]: solve(case) for case in data}, indent=2))
