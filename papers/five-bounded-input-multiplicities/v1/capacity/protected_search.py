"""Enumerate two halves of every positive chain with the stated capacities."""

from functools import lru_cache


@lru_cache(None)
def unique_words(counts):
    """Enumerate each permutation of a multiset exactly once."""
    if not any(counts):
        return ((),)
    words = []
    for i, count in enumerate(counts):
        if count:
            rest = counts[:i] + (count - 1,) + counts[i + 1:]
            words.extend((i,) + tail for tail in unique_words(rest))
    return tuple(words)


class Search:
    def __init__(self, caps, threshold):
        self.caps = caps
        inputs = range(1 << len(caps))
        self.good = [s for s in inputs if s.bit_count() == threshold]
        self.bad = [s for s in inputs if s.bit_count() == threshold - 1]
        self.rows = self.good + self.bad
        self.full = (1 << len(self.rows)) - 1
        self.live = [sum(1 << i for i, row in enumerate(self.rows) if row & (1 << x))
                     for x in range(len(caps))]
        self.tested = 0
        self.largest_families = [0, 0]

    @lru_cache(None)
    def orders(self, word):
        if not word:
            return {(self.full,)}
        prior = self.orders(word[:-1])
        result = set(prior)  # no paid operation at this slot
        live = self.live[word[-1]]
        for blocks in prior:
            for i in range(len(blocks)):
                group = 0
                for j in range(i, len(blocks)):
                    group |= blocks[j]
                    zero, one = group & ~live, group & live
                    if zero and one:
                        result.add(blocks[:i] + (zero, one) + blocks[j + 1:])
        return result

    @lru_cache(None)
    def conflict(self, blocks):
        # Pair (a,b) is set iff the position of good a is at most that of bad b.
        ngood, nbad = len(self.good), len(self.bad)
        bad_above = 0
        pairs = 0
        for block in reversed(blocks):
            bad_above |= block >> ngood
            good_here = block & ((1 << ngood) - 1)
            while good_here:
                low = good_here & -good_here
                pairs |= bad_above << ((low.bit_length() - 1) * nbad)
                good_here ^= low
        return pairs

    @lru_cache(None)
    def necessary(self, available):
        # A suffix using only these labels preserves this dominance of bad b.
        return sum(1 << (i * len(self.bad) + j)
                   for i, a in enumerate(self.good) for j, b in enumerate(self.bad)
                   if not (a & ~b & available))

    @lru_cache(None)
    def options(self, word, opposite):
        forbidden = self.necessary(opposite)
        values = {self.conflict(s) for s in self.orders(word)}
        return tuple(v for v in values if not v & forbidden)

    def representatives(self):
        # Thresholds are symmetric, so relabel equal-budget symbols in first-use order.
        for w in unique_words(self.caps):
            if all(self.caps[i] != self.caps[j] or w.index(i) < w.index(j)
                   for i in range(len(self.caps)) for j in range(i + 1, len(self.caps))):
                yield w

    def run(self):
        compatible_words = 0
        word_count = 0
        first = None
        for w in self.representatives():
            word_count += 1
            cut = len(w) // 2
            left, right = w[:cut], w[cut:][::-1]
            L = self.options(left, sum(1 << i for i in set(right)))
            R = self.options(right, sum(1 << i for i in set(left)))
            self.largest_families[0] = max(self.largest_families[0], len(L))
            self.largest_families[1] = max(self.largest_families[1], len(R))
            self.tested += len(L) * len(R)
            if any(not (x & y) for x in L for y in R):
                compatible_words += 1
                if first is None:
                    first = w
        return dict(capacities=self.caps, word_count=word_count,
                    max_distinct_conflicts=self.largest_families,
                    candidate_pairs=self.tested, compatible_words=compatible_words, first=first)


def check(caps, k):
    search = Search(caps, k)
    result = search.run()
    print(result)
    for cache in (search.orders, search.options, search.conflict, search.necessary):
        cache.cache_clear()
    return result


def physical_control(gates, terminal):
    for row in range(32):
        p = 0
        for gap, x in gates:
            if p == gap and (x is None or row & (1 << x)):
                p += 1
        assert (p == terminal) == (row.bit_count() >= 3)
    print(f"All 32 assignments passed on {terminal} gaps with gates {gates}.")
    return tuple(x for gap, x in gates if x is not None)


if __name__ == "__main__":
    balanced = check((1, 2, 2, 2, 2), 3)
    block = check((1, 2, 3, 2, 1), 3)
    double = check((2, 2, 2, 2, 2), 3)
    assert balanced["word_count"] == 945 and balanced["compatible_words"] == 0
    staircase_gates = [(0, 0), (1, 1), (0, 1), (2, 2), (1, 2), (0, 2),
                       (2, 3), (1, 3), (2, 4)]
    double_gates = [(0, 0), (0, 1), (1, 2), (0, 2), (2, 3), (1, 3),
                    (2, 4), (1, 4), (3, None), (2, 0), (3, 1)]
    assert block["word_count"] == 3780 and block["first"] == physical_control(staircase_gates, 3)
    assert double["word_count"] == 945 and double["first"] == physical_control(double_gates, 4)
