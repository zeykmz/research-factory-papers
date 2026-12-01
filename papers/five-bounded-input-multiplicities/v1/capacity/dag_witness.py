"""Evaluate a static contact DAG; independently enumerate its simple path label sets."""
from collections import Counter
from graphlib import TopologicalSorter
import json
from pathlib import Path


def evaluate(graph):
    labels = graph["labels"]
    incoming = {v: [] for v in ["s", *labels, "t"]}
    outgoing = {v: [] for v in incoming}
    for u, v in graph["free_arcs"]:
        incoming[v].append(u)
        outgoing[u].append(v)
    order = tuple(TopologicalSorter(incoming).static_order())
    costs = Counter(labels.values())
    truth = []
    for mask in range(1 << len(costs)):
        active = {"s"}
        for v in order:
            if (v == "t" or v in labels and mask >> labels[v] & 1) and any(u in active for u in incoming[v]):
                active.add(v)
        truth.append("t" in active)
    paths = []

    def walk(v, bits):
        if v == "t":
            paths.append(bits)
            return
        for dest in outgoing[v]:
            walk(dest, bits | (1 << labels[dest]) if dest in labels else bits)

    walk("s", 0)
    minima = [i for i in range(len(truth)) if truth[i] and not any(truth[i ^ (1 << b)]
              for b in range(len(costs)) if i >> b & 1)]
    assert all(truth[i] == any(x & i == x for x in paths) for i in range(len(truth)))
    return costs, truth, paths, minima


if __name__ == "__main__":
    obj = json.loads(Path(__file__).with_name("dag-witness.json").read_bytes())
    costs, truth, paths, minima = evaluate(obj)
    assert sorted(costs.values()) == [1, 2, 2, 2, 2]
    assert all(x == (i.bit_count() >= 3) for i, x in enumerate(truth))
    print(json.dumps(dict(occurrences=dict(sorted(costs.items())), subsets=len(truth),
                          accepting=sum(truth), distinct_paths=len(paths), minterm_masks=minima)))
