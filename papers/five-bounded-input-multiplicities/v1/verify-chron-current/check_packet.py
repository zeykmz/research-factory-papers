"""Exact split search. State indices in each half are weak orders on boundary assignments."""
import itertools
import json
import sys
from functools import lru_cache
from pathlib import Path


class SplitSearch:
    def __init__(self, n, k):
        self.x = [sum(1 << i for i in group) for size in (k-1, k)
                  for group in itertools.combinations(range(n), size)]
        self.neg = sum(x.bit_count() == k-1 for x in self.x)
        self.negative_bits = (1 << self.neg)-1
        self.pairs = self.neg * (len(self.x)-self.neg)
        self.full = (1 << self.pairs)-1
        self.assignments = (1 << len(self.x))-1
        self.live = [sum(1 << j for j,x in enumerate(self.x) if x & (1 << i))
                     for i in range(n)]
        self.n = n

    @lru_cache(maxsize=1024)
    def states(self, word):
        if not word:
            return {(self.assignments,)}
        earlier = self.states(word[:-1])
        states = set(earlier)
        live = self.live[int(word[-1])]
        for parts in earlier:
            for left in range(len(parts)):
                block = 0
                for right in range(left, len(parts)):
                    block |= parts[right]
                    yes = block & live
                    no = block ^ yes
                    if yes and no:
                        states.add(parts[:left] + (no, yes) + parts[right+1:])
        return states

    @lru_cache(maxsize=3000)
    def coverage(self, word):
        values = set()
        for parts in self.states(word):
            lower = mask = 0
            for block in parts:
                positives = block >> self.neg
                while positives:
                    first = positives & -positives
                    mask |= lower << (self.neg * (first.bit_length()-1))
                    positives ^= first
                lower |= block & self.negative_bits
            values.add(mask)
        maximal = []
        for mask in sorted(values, key=int.bit_count, reverse=True):
            if all(mask & old != mask for old in maximal):
                maximal.append(mask)
        return maximal

    @lru_cache(maxsize=2000)
    def postings(self, word):
        suffix = self.coverage(word)
        indexes = [0]*self.pairs
        for index, mask in enumerate(suffix):
            while mask:
                first = mask & -mask
                indexes[first.bit_length()-1] |= 1 << index
                mask ^= first
        return indexes, (1 << len(suffix))-1

    def feasible(self, word):
        # Rename the shorter half in first-occurrence order to improve sharing.
        table = dict(zip(dict.fromkeys(word), "0123456789"))
        word = "".join(table[c] for c in word)
        m = len(word)//2
        left, right = word[:m], word[m:][::-1]
        indexes, all_indices = self.postings(left)
        for mask in self.coverage(right):
            missing = self.full ^ mask
            possible = all_indices
            while possible and missing:
                first = missing & -missing
                possible &= indexes[first.bit_length()-1]
                missing ^= first
            if possible:
                return True
        return False


def main():
    packet = json.loads(Path(sys.argv[1]).read_text())
    spec = json.loads(Path(packet["inputs"][0]).read_text())
    search = SplitSearch(spec["n"], spec["k"])
    results = {case:search.feasible(case.split("-")[1]) for case in packet["domain"]}
    case = next(case for case, ok in results.items() if ok)
    word = case.split("-")[1]
    mutated = word.replace(word[0], "")
    observed = search.feasible(mutated)
    assert observed is False
    print(json.dumps({"results":results, "negative_controls":[{
        "case":case, "mutation":"delete every occurrence of first digit, yielding " + mutated,
        "outcome":"rejected", "observed":observed}]}))


if __name__ == "__main__":
    main()
