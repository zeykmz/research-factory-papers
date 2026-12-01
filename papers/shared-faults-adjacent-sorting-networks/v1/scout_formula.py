"""Finite replay of the marked-comparator formula construction. Standard library only."""

from collections import Counter
from itertools import product, permutations


def shapes(leaves):
    if len(leaves) == 1:
        yield leaves[0]
        return
    for split in range(1, len(leaves)):
        for left in shapes(leaves[:split]):
            for right in shapes(leaves[split:]):
                for kind in ("and", "or"):
                    yield (kind, left, right)


def partitions(n, prefix=()):
    if len(prefix) == n:
        yield prefix
        return
    for label in range(max(prefix, default=-1) + 2):
        yield from partitions(n, prefix + (label,))


def evaluate(formula, live):
    if isinstance(formula, int):
        return live[formula]
    kind, left, right = formula
    a, b = evaluate(left, live), evaluate(right, live)
    return a and b if kind == "and" else a or b


def protected(start, stop):
    return [(gap, None) for gap in range(start, stop)]


def compile_core(formula, start):
    if isinstance(formula, int):
        return start + 1, [(start, formula)]
    kind, left, right = formula
    mid, gates_a = compile_core(left, start)
    right_start = mid if kind == "and" else mid - 1
    end, gates_b = compile_core(right, right_start)
    if kind == "or":
        return end, gates_a + gates_b
    return (end, protected(start + 1, end) + gates_a + gates_b
            + protected(start, end - 1))


def complete_sorter(end, core):
    # Zero-based core spans [0,end]. The sweep places the suffix maximum at end.
    suffix = []
    for right in range(end - 1, 0, -1):
        suffix.extend(protected(0, right))
    return protected(1, end) + core + suffix


def check():
    tree_count = assignments = inputs = 0
    for size in range(1, 5):
        for labels in partitions(size):
            for formula in shapes(labels):
                tree_count += 1
                end, core = compile_core(formula, 0)
                schedule = complete_sorter(end, core)
                assert Counter(label for _, label in schedule if label is not None) == Counter(labels)
                for live in product((False, True), repeat=max(labels) + 1):
                    assignments += 1
                    expected = evaluate(formula, live)
                    enabled = [gap for gap, label in schedule if label is None or live[label]]
                    good = True
                    ordered = tuple(range(end + 1))
                    for perm in permutations(ordered):
                        inputs += 1
                        values = list(perm)
                        for gap in enabled:
                            if values[gap] > values[gap + 1]:
                                values[gap], values[gap + 1] = values[gap + 1], values[gap]
                        if tuple(values) != ordered:
                            good = False
                    assert expected == good, (formula, live, expected, good)
    print(f"trees={tree_count} assignments={assignments} permutation executions={inputs}")


if __name__ == "__main__":
    check()
