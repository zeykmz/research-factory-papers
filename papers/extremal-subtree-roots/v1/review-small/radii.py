"""Exact dyadic enclosures of the largest zero radius, by Schur reduction."""
from functools import reduce
from math import gcd
from pathlib import Path
import json
import sys


def polynomial(code):
    # Each subset induces a forest, which is connected iff edges = vertices - 1.
    stack = []
    parent = []
    for char in code:
        if char == "(":
            parent.append(stack[-1] if stack else None)
            stack.append(len(parent) - 1)
        else:
            stack.pop()
    counts = [0] * (len(parent) + 1)
    for mask in range(1, 1 << len(parent)):
        k = mask.bit_count()
        edges = sum(1 for child, par in enumerate(parent)
                    if par is not None and mask >> child & 1 and mask >> par & 1)
        if k == edges + 1:
            counts[k] += 1
    return counts


def schur(coeff, numerator):
    d = len(coeff) - 1
    a = [c * numerator**k * 16384**(d-k) for k, c in enumerate(coeff)]
    while len(a) > 1:
        if abs(a[0]) >= abs(a[-1]):
            return False
        b = [a[-1]*a[k] - a[0]*a[-1-k] for k in range(1, len(a))]
        common = reduce(gcd, b)
        a = [c // common for c in b]
    return True


def radius_floor(coeff):
    lo, hi = 0, 16384
    while not schur(coeff, hi):
        hi *= 2
    while hi > lo + 1:
        mid = (lo + hi) // 2
        if schur(coeff, mid):
            hi = mid
        else:
            lo = mid
    assert (lo == 0 or not schur(coeff, lo)) and schur(coeff, lo + 1)
    return lo


def main():
    packet = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    results = {}
    controls = []
    for case in packet["domain"]:
        coeff = polynomial(case.split("/")[1])[1:]  # discard the forced zero
        results[case] = radius_floor(coeff)
        if case in ("3/((()))", "5/((()()()))"):
            coeff[0] += 1
            mutated = radius_floor(coeff)
            assert mutated != results[case]
            controls.append(dict(case=case, mutation="add one spurious singleton",
                                 outcome="rejected", observed=mutated))
    print(json.dumps(dict(results=results, negative_controls=controls), indent=2))


if __name__ == "__main__":
    main()
