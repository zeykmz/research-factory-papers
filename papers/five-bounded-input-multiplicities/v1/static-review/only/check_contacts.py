"""Recompute the witness as an edge-labelled directed graph. Run with Python 3."""

from collections import Counter, defaultdict
from graphlib import TopologicalSorter
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path


def split_into_edges(data):
    edges = []
    for site, label in data["labels"].items():
        edges.append((site + "-", site + "+", label))
    for a, b in data["free_arcs"]:
        edges.append((a if a == "s" else a + "+", b if b == "t" else b + "-", None))
    return edges


def paths_and_order(edges):
    incoming = TopologicalSorter()
    out = defaultdict(list)
    for a, b, label in edges:
        incoming.add(b, a)
        out[a].append((b, label))
    order = list(incoming.static_order())  # raises CycleError on any directed cycle
    paths = []

    def extend(vertex, labels):
        if vertex == "t":
            paths.append(frozenset(labels))
        for target, label in out[vertex]:
            extend(target, labels if label is None else labels | {label})

    extend("s", set())
    return paths, order


def reachable(edges, mask):
    seen = {"s"}
    while True:
        frontier = {b for a, b, label in edges
                    if a in seen and (label is None or mask & (1 << label))}
        if frontier <= seen:
            return "t" in seen
        seen.update(frontier)


def main():
    witness = Path(__file__).resolve().parents[2] / "capacity" / "dag-witness.json"
    raw = witness.read_bytes()
    data = json.loads(raw)
    edges = split_into_edges(data)
    paths, order = paths_and_order(edges)
    minimal = sorted(sorted(p) for p in set(paths) if not any(q < p for q in paths))
    labels = set(data["labels"].values())
    assert labels == set(range(5))
    masks = range(1 << len(labels))
    accepted = [m for m in masks if reachable(edges, m)]
    assert minimal == [list(c) for c in combinations(sorted(labels), 3)]
    assert accepted == [m for m in masks if m.bit_count() >= 3]

    # Physically remove the sole x4 contact from the split graph.
    mutated = edges.copy()
    mutated.remove(("M4-", "M4+", 4))
    lost = [m for m in masks if m in accepted and not reachable(mutated, m)]
    gained = [m for m in masks if m not in accepted and reachable(mutated, m)]
    assert lost == [m for m in accepted if (m & 15).bit_count() < 3]
    assert not gained
    print(json.dumps({
        "witness_sha256": sha256(raw).hexdigest(),
        "split_vertices": len(order), "topological_order": order,
        "charged_contacts": len(data["labels"]), "free_arcs": len(data["free_arcs"]),
        "occurrences_per_variable": Counter(data["labels"].values()),
        "physical_paths": len(paths), "minimal_path_label_sets": minimal,
        "accepted_decimal_masks_lsb_x0": accepted,
        "accepted_by_weight": [sum(m.bit_count() == w for m in accepted) for w in range(6)],
        "M4_contact_deleted_lost": lost, "M4_contact_deleted_gained": gained
    }, indent=2))


if __name__ == "__main__":
    main()
