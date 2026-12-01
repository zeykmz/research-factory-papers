"""Compile the threshold modules to flat contact DAGs and evaluate all input masks."""
import json
from collections import Counter, defaultdict
from graphlib import TopologicalSorter
from pathlib import Path


def compile_edges(base, modules, m):
    # The base charges each labelled vertex once irrespective of its fanout.
    left = lambda v: (v, "in") if v in base["labels"] else v
    right = lambda v: (v, "out") if v in base["labels"] else v
    edges = [(left(v), right(v), x) for v, x in base["labels"].items()]
    edges.extend((right(a), left(b), None) for a, b in base["free_arcs"])
    for i, module in enumerate(modules):
        d = module["threshold"]
        if d > m:
            continue
        node = lambda step, count: (i, step, count)
        edges.extend((right(v), node(0, 0), None) for v in module["tails"])
        for j in range(m):
            for c in range(min(d, j) + 1):
                if c + m - j - 1 >= d:
                    edges.append((node(j, c), node(j+1, c), None))
                if c < d and c + m - j >= d:
                    edges.append((node(j, c), node(j+1, c+1), j+5))
        edges.extend((node(m, d), left(v), None) for v in module["heads"])
    return edges


def masks_on_dag(edges, n):
    predecessors = defaultdict(list)
    topo = TopologicalSorter()
    for tail, head, bit in edges:
        predecessors[head].append((tail, bit))
        topo.add(head, tail)
    order = tuple(topo.static_order())
    enabled = [sum(1 << mask for mask in range(1 << n) if mask >> bit & 1)
               for bit in range(n)]
    all_masks = (1 << (1 << n)) - 1
    reached = {"s": all_masks}
    for vertex in order:
        value = reached.get(vertex, 0)
        for tail, bit in predecessors[vertex]:
            value |= reached[tail] & (all_masks if bit is None else enabled[bit])
        reached[vertex] = value
    return reached["t"]


def main():
    here = Path(__file__).parent
    spec = json.loads((here / "lower-gates.json").read_bytes())
    base = json.loads((here / spec["base"]).read_bytes())
    for n in range(5, 13):
        edges = compile_edges(base, spec["modules"], n-5)
        used = Counter(x for _, _, x in edges if x is not None)
        expected = sum(1 << x for x in range(1 << n) if x.bit_count() >= 3)
        assert masks_on_dag(edges, n) == expected
        assert [used[i] for i in range(5)] == [2, 2, 2, 2, 1]
        assert all(used[i] <= 8 for i in range(5, n))
        if n == 6:
            assert used[5] == 3 and sum(used.values()) == 12
        print(n, 1 << n, sum(used.values()), [used[i] for i in range(5, n)])


if __name__ == "__main__":
    main()
