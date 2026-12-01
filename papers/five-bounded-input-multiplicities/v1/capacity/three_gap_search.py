"""Enumerate positive adjacent token schedules for 3-of-5 with no free moves.

One token starts at 0, traverses gaps 0, 1, 2 and accepts at 3. Gate (j,x)
advances one step exactly when the token is at j and input x is 1. Every
gap needs three different labels: the complement of two labels contains a
true input triple. Nine gates therefore give exactly three labels per gap.
Canonicalize only first appearance among equal-budget labels.
"""

from collections import Counter


INPUTS = range(32)
LABEL_MASKS = tuple(sum(1 << row for row in INPUTS if row & (1 << label))
                    for label in range(5))
ALL = (1 << 32) - 1
TARGET = sum(1 << row for row in INPUTS if row.bit_count() >= 3)


def evaluate(schedule, row):
    position = 0
    for gap, label in schedule:
        if position == gap and row & (1 << label):
            position += 1
    return position == 3


def search(caps):
    statistics = Counter()
    solution = None

    def visit(reached, used, gap_labels, schedule):
        nonlocal solution
        statistics['visited'] += 1
        if len(schedule) == 9:
            statistics['leaves'] += 1
            if reached[3] == TARGET:
                statistics['solutions'] += 1
                if solution is None:
                    solution = schedule
            return
        for label, cap in enumerate(caps):
            if used[label] == cap:
                continue
            if used[label] == 0 and any(caps[other] == cap and used[other] == 0
                                        for other in range(label)):
                continue
            for gap, labels in enumerate(gap_labels):
                if labels.bit_count() == 3 or labels & (1 << label):
                    continue
                updated = reached[gap+1] | (reached[gap] & LABEL_MASKS[label])
                if updated == reached[gap+1]:
                    # Removing this no-op leaves at most two effective tests
                    # in its gap, so some true input triple can never pass.
                    continue
                if gap == 2 and updated & ~TARGET:
                    continue  # acceptance is irreversible
                next_reached = list(reached)
                next_reached[gap+1] = updated
                next_used = list(used)
                next_used[label] += 1
                next_labels = list(gap_labels)
                next_labels[gap] |= 1 << label
                visit(next_reached, next_used, next_labels, schedule + ((gap, label),))

    visit([ALL, 0, 0, 0], [0] * 5, [0] * 3, ())
    print(f"caps {caps}: visited={statistics['visited']} leaves={statistics['leaves']} "
          f"canonical_solutions={statistics['solutions']}")
    if solution is not None:
        assert all(evaluate(solution, row) == (row.bit_count() >= 3) for row in INPUTS)
        print("  witness in (zero-based gap, variable) order:",
              ' '.join(f"({gap},{'abcde'[label]})" for gap, label in solution))
        print("  scalar replay: all 32 truth rows agree")
    return solution


if __name__ == '__main__':
    search((1, 2, 2, 2, 2))
    assert search((1, 2, 3, 2, 1)) is not None  # staircase control
