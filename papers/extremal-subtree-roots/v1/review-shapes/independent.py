"""Finite exact checker for the supplied trees, using integer arithmetic only."""

import json
import sys
from functools import reduce
from math import comb, gcd
from pathlib import Path


def subtree_coefficients(edges):
    nodes = {v for edge in edges for v in edge}
    adj = {v: set() for v in nodes}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    assert len(nodes) == len(edges) + 1 and all(a != b for a, b in edges)
    if len(nodes) == 2:
        return [0, 2, 1]
    core = sorted(v for v in nodes if len(adj[v]) > 1)
    leaves = nodes - set(core)
    coeff = [0] * (len(nodes) + 1)
    coeff[1] = len(leaves)
    for mask in range(1, 1 << len(core)):
        selected = {v for i, v in enumerate(core) if mask & (1 << i)}
        # An induced forest on k vertices is connected exactly at k-1 edges.
        if sum(len(adj[v] & selected) for v in selected) != 2 * (len(selected) - 1):
            continue
        optional = sum(len(adj[v] & leaves) for v in selected)
        for j in range(optional + 1):
            coeff[len(selected) + j] += comb(optional, j)
    assert coeff[-1] == 1 and coeff[1] == len(nodes)
    return coeff


def all_inside(coeff, top, bottom):
    """Strict disk Schur reduction for p((top/bottom) x)."""
    n = len(coeff) - 1
    a = [c * top**j * bottom**(n-j) for j, c in enumerate(coeff)]
    while len(a) > 1:
        tail, head = a[0], a[-1]
        if abs(tail) >= abs(head):
            return False
        a = [head * a[j] - tail * a[-1-j] for j in range(1, len(a))]
        common = reduce(gcd, a)
        a = [x // common for x in a]
    return True


def radius_bin(edges, scale=4096):
    coeff = subtree_coefficients(edges)[1:]
    low, high = 0, 4 * scale
    while not all_inside(coeff, high, scale):
        high *= 2
    while high - low > 1:
        mid = (low + high) // 2
        if all_inside(coeff, mid, scale):
            high = mid
        else:
            low = mid
    return low


def main():
    default = Path(__file__).resolve().parents[1] / 'blind' / 'shape-inputs.json'
    data = json.loads((Path(sys.argv[1]) if len(sys.argv) > 1 else default).read_bytes())
    results = {name: radius_bin(edges) for name, edges in data.items()}
    controls = []
    for name in ('tree-001', 'tree-008'):
        edges = list(data[name])
        edges[1] = [1, 2]
        observed = radius_bin(edges)
        assert observed != results[name]
        controls.append(dict(case=name, mutation='move edge 0-2 to 1-2',
                             outcome='rejected', observed=observed))
    print(json.dumps(dict(results=results, negative_controls=controls), indent=2))


if __name__ == '__main__':
    main()
