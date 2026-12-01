"""Finite exhaustive oracle. Run from the project directory with a packet path."""
import itertools
import json
import sys
from copy import deepcopy
from pathlib import Path


def optimum(instance):
    n = instance["n"]
    prices = instance["prices"]
    gates = instance["gates"]
    best_cost = best_size = None
    for failed_bits in range(1 << len(prices)):
        active = [i for i, j in gates if j in (None, -1) or not (failed_bits >> j & 1)]
        for original in itertools.permutations(range(n)):
            wires = list(original)
            for i in active:
                if wires[i] > wires[i + 1]:
                    wires[i], wires[i + 1] = wires[i + 1], wires[i]
            if wires != sorted(original):
                size = failed_bits.bit_count()
                cost = sum(p for j, p in enumerate(prices) if failed_bits >> j & 1)
                best_cost = cost if best_cost is None else min(cost, best_cost)
                best_size = size if best_size is None else min(size, best_size)
                break
    return {"cost": best_cost, "size": best_size}


def main():
    packet = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    cases = {}
    for name in packet["inputs"]:
        for instance in json.loads(Path(name).read_text(encoding="utf-8")):
            cases[instance["id"]] = instance
    results = {name: optimum(cases[name]) for name in packet["domain"]}
    controls = []
    for name, mutation in [
        ("n01", "protect the second occurrence"),
        ("n02", "remove every gate"),
        ("n09", "increase price of label zero by one"),
        ("n11", "append one protected gate at wire zero"),
    ]:
        changed = deepcopy(cases[name])
        if name == "n01":
            changed["gates"][1][1] = None
        elif name == "n02":
            changed["gates"] = []
        elif name == "n09":
            changed["prices"][0] += 1
        else:
            changed["gates"].append([0, -1])
        observed = optimum(changed)
        if observed == results[name]:
            raise AssertionError(f"mutation failed to alter optimum for {name}")
        controls.append(dict(case=name, mutation=mutation, outcome="rejected", observed=observed))
    print(json.dumps(dict(results=results, negative_controls=controls), sort_keys=True))


if __name__ == "__main__":
    main()
