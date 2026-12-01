"""Construct reversal orbits by placing equal-label occurrences in free positions."""
import itertools
import json
import sys
from pathlib import Path


def strata(spec):
    result = {}
    for name, caps in spec["profiles"].items():
        representatives = set()
        digits = list(map(str, range(len(caps))))
        groups = [[digits[i] for i, cap in enumerate(caps) if cap == c]
                  for c in sorted(set(caps))]

        def canonical(word):
            names = {}
            for group in groups:
                seen = sorted(group, key=word.index)
                names.update(zip(seen, group))
            return "".join(names[c] for c in word)

        def place(i, free, slots):
            if i == len(caps):
                word = "".join(slots)
                representatives.add(min(word, canonical(word[::-1])))
                return
            previous = [j for j in range(i) if caps[j] == caps[i]]
            for occupied in itertools.combinations(free, caps[i]):
                if previous and occupied[0] < slots.index(digits[previous[-1]]):
                    continue
                remaining = tuple(p for p in free if p not in occupied)
                for p in occupied:
                    slots[p] = digits[i]
                place(i + 1, remaining, slots)
                for p in occupied:
                    slots[p] = ""

        place(0, tuple(range(sum(caps))), [""] * sum(caps))
        result[name] = [name + "-" + word for word in sorted(representatives)]
    return result


if __name__ == "__main__":
    print(json.dumps({"strata": strata(json.loads(Path(sys.argv[1]).read_text()))}))
