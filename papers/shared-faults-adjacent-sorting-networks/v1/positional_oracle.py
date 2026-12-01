"""Finite positional-cost oracle for the public census, using forward permutation states.

Each state keeps the least price and a witnessing set of separately omitted
positions. Lemma 2.1 in the paper permits a single descending starting input.
This small-domain oracle can visit n! permutations and is intended for replay.
"""

from math import inf


def margin(n, gates):
    start = tuple(range(n, 0, -1))
    states = {start: (0, ())}
    for position, (gap, price) in enumerate(gates, 1):
        following = {}
        for values, (cost, omitted) in states.items():
            live = list(values)
            live[gap - 1:gap + 1] = sorted(live[gap - 1:gap + 1])
            for result, candidate in (
                (tuple(live), (cost, omitted)),
                (values, (cost + price, omitted + (position,))),
            ):
                if result not in following or candidate < following[result]:
                    following[result] = candidate
        states = following
    target = tuple(range(1, n + 1))
    cost, omitted = min((record for state, record in states.items() if state != target),
                        default=(inf, ()))
    return {"cost": cost, "omit": list(omitted)}
