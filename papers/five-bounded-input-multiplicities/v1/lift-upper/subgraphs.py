"""Check every free-arc subset of the specified nine-contact core."""
import json
from collections import Counter, defaultdict
from pathlib import Path


def main():
    graph = json.loads((Path(__file__).resolve().parents[1] /
                        "capacity/dag-witness.json").read_bytes())
    edges = graph["free_arcs"]
    labels = graph["labels"]
    adjacent = defaultdict(list)
    for i, (u, v) in enumerate(edges):
        adjacent[u].append((i, v))
    paths = []

    def walk(u, vertices, edge_mask, label_mask):
        if u == "t":
            paths.append((vertices, edge_mask, label_mask))
            return
        for i, v in adjacent[u]:
            assert v not in vertices
            bits = label_mask | (1 << labels[v]) if v in labels else label_mask
            walk(v, vertices + [v], edge_mask | (1 << i), bits)

    walk("s", ["s"], 0, 0)
    # Each bit represents one of the 32 input assignments.
    profiles = [sum(1 << input_mask for input_mask in range(32)
                    if input_mask & support == support) for support in range(32)]
    # Subset zeta transform (OR): union the profiles of all contained paths.
    subsets = [0] * (1 << len(edges))
    for _, wires, support in paths:
        subsets[wires] |= profiles[support]
    for i in range(len(edges)):
        step = 1 << i
        for start in range(step, len(subsets), 2 * step):
            for j in range(start, start + step):
                subsets[j] |= subsets[j - step]
    counts = {}
    examples = {}
    for threshold in (3, 4, 5):
        goal = sum(1 << m for m in range(32) if m.bit_count() >= threshold)
        reps = [i for i, value in enumerate(subsets) if value == goal]
        counts[threshold] = len(reps)
        if reps:
            best = min(reps, key=lambda m: (m.bit_count(), m))
            examples[threshold] = [edge for i, edge in enumerate(edges) if best >> i & 1]
    print(json.dumps(dict(subsets=len(subsets), path_supports=dict(sorted(
        Counter(m for _, _, m in paths).items())), exact_subgraph_counts=counts,
        examples=examples), indent=2))


if __name__ == "__main__":
    main()
