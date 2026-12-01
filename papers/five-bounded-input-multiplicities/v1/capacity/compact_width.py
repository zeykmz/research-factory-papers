"""Compile physical threshold witnesses into chains no wider than their paid word."""
import json
from pathlib import Path


def act(positions, gap, label):
    for mask, pos in enumerate(positions):
        if pos == gap and (label is None or mask & (1 << label)):
            positions[mask] += 1


def compact(n, width, instructions):
    masks = range(1 << n)
    original = [0] * len(masks)
    short = [0] * len(masks)
    gates = []
    budget = sum(label is not None for _, label in instructions)

    def emit(gap, label=None):
        assert 0 <= gap < budget
        gates.append((gap, label))
        act(short, gap, label)

    for j, label in instructions:
        assert 0 <= j < width
        if label is not None:
            group = [s for s in masks if original[s] == j]
            if {bool(s & (1 << label)) for s in group} == {False, True}:
                left = min(short[s] for s in group)
                right = max(short[s] for s in group)
                assert group == [s for s in masks if left <= short[s] <= right]
                for gap in sorted({p for p in short if p > right}, reverse=True):
                    emit(gap)
                for gap in range(left, right):
                    emit(gap)
                emit(right, label)
        act(original, j, label)
        # Each occupied short level refines an original level, in order.
        sequence = sorted(set(zip(short, original)))
        assert len(sequence) == len({p for p, _ in sequence})
        assert [q for _, q in sequence] == sorted(q for _, q in sequence)
    accepted = [s for s in masks if original[s] == width]
    if len(accepted) in (0, len(masks)):
        raise ValueError("this width statement uses nonconstant terminal predicates")
    for gap in range(min(short[s] for s in accepted), budget):
        emit(gap)
    assert accepted == [s for s in masks if short[s] == budget]
    return budget, gates


def main():
    path = Path(__file__).resolve().parents[1] / "review-caps" / "physical.json"
    cases = json.loads(path.read_bytes())
    widths = []
    for case, data in sorted(cases.items()):
        width, gates = compact(5, data["terminal"], data["gates"])
        replay = [0] * 32
        for gap, label in gates:
            act(replay, gap, label)
        assert all((pos == width) == (mask.bit_count() >= 3) for mask, pos in enumerate(replay))
        widths.append((data["terminal"], width))
    for n in range(1, 9):
        width, gates = compact(n, n, [(i, i) for i in range(n)])
        assert width == n and sum(label is not None for _, label in gates) == n
    print(json.dumps(dict(cases=len(cases), mask_checks=len(cases)*32,
                          initial_widths=sorted({a for a, _ in widths}),
                          final_widths=sorted({b for _, b in widths}), conjunction_sizes=list(range(1,9)))))


if __name__ == "__main__":
    main()
