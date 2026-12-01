"""Physical comparator checks for the finite Max Cut reduction and serial guards."""

import json
from collections import Counter
from functools import reduce
from itertools import combinations, product

from scout_formula import compile_core, complete_sorter, evaluate


def combine(kind, terms):
    return reduce(lambda left, right: (kind, left, right), terms)


def make_live_formula(order, edges):
    # The live formula is the dual of AND_v(OR_side(AND_incidence(label))).
    rows = [[] for _ in range(order)]
    for e, (u, v) in enumerate(edges):
        rows[u].append((2 * e, 2 * e + 1))
        rows[v].append((2 * e + 1, 2 * e))
    clauses = []
    for row in rows:
        if row:
            clauses.append(combine("and", [combine("or", terms) for terms in zip(*row)]))
    return combine("or", clauses)


def input_columns(n):
    # Pack one binary word per bit position. AND gives the lower output wire.
    return tuple(sum(((bits >> i) & 1) << bits for bits in range(1 << n)) for i in range(n))


def compare_all(columns, gates, disabled):
    state = list(columns)
    for i, label in gates:
        if label not in disabled:
            a, b = state[i], state[i + 1]
            state[i], state[i + 1] = a & b, a | b
    return all(a & ~b == 0 for a, b in zip(state, state[1:]))


def expend_guards(gates, q, copies):
    expanded, blocks = [], []
    fresh = q
    for gap, label in gates:
        if label is None:
            block = tuple(range(fresh, fresh + copies))
            fresh += copies
            blocks.append(block)
            expanded.extend((gap, aux) for aux in block)
        else:
            expanded.append((gap, label))
    return expanded, blocks


def cut_sizes(order, edges):
    for choice in product(range(2), repeat=order):
        yield sum(choice[u] != choice[v] for u, v in edges)


def run():
    counts = Counter()
    summaries = []
    for n in range(2, 5):
        potential = list(combinations(range(n), 2))
        for m in range(len(potential) + 1):
            for edges in combinations(potential, m):
                maximum = max(cut_sizes(n, edges))
                if not edges:
                    assert maximum == 0
                    counts["edgeless_graphs_handled_at_source"] += 1
                    continue
                counts["nonempty_graphs"] += 1
                q = 2 * m
                live = make_live_formula(n, edges)
                end, core = compile_core(live, 0)
                gates = complete_sorter(end, core)
                assert Counter(j for _, j in gates if j is not None) == {j: 2 for j in range(q)}
                expanded, blocks = expend_guards(gates, q, q + 1)
                assert all(len(block) == q + 1 for block in blocks)
                assert Counter(j for _, j in expanded if j >= q) == {
                    j: 1 for block in blocks for j in block}
                columns = input_columns(end + 1)
                best = q + 1
                for mask in range(1 << q):
                    counts["graph_label_masks"] += 1
                    failed = {j for j in range(q) if (mask >> j) & 1}
                    expected = evaluate(live, tuple(j not in failed for j in range(q)))
                    assert compare_all(columns, gates, failed) == expected
                    counts["protected_binary_words"] += 1 << (end + 1)
                    # Retain precisely one private comparison in each block and
                    # rotate its position. This tests actual serial gates.
                    partial = failed | {aux for h, block in enumerate(blocks)
                                        for t, aux in enumerate(block) if t != (h + mask) % len(block)}
                    assert compare_all(columns, expanded, partial) == expected
                    counts["partially_disabled_serial_binary_words"] += 1 << (end + 1)
                    if not expected:
                        best = min(best, len(failed))
                        # Decode a cut from this mask, including nonminimal masks.
                        choices = []
                        for vertex in range(n):
                            usable = []
                            for bit in range(2):
                                if all(2 * e + (bit ^ int(vertex == v)) in failed
                                       for e, (u, v) in enumerate(edges) if vertex in (u, v)):
                                    usable.append(bit)
                            assert usable
                            choices.append(usable[0])
                        cut = sum(choices[u] != choices[v] for u, v in edges)
                        assert 2 * m - cut <= len(failed)
                        counts["feasible_masks_decoded"] += 1
                assert best == 2 * m - maximum
                if n == 2:
                    # All actual private and original label subsets up to q.
                    labels = sorted({j for _, j in expanded})
                    physical_min = q + 1
                    for budget in range(q + 1):
                        for failed in combinations(labels, budget):
                            counts["single_edge_physical_masks_through_q"] += 1
                            if not compare_all(columns, expanded, set(failed)):
                                physical_min = min(physical_min, budget)
                    assert physical_min == best
                if n == 3 and m == 3:
                    # Enumerate every cheaper budget in ascending order until a
                    # breaking mask appears when each guard has a single copy.
                    weak, weak_blocks = expend_guards(gates, q, 1)
                    weak_labels = sorted({j for _, j in weak})
                    weak_mask = next(f for k in range(best) for f in combinations(weak_labels, k)
                                     if not compare_all(columns, weak, set(f)))
                    assert best == 4 and compare_all(columns, weak, set())
                    strong_mask = {j for j in weak_mask if j < q}
                    for j in weak_mask:
                        if j >= q:
                            strong_mask.update(blocks[weak_blocks.index((j,))])
                    assert not compare_all(columns, expanded, strong_mask)
                    summaries.append({"graph":"triangle","protected_margin":best,
                                      "one_copy_margin":len(weak_mask),"one_copy_witness":weak_mask,
                                      "serial_complete_block_witness_cost":len(strong_mask)})
                if n == 4 and m == 6:
                    summaries.append({"graph":"K4","max_cut":maximum,"protected_margin":best})
    return {"domain":"all simple graphs on each fixed vertex set [n], n=2,3,4",
            "counts":dict(sorted(counts.items())), "controls":summaries}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
