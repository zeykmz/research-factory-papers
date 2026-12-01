"""Enumerate the reversal quotient directly from the multiplicities."""
import json
import sys
from pathlib import Path


def restricted(counts, prefix=""):
    if not any(counts):
        yield prefix
        return
    for digit, count in enumerate(counts):
        if count == 0:
            continue
        counts[digit] -= 1
        yield from restricted(counts, prefix + str(digit))
        counts[digit] += 1


def normalize(word, counts):
    mapping = {}
    result = []
    for digit in word:
        same = [str(i) for i, n in enumerate(counts) if n == counts[int(digit)]]
        if digit not in mapping:
            mapping[digit] = next(x for x in same if x not in mapping.values())
        result.append(mapping[digit])
    return "".join(result)


def main(path):
    spec = json.loads(path.read_text(encoding="utf-8-sig"))
    counts = spec["orders"]["multiplicities"]
    orders = ["order-" + w for w in restricted(counts.copy())
              if w == normalize(w, counts) and w <= normalize(w[::-1], counts)]
    lower, upper = spec["slices"]["special_mask"]
    slices = [f"slice-{n}-{m:02}" for n in spec["slices"]["outside_live"]
              for m in range(lower, upper + 1)]
    print(json.dumps({"strata": {"order": sorted(orders), "slice": sorted(slices),
                                 "control": ["control-" + spec["control_word"]]}}))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
