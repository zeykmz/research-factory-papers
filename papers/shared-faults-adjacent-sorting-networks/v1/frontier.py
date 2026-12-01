"""Minimum shared passive-fault cost in a word of adjacent comparators.

Wire gaps start at 1. None denotes a protected gate. Run directly for the census.
The self-test uses a separate forward-permutation oracle for positional costs.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import inf
from positional_oracle import margin as positional_margin


def _validate(n, gates, prices):
    if type(n) is not int or n < 2:
        raise ValueError("at least two wires are required")
    for gap, label in gates:
        if type(gap) is not int or not 1 <= gap < n:
            raise ValueError("gap must identify two adjacent wires")
        if label is not None:
            price = prices[label]
            if not isinstance(price, (int, Fraction)) or price < 0:
                raise ValueError("prices must be nonnegative integers or fractions")


def _scan(n, gates, prices, first, zeros, trace=False):
    # State before processing gate i represents the suffix strictly after i.
    initial = (0, 0, frozenset())
    current = {initial: 0}
    parents = []
    for i in range(len(gates) - 1, -1, -1):
        gap, label = gates[i]
        token = frozenset([label]) if label is not None else frozenset()
        forget = label is not None and first[label] == i
        next_cost = {}
        links = {}
        for previous, cost in current.items():
            left, right, paid = previous
            keep = paid - token if forget else paid
            steps = []
            if gap != zeros - left + right:
                steps.append(((left, right, keep), cost, False))
            else:
                if left < zeros - 1:
                    steps.append(((left + 1, right, keep), cost, False))
                if right < n - zeros - 1:
                    steps.append(((left, right + 1, keep), cost, False))
                if label is not None:
                    charge = 0 if label in paid else prices[label]
                    new_paid = keep if forget else paid | token
                    steps.append(((left, right, new_paid), cost + charge, True))
            for state, value, stayed in steps:
                if value < next_cost.get(state, inf):
                    next_cost[state] = value
                    if trace:
                        links[state] = (previous, stayed)
        if trace:
            parents.append(links)
        current = next_cost
        if not current:
            return inf, ()
    state = min(current, key=current.get)
    minimum = current[state]
    positions = []
    if trace:
        for i, links in enumerate(reversed(parents)):
            state, stayed = links[state]
            if stayed:
                positions.append(i)
    return minimum, tuple(positions)


def frontier_margin(n, gates, prices, witness=False):
    """Return the exact margin, or (margin, zero count, paid zero-based positions).

    Infinity has no witness and is returned with None and (). For a finite
    witness, fail the union of the labels of the returned positions.
    """
    gates = tuple(gates)
    _validate(n, gates, prices)
    first = {}
    for i, (_, label) in enumerate(gates):
        if label is not None:
            first.setdefault(label, i)
    minimum, zeros = min((_scan(n, gates, prices, first, k)[0], k)
                         for k in range(1, n))
    if not witness:
        return minimum
    if minimum == inf:
        return inf, None, ()
    _, positions = _scan(n, gates, prices, first, zeros, trace=True)
    return minimum, zeros, positions


def _wire_truth_tables(n, gaps):
    """For every positional bypass mask, compare-exchange all 2**n binary rows."""
    wires = [sum(((row >> wire) & 1) << row for row in range(1 << n))
             for wire in range(n)]
    failures = []
    for bypass in range(1 << len(gaps)):
        output = wires.copy()
        for t, gap in enumerate(gaps):
            if not bypass & (1 << t):
                a, b = output[gap - 1:gap + 1]
                output[gap - 1:gap + 1] = a & b, a | b
        failures.append(any(a & ~b for a, b in zip(output, output[1:])))
    return failures


def _label_patterns(length, prefix=(), next_label=0):
    """All protected-position choices and canonical set partitions of the rest."""
    if len(prefix) == length:
        yield prefix
        return
    yield from _label_patterns(length, prefix + (None,), next_label)
    for label in range(next_label + 1):
        yield from _label_patterns(length, prefix + (label,), max(next_label, label + 1))


def _failing_label_masks(labels, count, failure_by_position):
    supports = [sum(1 << i for i, gate_label in enumerate(labels) if label == gate_label)
                for label in range(count)]
    unions = [0]
    for support in supports:
        unions += [mask | support for mask in unions]
    return [mask for mask, positions in enumerate(unions) if failure_by_position[positions]]


def _replay(n, gates, prices, result):
    cost, zeros, positions = result
    if zeros is None:
        assert cost == inf and positions == ()
        return
    failed = {gates[i][1] for i in positions}
    assert None not in failed and sum(prices[label] for label in failed) == cost
    output = [1] * (n - zeros) + [0] * zeros
    for gap, label in gates:
        if label not in failed:
            output[gap - 1:gap + 1] = sorted(output[gap - 1:gap + 1])
    assert output != sorted(output)


def _census():
    stats = Counter()
    for n, maximum in ((2, 5), (3, 5), (4, 4), (4, 6)):
        lengths = [6] if maximum == 6 else range(maximum + 1)
        for size in lengths:
            for gaps in product(range(1, n), repeat=size):
                failures = _wire_truth_tables(n, gaps)
                if size == 6 and failures[0]:
                    continue
                stats["physical words"] += 1
                prices = [(i % 3) + 1 for i in range(size)]
                result = frontier_margin(n, zip(gaps, range(size)), prices)
                assert result == positional_margin(n, list(zip(gaps, prices)))["cost"]
                stats["public positional comparisons"] += 1
                for labels in _label_patterns(size):
                    gates = list(zip(gaps, labels))
                    count = len(set(labels) - {None})
                    destructive = _failing_label_masks(labels, count, failures)
                    stats["words with label patterns"] += 1
                    stats["label subsets enumerated"] += 1 << count
                    if size == 6:
                        stats["four-wire six-gate labelled sorters"] += 1
                    # The two scheduled profiles coincide on some instances.
                    for weights in ((1,) * count, tuple(i % 3 for i in range(count))):
                        expected = min((sum(weights[i] for i in range(count)
                                            if mask & (1 << i)) for mask in destructive),
                                       default=inf)
                        result = frontier_margin(n, gates, weights, witness=True)
                        assert result[0] == expected, (n, gates, weights, expected, result)
                        _replay(n, gates, weights, result)
                        stats["weighted comparisons"] += 1
                        if expected == inf:
                            stats["infinite optimum"] += 1
                        elif expected == 0:
                            stats["zero optimum"] += 1
                        else:
                            stats["positive optimum"] += 1
    return stats


def _special_cases():
    # Exact fractions, mixed protected gates and an interleaved pair of labels.
    gates = [(1, "a"), (1, "b"), (2, "a"), (2, "b"), (1, None)]
    prices = {"a": Fraction(1, 3), "b": Fraction(2, 7)}
    answer = frontier_margin(3, gates, prices, witness=True)
    assert answer[0] == Fraction(13, 21)
    _replay(3, gates, prices, answer)
    # Many distinct labels with no simultaneous span, including rational prices.
    prices = {i: Fraction(1, i + 1) for i in range(96)}
    assert frontier_margin(2, [(1, i) for i in prices], prices) == sum(prices.values())
    # Three-run family stressing the approximation, with f occurrences per label.
    for frequency, groups in product((2, 3, 5), (2, 4, 7)):
        size = frequency * groups
        first = [(1, ("a", j)) for j in range(groups) for _ in range(frequency)]
        middle = [(2, ("b", j)) for j in range(size - 1)]
        last = [(1, ("c", j)) for j in range(size + 1)]
        gates = first + middle + last
        prices = {label: 1 for _, label in gates}
        answer = frontier_margin(3, gates, prices, witness=True)
        assert answer[0] == groups
        _replay(3, gates, prices, answer)
        base = positional_margin(3, [(gap, 1) for gap, _ in gates])
        assert base["omit"] == list(range(size + 1, 2 * size))
        projected = {gates[i - 1][1] for i in base["omit"]}
        assert sum(prices[label] for label in projected) == size - 1
    return 11


if __name__ == "__main__":
    for key, value in sorted(_census().items()):
        print(f"{key}: {value}")
    print(f"extra boundary and tightness instances: {_special_cases()}")
