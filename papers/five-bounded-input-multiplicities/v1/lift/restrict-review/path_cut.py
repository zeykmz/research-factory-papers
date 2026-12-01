"""Independent path/cut encoding. Requires python-sat with CaDiCaL 1.9.5."""
from itertools import combinations, permutations, product
import json
from pathlib import Path

from pysat.solvers import Cadical195


def subsets(items):
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def order_orbits():
    words = {"".join(p) for p in permutations("001122334")}
    maps = [str.maketrans("0123", "".join(p)) for p in permutations("0123")]
    reps = []
    for word in sorted(words):
        if word in words:
            orbit = {w.translate(m) for w in (word, word[::-1]) for m in maps}
            words.difference_update(orbit)
            reps.append(word)
    return reps


def path_cut(word, k):
    """Forbid every bad path, cross all cuts on every minimal accepting input."""
    sink = len(word) + 1
    edges = list(combinations(range(sink + 1), 2))
    index = {e: i for i, e in enumerate(edges, 1)}
    positions = tuple(range(1, sink))
    clauses = []
    for path in subsets(positions):
        if len({word[i - 1] for i in path}) < k:
            chain = (0, *path, sink)
            clauses.append([-index[e] for e in zip(chain, chain[1:])])
    for mask in combinations(sorted(set(word)), k):
        live = [p for p in positions if word[p - 1] in mask]
        for source_interior in subsets(live):
            left = set(source_interior) | {0}
            right = (set(live) | {sink}) - left
            clauses.append([index[i, j] for i in sorted(left) for j in sorted(right) if i < j])
    return edges, clauses


def valid_on_cube(word, k, wires):
    labels = sorted(set(word))
    sink = len(word) + 1
    for assignment in subsets(labels):
        reached = {0}
        for i, j in sorted(wires):
            if i in reached and (j == sink or word[j - 1] in assignment):
                reached.add(j)
        if (sink in reached) != (len(assignment) >= k):
            return False
    return True


def small_controls():
    cases = 0
    for word in ("001", "012"):
        for k in range(len(set(word)) + 2):
            edges, clauses = path_cut(word, k)
            for bits in product((False, True), repeat=len(edges)):
                feasible = all(any(bits[abs(l) - 1] == (l > 0) for l in c) for c in clauses)
                wires = [e for e, b in zip(edges, bits) if b]
                if feasible != valid_on_cube(word, k, wires):
                    raise ValueError((word, k, wires))
                cases += 1
    return cases


def main():
    controls = small_controls()
    reps = order_orbits()
    feasible = {}
    for k in (3, 4):
        selected = []
        for word in reps:
            edges, clauses = path_cut(word, k)
            with Cadical195(bootstrap_with=clauses) as solver:
                if solver.solve():
                    enabled = {v for v in solver.get_model() if v > 0}
                    wires = [e for i, e in enumerate(edges, 1) if i in enabled]
                    if not valid_on_cube(word, k, wires):
                        raise ValueError(("invalid model", word, k))
                    selected.append(word)
        feasible[str(k)] = selected
    both = sorted(set(feasible["3"]) & set(feasible["4"]))
    recorded = Path(__file__).resolve().parents[2] / "lift-upper/feasible-orders.json"
    if json.loads(recorded.read_text(encoding="utf-8")) != feasible:
        raise ValueError("Disagreement with recorded feasible-order sets")
    print(json.dumps(dict(controls=controls, order_orbits=len(reps),
                          feasible={k: len(v) for k, v in feasible.items()},
                          common=both, recorded_sets_match=True)))


if __name__ == "__main__":
    main()
