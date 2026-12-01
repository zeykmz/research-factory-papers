"""Exhaust the protected-sweep closure for small single-token programs."""

from itertools import permutations


def step(state, gap):
    return tuple(pos + (pos == gap) for pos in state)


def guard_closure(states, wires):
    pending = list(states)
    seen = set(pending)
    while pending:
        state = pending.pop()
        for gap in range(1, wires):
            updated = step(state, gap)
            if updated not in seen:
                seen.add(updated)
                pending.append(updated)
    return seen


def truth_tables(wires, leaf_count):
    # Entries index live bits in time order. A new bit creates two branches.
    pool = guard_closure({(1,)}, wires)
    for _ in range(leaf_count):
        successors = set()
        for state in pool:
            for gap in range(1, wires):
                successors.add(state + step(state, gap))
        pool = guard_closure(successors, wires)
    return {tuple(pos == wires for pos in state) for state in pool}


def formulas(labels):
    if len(labels) == 1:
        yield labels[0]
        return
    for split in range(1, len(labels)):
        for a in formulas(labels[:split]):
            for b in formulas(labels[split:]):
                for kind in ("and", "or"):
                    yield kind, a, b


def boolean_value(f, mask):
    if isinstance(f, int):
        return bool(mask & (1 << f))
    op, a, b = f
    av, bv = boolean_value(a, mask), boolean_value(b, mask)
    return av and bv if op == "and" else av or bv


def and_count(f):
    if isinstance(f, int):
        return 0
    op, a, b = f
    return int(op == "and") + and_count(a) + and_count(b)


def main():
    checked = 0
    for size in (1, 2, 3):
        tables = {n: truth_tables(n, size) for n in range(2, size + 2)}
        print(f"leaves={size} reachable function counts by wire number", {n: len(v) for n, v in tables.items()})
        for order in permutations(range(size)):
            for f in formulas(order):
                checked += 1
                table = tuple(boolean_value(f, mask) for mask in range(1 << size))
                # Physical time order is fixed when creating each table, while
                # any tested leaf assignment order can be used in an implementation.
                variants = set()
                for reading_order in permutations(range(size)):
                    outputs = []
                    for mask in range(1 << size):
                        original = sum(((mask >> i) & 1) << v for i, v in enumerate(reading_order))
                        outputs.append(table[original])
                    variants.add(tuple(outputs))
                minimum = min(n for n, candidates in tables.items() if variants & candidates)
                assert minimum == 2 + and_count(f), (f, minimum)
    print(f"minimum-width checks={checked}")
    # Every gate of the reduced reversal word 121 is essential on full sorting.
    word = (0, 1, 0)
    fails = []
    for mask in range(8):
        bad = 0
        for perm in permutations(range(3)):
            values = list(perm)
            for i, gap in enumerate(word):
                if mask & (1 << i) and values[gap] > values[gap + 1]:
                    values[gap], values[gap + 1] = values[gap + 1], values[gap]
            bad += values != sorted(values)
        fails.append(bad)
    assert all(fails[:7]) and fails[7] == 0
    print("three-wire 121 unsorted permutation counts by live mask 0..7", fails)


if __name__ == "__main__":
    main()
