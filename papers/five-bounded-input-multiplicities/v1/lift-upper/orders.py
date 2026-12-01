"""Scan acyclic orders modulo permutation of twice-used labels and reversal."""
import argparse
from collections import Counter
import json
from pathlib import Path

from find_nested import solve


def canonical(word):
    names = {}
    return "".join("4" if x == "4" else names.setdefault(x, str(len(names))) for x in word)


def orders(prefix="", used=()):
    if len(prefix) == 9:
        if prefix <= canonical(prefix[::-1]):
            yield prefix
        return
    for x in "01234":
        if prefix.count(x) >= (1 if x == "4" else 2):
            continue
        if x != "4" and x not in used and int(x) != len(used):
            continue
        yield from orders(prefix + x, (*used, x) if x not in used and x != "4" else used)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--thresholds", default="34")
    parser.add_argument("--parts", type=int, default=1)
    parser.add_argument("--part", type=int, default=0)
    parser.add_argument("--stop-at-sat", action="store_true")
    parser.add_argument("--timeout", default=30, type=int)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    domain = list(orders())
    print("representatives", len(domain), flush=True)
    counts = Counter()
    with args.output.open("w", encoding="utf-8") as f:
        for i in range(args.part, len(domain), args.parts):
            word = domain[i]
            result, certificate = solve(list(map(int, word)), list(map(int, args.thresholds)),
                                        args.timeout)
            counts[result] += 1
            print(json.dumps(dict(word=word, status=result, certificate=certificate)), file=f, flush=True)
            if certificate and args.stop_at_sat:
                break
    print(dict(counts))


if __name__ == "__main__":
    main()
