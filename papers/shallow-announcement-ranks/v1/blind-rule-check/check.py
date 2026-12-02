"""Independently classify the two-color, two-equivalence truth tables."""

from collections import defaultdict
from itertools import product
import json
from pathlib import Path
import sys


def keeps(mask, color, sees_a, sees_b):
    return bool(mask & (1 << (4 * color + 2 * sees_a + sees_b)))


def first_path_color(mask):
    if keeps(mask, 0, 1, 1) and keeps(mask, 1, 1, 1):
        for color in (0, 1):
            if not keeps(mask, color, 0, 1) and not keeps(mask, 1 - color, 1, 0):
                return color
    return None


def path_worlds(first_color, count):
    """Worlds are alternating-color edges with the left endpoint of edge zero in A."""
    for i in range(count):
        color = (first_color + i) % 2
        if i % 2 == 0:
            yield (i, i + 1, color)
        else:
            yield (i + 1, i, color)


def death_rounds(mask, worlds, horizon):
    """Replay the original synchronous update on an explicit finite graph."""
    live = set(worlds)
    deaths = {}
    for round_number in range(1, horizon + 1):
        by_a = {(a, color) for a, _, color in live}
        by_b = {(b, color) for _, b, color in live}
        removed = {
            (a, b, color)
            for a, b, color in live
            if not keeps(mask, color, (a, 1 - color) in by_a, (b, 1 - color) in by_b)
        }
        if not removed:
            break
        deaths.update(dict.fromkeys(removed, round_number))
        live.difference_update(removed)
    return deaths


def predicted_death(mask, a, b, color, horizon):
    """Positive death round, or horizon + 1 for survival across the prefix."""
    for t in range(horizon):
        if not keeps(mask, color, a[1 - color] > t, b[1 - color] > t):
            return t + 1
    return horizon + 1


def supported_worlds(mask, horizon):
    """Construct the universal graph for the truncated deletion profiles."""
    profiles = set(product(range(horizon + 2), repeat=2))
    possible_a = profiles.copy()
    possible_b = profiles.copy()
    edges = {}
    for a, b in product(profiles, repeat=2):
        for color in (0, 1):
            death = predicted_death(mask, a, b, color, horizon)
            if death <= min(a[color], b[color]):
                edges[a, b, color] = death

    while True:
        attained_a = defaultdict(set)
        attained_b = defaultdict(set)
        for (a, b, color), death in edges.items():
            if death == a[color]:
                attained_a[a].add(color)
            if death == b[color]:
                attained_b[b].add(color)
        next_a = {
            a for a in possible_a if all(not a[c] or c in attained_a[a] for c in (0, 1))
        }
        next_b = {
            b for b in possible_b if all(not b[c] or c in attained_b[b] for c in (0, 1))
        }
        if next_a == possible_a and next_b == possible_b:
            return edges
        possible_a, possible_b = next_a, next_b
        edges = {world: death for world, death in edges.items()
                 if world[0] in possible_a and world[1] in possible_b}


def classify(mask):
    first = first_path_color(mask)
    if first is not None:
        for n in (4, 9, 19):
            worlds = list(path_worlds(first, 2 * n + 2))
            observed = death_rounds(mask, worlds, n)
            if any(observed.get(world) != i for i, world in enumerate(worlds[:n], 1)):
                raise ValueError(f"alternating path verification failed for mask {mask}")
        return "unbounded"

    horizon = 3
    candidate = supported_worlds(mask, horizon)
    predicted = {world: d for world, d in candidate.items() if d <= horizon}
    observed = death_rounds(mask, candidate, horizon + 1)
    if observed != predicted:
        raise ValueError(f"profile witness did not realize its predictions for mask {mask}")
    return max(observed.values(), default=0)


def check(packet_path):
    packet = json.loads(packet_path.read_text(encoding="utf-8"))
    spec_name, = packet["inputs"]
    spec_path = packet_path.resolve().parents[1] / spec_name
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    expected = {
        "colors": [0, 1],
        "opposite_bits_a": [0, 1],
        "opposite_bits_b": [0, 1],
        "truth_values": [0, 1],
        "index": "4*color + 2*sees_a + sees_b",
        "table_id": "rule-NNN, decimal zero-padded bit mask with output of input i stored at bit i",
    }
    if spec != expected:
        raise ValueError("unknown truth-table encoding")
    masks = range(1 << (len(spec["colors"]) * len(spec["opposite_bits_a"])
                       * len(spec["opposite_bits_b"])))
    names = [f"rule-{mask:03d}" for mask in masks]
    if set(packet["domain"]) != set(names) or len(packet["domain"]) != len(names):
        raise ValueError("packet does not specify the whole rule domain")

    results = {name: classify(mask) for name, mask in zip(names, masks, strict=True)}
    controls = []
    for mask, bit in ((255, 0), (0, 3), (40, 5), (136, 3)):
        name = f"rule-{mask:03d}"
        mutated_mask = mask ^ (1 << bit)
        observed = classify(mutated_mask)
        if observed == results[name]:
            raise ValueError(f"negative control did not change the result for {name}")
        controls.append({"case": name,
                         "mutation": f"flip truth-table bit {bit} to obtain rule-{mutated_mask:03d}",
                         "outcome": "rejected", "observed": observed})
    return {"results": results, "negative_controls": controls}


if __name__ == "__main__":
    print(json.dumps(check(Path(sys.argv[1])), sort_keys=True))
