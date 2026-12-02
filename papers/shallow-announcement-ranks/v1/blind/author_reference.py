"""Recompute author references for the two public-announcement challenges."""

import json
import sys
from itertools import product
from pathlib import Path


def deletion_rounds(mask, colors, agents):
    alive = set(range(len(colors)))
    eliminated = [None] * len(colors)
    for step in range(1, len(colors) + 2):
        mixes = [{(classes[w], colors[w]) for w in alive} for classes in agents]
        remove = set()
        for world in alive:
            c = colors[world]
            bits = [(labels[world], 1 - c) in accessible for labels, accessible in zip(agents, mixes, strict=True)]
            if not (mask & (1 << (4 * c + 2 * bits[0] + bits[1]))):
                remove.add(world)
        if not remove:
            return eliminated, step - 1
        for world in remove:
            eliminated[world] = step
        alive -= remove
    raise AssertionError("finite domains must stabilize")


def paths(size):
    for p, link in product(range(2), repeat=2):
        labels = [list(range(size)), list(range(size))]
        for left in range(size - 1):
            labels[(left + link) % 2][left + 1] = left
        yield [p ^ (i % 2) for i in range(size)], labels, link


def classification(spec):
    masks = range(len(spec["truth_values"]) ** (len(spec["colors"]) * len(spec["opposite_bits_a"]) * len(spec["opposite_bits_b"])))
    witnesses = [path for n in range(1, 8) for path in paths(n)]
    result = {}
    for m in masks:
        both_fully_mixed = m & 0x88 == 0x88
        rejecting_pair = not (m & 0x42) or not (m & 0x24)
        result[f"rule-{m:03d}"] = "unbounded" if both_fully_mixed and rejecting_pair else max(
            deletion_rounds(m, colors, labels)[1] for colors, labels, _ in witnesses)
    return result


def projects_to_source(case, start, colors, first_link):
    originals = case["colors"]
    relations = case["a"], case["b"]
    for direction in (-1, 1):
        here = start
        possible = {case["target"]}
        while 0 <= here + direction < len(colors):
            there = here + direction
            labels = relations[(first_link + min(here, there)) % 2]
            accessible = {labels[i] for i in possible}
            possible = {i for i, c in enumerate(originals) if c == colors[there] and labels[i] in accessible}
            if not possible:
                return False
            here = there
    return True


def transfers(spec):
    outcomes = {}
    for case in spec["cases"]:
        gone, _ = deletion_rounds(case["mask"], case["colors"], (case["a"], case["b"]))
        target = case["target"]
        if target is None:
            outcomes[case["id"]] = [None, None]
            continue
        horizon = case["horizon"]

        def truncate(time):
            return time if time is not None and time <= horizon else None

        t = truncate(gone[target])
        smallest = next(n for n in range(1, 2 * horizon + 2) if any(
            c == case["colors"][target] and truncate(time) == t and projects_to_source(case, i, colors, link)
            for colors, labels, link in paths(n)
            for i, (c, time) in enumerate(zip(colors, deletion_rounds(case["mask"], colors, labels)[0], strict=True))))
        outcomes[case["id"]] = [t, smallest]
    return outcomes


if __name__ == "__main__":
    packet = json.loads(Path(sys.argv[1]).read_bytes())
    spec = json.loads(Path(packet["inputs"][0]).read_bytes())
    results = transfers(spec) if "cases" in spec else classification(spec)
    if set(results) != set(packet["domain"]):
        raise ValueError("packet omits or adds an input identity")
    print(json.dumps(results, sort_keys=True, indent=2))
