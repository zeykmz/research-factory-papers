"""Counterexample checks on the proposed hand proofs, using only the standard library."""
from collections import defaultdict
from itertools import combinations, permutations
import json


def audit_four():
    full = (1 << 16) - 1
    bits = [sum(1 << m for m in range(16) if m & (1 << i)) for i in range(4)]
    target3 = sum(1 << m for m in range(16) if m.bit_count() >= 3)
    target4 = 1 << 15
    wires = list(combinations(range(6), 2))
    families = defaultdict(set)
    for selector in range(1 << len(wires)):
        profiles = [full, 0, 0, 0, 0, 0]
        # Endpoints 0 and 5 are the source and the entry to the singleton.
        for w, (i, j) in enumerate(wires):
            if selector & (1 << w):
                profiles[j] |= profiles[i] if j == 5 else profiles[i] & bits[j - 1]
        p = profiles[5]
        if p & target3 == target3:
            families[p].update(profiles[:5])
    # The reversed right half is another such half in any of the 24 orders.
    right = defaultdict(set)
    for order in permutations(range(4)):
        masks = [sum(((m >> j) & 1) << x for j, x in enumerate(order)) for m in range(16)]

        def rename(v):
            return sum(1 << masks[m] for m in range(16) if (v >> m) & 1)

        for q, endpoints in families.items():
            right[rename(q)].update(rename(b) for b in endpoints)
    legal_halves = legal_endpoints = matches = 0
    for p, left_ends in families.items():
        for q, right_ends in right.items():
            if p & q != target3:
                continue
            legal_halves += 1
            for a in left_ends:
                for b in right_ends:
                    legal_endpoints += 1
                    matches += (a & b == target4)
    if matches:
        raise ValueError("Found compatible halves and a bypass implementing 4-of-4")
    return dict(graphs_per_order=2 ** len(wires), left_functions=len(families),
                right_functions=len(right), compatible_function_pairs=legal_halves,
                endpoint_pairs=legal_endpoints, valid_bypasses=matches)


def audit_three():
    shapes = masks = 0
    for left in permutations(range(4)):
        for right in permutations(range(4)):
            d, a = left[-1], right[0]
            if d == a:
                continue
            for p, q in permutations(sorted({0, 1, 2, 3} - {a, d})):
                nodes = [("L", x) if x != d else ("M", d) for x in left]
                nodes += [("M", 4)]
                nodes += [("R", x) if x != a else ("M", a) for x in right]
                incoming = {v: [] for v in nodes}
                for mid, starts, ends in [(d, (a, q), (p,)), (4, (a, p), (q, d)),
                                           (a, (q,), (d, p))]:
                    incoming["M", mid].extend(("L", x) for x in starts)
                    for x in ends:
                        incoming["R", x].append(("M", mid))
                incoming["M", 4].append(("M", d))
                incoming["M", a].append(("M", 4))
                for v, prev in incoming.items():
                    if any(nodes.index(w) >= nodes.index(v) for w in prev):
                        raise ValueError("Backward edge")
                for m in range(32):
                    reached = set()
                    for v in nodes:
                        if (m >> v[1]) & 1 and (v[0] == "L" or
                                                  any(w in reached for w in incoming[v])):
                            reached.add(v)
                    if any(v[0] == "R" for v in reached) != (m.bit_count() >= 3):
                        raise ValueError((left, right, p, q, m))
                    masks += 1
                shapes += 1
    return dict(labeled_orders=shapes // 2, assignments_of_free_names=shapes, masks=masks)


if __name__ == "__main__":
    print(json.dumps(dict(four=audit_four(), three=audit_three()), indent=2))
