"""Exhaustive check of independent finite identities; no project imports."""
import itertools
import json
from collections import Counter
from check import minimum


def signed_rows(orders):
    out = []
    for ballot in orders:
        a, b = ballot.index("A"), ballot.index("B")
        lo, hi = sorted((a, b))
        out.append((1 if a < b else -1, set(ballot[lo + 1:hi])))
    return out


def by_fixed_rows(rows, r, c):
    margins = []
    for size in range(1 + min(r, len(rows) - 1)):
        for dropped in itertools.combinations(range(len(rows)), size):
            signed = Counter()
            base = 0
            for i, (sign, names) in enumerate(rows):
                if i in dropped:
                    continue
                base += sign * (1 + len(names))
                for name in names:
                    signed[name] += sign
            gain = sorted((weight for weight in signed.values() if weight > 0), reverse=True)
            margins.append(base - sum(gain[:c]))
    return min(margins)


def by_frequency_one(rows, r, c):
    positives = sorted([len(group) for sign, group in rows if sign == 1], reverse=True)
    kept = positives[min(r, len(rows) - 1):]
    negative_magnitude = sum(1 + len(group) for sign, group in rows if sign == -1)
    return len(kept) + max(0, sum(kept) - c) - negative_magnitude


def main():
    counts = Counter()
    ballots = ["".join(o) for o in itertools.permutations("ABXY")]
    for n in (1, 2, 3):
        for orders in itertools.combinations_with_replacement(ballots, n):
            rows = signed_rows(orders)
            counts["profiles"] += 1
            sparse = all(sum(x in group for _, group in rows) <= 1 for x in "XY")
            for r in range(n + 1):
                for c in range(3):
                    raw = minimum(orders, r, c)
                    assert raw == by_fixed_rows(rows, r, c), (orders, r, c, raw)
                    counts["signed_budget_instances"] += 1
                    if sparse:
                        assert raw == by_frequency_one(rows, r, c), (orders, r, c, raw)
                        counts["sparse_budget_instances"] += 1
    print(json.dumps(counts, sort_keys=True))


if __name__ == "__main__":
    main()
