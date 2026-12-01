"""Independent physical chain checks using positions for all Boolean inputs."""
import itertools
from functools import lru_cache
from check import SplitSearch


def advance(state, gap, digit):
    return tuple(q + (q == gap and (digit < 0 or bool(x & (1 << digit))))
                 for x, q in enumerate(state))


def close(states, width):
    states = set(states)
    queue = list(states)
    while queue:
        state = queue.pop()
        for j in range(width):
            nxt = advance(state, j, -1)
            if nxt not in states:
                states.add(nxt)
                queue.append(nxt)
    return states


def physical_cases(n, width, length):
    inputs = 1 << n
    @lru_cache(maxsize=None)
    def all_states(word):
        if not word:
            return close({(0,)*inputs}, width)
        old = all_states(word[:-1])
        new = set(old)
        for state in old:
            for j in range(width):
                new.add(advance(state, j, word[-1]))
        return close(new, width)
    seen = 0
    searches = {k:SplitSearch(n, k) for k in range(1,n+1)}
    for m in range(length+1):
        for word in itertools.product(range(n), repeat=m):
            predicates = {tuple(q == width for q in state) for state in all_states(word)}
            for k in searches:
                target = tuple(x.bit_count() >= k for x in range(inputs))
                spelling = "".join(map(str, word))
                exact = searches[k].feasible(spelling)
                assert (target in predicates) == exact, (n, k, word, exact)
                seen += 1
    return seen


def schedule_checks():
    count = 0
    for width in (1,2,3):
        actions = list(itertools.product(range(width), (-1,0,1)))
        for m in range(5):
            for seq in itertools.product(actions, repeat=m):
                reverse = [(width-1-j,d) for j,d in reversed(seq)]
                for x in range(4):
                    walk = 0
                    reachable = {0}
                    for j,d in seq:
                        if d < 0 or x & (1 << d):
                            walk += walk == j
                            if j in reachable:
                                reachable.add(j+1)
                        assert walk == max(reachable)
                    backward = 0
                    for j,d in reverse:
                        if d < 0 or x & (1 << d):
                            backward += backward == j
                    assert (walk == width) == (backward == width)
                    count += 1
    return count


if __name__ == "__main__":
    print("physical threshold/word comparisons", physical_cases(2, 5, 4) + physical_cases(3, 4, 3))
    print("physical path/reversal comparisons", schedule_checks())
