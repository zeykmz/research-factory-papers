"""Check the proposed price formula against threshold restrictions and physical executions.

Run: python -B uniform_prices.py price-input.json. Uses only the standard library.
The checked programs are upper-bound witnesses, not an enumeration of all programs.
"""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys


def build(n, k, costs):
    # Each block handles one coordinate. Larger labels are assigned to the blocks
    # having the fewest live count levels, breaking ties by their physical index.
    blocks = [list(range(min(i, k - 1), max(0, k - (n - i)) - 1, -1))
              for i in range(n)]
    slots = sorted(range(n), key=lambda i: len(blocks[i]))
    labels = sorted(range(n), key=lambda x: -costs[x])
    at = dict(zip(slots, labels))
    return [(at[i], level) for i, levels in enumerate(blocks) for level in levels]


def run(word, mask):
    position = 0
    for label, level in word:
        if position == level and mask & (1 << label):
            position += 1
    return position


def main(config):
    bounds = witnesses = masks = prices = subsets = 0
    for n in range(1, config["max_n"] + 1):
        for k in range(1, n + 1):
            # Compute every feasible threshold on m remaining labels directly.
            envelope = [0]
            for m in range(1, n + 1):
                values = [t * (m - t + 1) for fixed in range(n - m + 1)
                          if 1 <= (t := k - fixed) <= m]
                envelope.append(max(values))
                expected_jump = min((m + 1) // 2, k, n - k + 1)
                assert envelope[m] - envelope[m - 1] == expected_jump
                bounds += 1
            for index in range(len(config["price_profiles"])):
                profile = config["price_profiles"][index]
                costs = [profile[i % len(profile)] for i in range(n)]
                word = build(n, k, costs)
                counts = Counter(i for i, _ in word)
                sorted_labels = sorted(range(n),key=lambda i: -costs[i])
                actual_cost = sum(costs[i] * counts[i] for i in range(n))
                # A second evaluation uses layer-cake prices and restriction sizes.
                lower = sum((costs[i] - (costs[sorted_labels[m]] if m < n else 0))
                            * envelope[m] for m, i in enumerate(sorted_labels, 1))
                assert lower == actual_cost
                prices += 1
                for m in range(1, n + 1):
                    for group in combinations(range(n), m):
                        assert sum(counts[i] for i in group) >= envelope[m]
                        subsets += 1
                for mask in range(1 << n):
                    assert (run(word, mask) == k) == (mask.bit_count() >= k)
                    masks += 1
                witnesses += 1
    print(json.dumps(dict(restriction_marginals=bounds, price_comparisons=prices,
                          schedules=witnesses, subset_checks=subsets, physical_runs=masks), sort_keys=True))


if __name__ == "__main__":
    main(json.loads(Path(sys.argv[1]).read_bytes()))
