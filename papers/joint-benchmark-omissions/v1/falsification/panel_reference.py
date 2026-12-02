"""Recompute exact disjoint outcome counts on the local ordinal input."""

import json
import math
from collections import Counter
from pathlib import Path


def classify(rows, names, incumbent, limit):
    # Per-row doubled ranks and challenger improvements from omitted rows.
    differences = {m: [] for m in names if m != incumbent}
    for row in rows:
        def rank(m):
            return sum(2 * (row[j] < row[m]) + (row[j] == row[m]) for j in names if j != m)
        for m, gaps in differences.items():
            gaps.append(rank(m) - rank(incumbent))
    possible = [m for m, gaps in differences.items()
                if sum(gaps) <= sum(sorted((g for g in gaps if g > 0), reverse=True)[:limit])]
    totals = tuple(sum(differences[m]) for m in possible)
    table = [Counter({(0,) * len(possible): 1})] + [Counter() for _ in range(limit)]
    for i in range(len(rows)):
        vector = tuple(differences[m][i] for m in possible)
        for size in range(limit, 0, -1):
            for prev, count in table[size - 1].items():
                table[size][tuple(a + b for a, b in zip(prev, vector))] += count
    outcomes = []
    for size, counted in enumerate(table):
        assert sum(counted.values()) == math.comb(len(rows), size)
        tally = [0, 0, 0]  # incumbent alone, strict defeat, incumbent tied at top
        for lost, count in counted.items():
            gap = min((total - removed for total, removed in zip(totals, lost)), default=1)
            tally[0 if gap > 0 else 1 if gap < 0 else 2] += count
        outcomes.append(tally)
    return outcomes


def main():
    here = Path(__file__).resolve().parent
    inputs = json.loads((here / 'interval-orders.json').read_text('utf-8'))
    spec = json.loads((here / 'interval-domain.json').read_text('utf-8'))
    models = inputs['methods']
    inc = inputs['incumbent']
    assert spec['methods'] == models and spec['incumbent'] == inc
    rows = [dict(zip(models, order, strict=True)) for order in inputs['orders'].values()]
    results = {}
    for drop in ['ALL', *(m for m in models if m != inc)]:
        counts = classify(rows, [m for m in models if m != drop], inc, spec['maximum_omitted_tasks'])
        for size, tally in enumerate(counts):
            results[f'{drop}_{size}'] = tally
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
