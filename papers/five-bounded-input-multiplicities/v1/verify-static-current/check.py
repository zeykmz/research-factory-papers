"""Independent exhaustive contact-path checker. Usage: python check.py PACKET [SPEC BASE GATES]."""
import json
import sys
from itertools import combinations
from pathlib import Path


def subsets(bits):
    while bits:
        item = bits & -bits
        yield item
        bits ^= item


def feasible(word, k):
    positions = range(1, len(word) + 1)
    edge = {(i, j): 1 << ix for ix, (i, j) in
            enumerate(combinations(range(len(word) + 2), 2))}
    bad = []
    positive = {}
    for length in range(len(word) + 1):
        for path in combinations(positions, length):
            labels = frozenset(word[i - 1] for i in path)
            if len(labels) > k:
                continue
            vertices = (0, *path, len(word) + 1)
            edges = sum(edge[pair] for pair in zip(vertices, vertices[1:]))
            if len(labels) == k:
                positive.setdefault(labels, []).append(edges)
            else:
                bad.append(edges)

    # A bit per path, indexed in increasing path length. For each connector,
    # precompute which paths survive its deletion.
    paths = bad + [p for group in positive.values() for p in group]
    kill = {e: 0 for e in edge.values()}
    for index, path in enumerate(paths):
        for e in subsets(path):
            kill[e] |= 1 << index
    groups = []
    index = len(bad)
    for options in positive.values():
        groups.append(((1 << len(options)) - 1) << index)
        index += len(options)
    bad_mask = (1 << len(bad)) - 1
    allowed = (1 << len(paths)) - 1
    if k >= 4:
        # Construct a graph by adding witnesses. A group can use a path only
        # when that path and the graph so far have a sound union.
        supersets = {e: mask for e, mask in kill.items()}

        def containing(edges):
            if edges not in supersets:
                first = edges & -edges
                supersets[edges] = kill[first] & containing(edges ^ first)
            return supersets[edges]

        def build(chosen, remaining, possible):
            for forbidden in bad:
                missing = forbidden & ~chosen
                if not missing:
                    return False
                possible &= ~containing(missing)
            if not remaining:
                return True
            group = min(remaining, key=lambda g: (g & possible).bit_count())
            following = [g for g in remaining if g != group]
            if not following:
                return bool(group & possible)
            return any(build(chosen | paths[i.bit_length() - 1], following, possible)
                       for i in subsets(group & possible))

        return build(0, groups, allowed & ~bad_mask)

    for p in bad:
        if p.bit_count() == 1:
            allowed &= ~kill[p]

    def search(live, required):
        group_options = [g & live for g in groups]
        if not all(group_options):
            return False
        for options in group_options:
            if options & (options - 1) == 0:
                required |= paths[options.bit_length() - 1]
        violations = live & bad_mask
        if not violations:
            return True
        # Prefer an invalid path with the fewest available deletions.
        best = None
        for path_id in subsets(violations):
            removable = paths[path_id.bit_length() - 1] & ~required
            if removable == 0:
                return False
            if best is None or removable.bit_count() < best.bit_count():
                best = removable
                if best.bit_count() == 1:
                    break
        for e in subsets(best):
            if search(live & ~kill[e], required):
                return True
            required |= e
        return False

    return search(allowed, 0)


def transfer(base, gates, outside, mask):
    edges = list(base["free_arcs"])
    for module in gates["modules"]:
        if outside >= module["threshold"]:
            edges.extend((tail, head) for tail in module["tails"] for head in module["heads"])
    reached = {"s"}
    while True:
        following = reached | {v for u, v in edges if u in reached and
                               (v == "t" or mask >> base["labels"][v] & 1)}
        if following == reached:
            return "t" in reached
        reached = following


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def main():
    packet_path = Path(sys.argv[1])
    packet = read(packet_path)
    names = list(map(Path, sys.argv[2:]))
    if not names:
        names = [next(p for p in [packet_path.parent.parent / n, packet_path.parent / n,
                                  Path(n)] if p.is_file()) for n in packet["inputs"]]
    spec, base, gates = map(read, names)
    results = {}
    for name in packet["domain"]:
        parts = name.split("-")
        if parts[0] == "slice":
            results[name] = transfer(base, gates, *map(int, parts[1:]))
        else:
            results[name] = [feasible(parts[1], k) for k in spec["orders"]["thresholds"]]
    controls = []
    for prefix in ("order", "control"):
        cases = [n for n in results if n.startswith(prefix + "-")]
        other = {}
        for name in cases:
            word = name.split("-")[1]
            permuted = "".join(sorted(word, key="21034".index))
            if permuted not in other:
                other[permuted] = [feasible(permuted, k) for k in spec["orders"]["thresholds"]]
            observed = other[permuted]
            if observed != results[name]:
                controls.append(dict(case=name, mutation="reorder contacts to " + permuted,
                                     outcome="rejected", observed=observed))
                break
    for name in results:
        if not name.startswith("slice-"):
            continue
        _, count, mask = name.split("-")
        observed = transfer(base, {"modules": []}, int(count), int(mask))
        if results[name] != observed:
            controls.append(dict(case=name, mutation="remove every outside transfer module",
                                 outcome="rejected", observed=observed))
            break
    assert len(controls) == 3
    print(json.dumps(dict(results=results, negative_controls=controls)))


if __name__ == "__main__":
    main()
