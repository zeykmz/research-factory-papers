"""SAT-free enumeration of tight three-threshold contact graphs."""
from collections import Counter
from itertools import combinations, permutations, product
import json


def submasks(mask):
    candidate = mask
    while candidate:
        yield candidate
        candidate = (candidate - 1) & mask


def normalize(word):
    mapping = {}
    return ''.join('4' if x == 4 else str(mapping.setdefault(x, len(mapping))) for x in word)


def orbit(word):
    return min(normalize(word), normalize(word[::-1]))


def collect_orders(labels, edges, orders):
    incoming = [0] * 9
    for a, b in edges:
        incoming[b] |= 1 << a

    def extend(used, word):
        if used == 511:
            orders.add(orbit(word))
            return
        for i in range(9):
            if not (used >> i & 1) and not (incoming[i] & ~used):
                extend(used | (1 << i), word + (labels[i],))

    extend(0, ())


def templates(rows, orders):
    left, middle, right = rows
    leftmask = sum(1 << i for i in left)
    rightmask = sum(1 << i for i in right)
    triples = [sum(1 << x for x in t) for t in combinations(range(5), 3)]
    stats = Counter()
    for mids in permutations(middle):
        options = []
        for m in mids:
            options.append([(a,b) for a in submasks(leftmask & ~(1 << m))
                            for b in submasks(rightmask & ~(1 << m) & ~a)])
        for rectangles in product(*options):
            stats['rectangle_triples'] += 1
            starts, ends = zip(*rectangles)
            links = [(i,j) for i,j in combinations(range(3), 2)
                     if not (starts[i] & (1 << mids[j]) and ends[j] & (1 << mids[i]))]
            for mask in triples:
                reachable = [bool(starts[i] & mask and mask & (1 << m))
                             for i,m in enumerate(mids)]
                for i,j in links:
                    if reachable[i] and mask & (1 << mids[j]):
                        reachable[j] = True
                if not any(seen and ends[i] & mask for i,seen in enumerate(reachable)):
                    break
            else:
                stats['passing'] += 1
                edges = [(l,3+m) for l,x in enumerate(left) for m in range(3)
                         if starts[m] & (1 << x)]
                edges += [(3+m,6+r) for r,x in enumerate(right) for m in range(3)
                          if ends[m] & (1 << x)]
                # Our case fixes the middle linear order even for missing middle wires.
                edges += [(3,4),(4,5)]
                collect_orders(left + mids + right, edges, orders)
    return dict(stats)


def census():
    orders = set()
    report = {}
    for unique_row in range(3):
        # Two absent doubled labels in the singleton's row, one in each other.
        available = iter(range(4))
        rows = []
        for i in range(3):
            missing = {next(available) for _ in range(2 if i == unique_row else 1)}
            rows.append(tuple(x for x in range(5) if
                              (x == 4 and i == unique_row) or (x < 4 and x not in missing)))
        report[str(unique_row)] = templates(rows, orders)
    return report, sorted(orders)


def formula_words():
    first = tuple(range(4))
    return {orbit(first + (4,) + second) for second in permutations(first)
            if second[0] != first[-1]}


if __name__ == '__main__':
    counts, words = census()
    if set(words) != formula_words():
        raise ValueError('Row search differs from the prescribed first/last-letter rule.')
    print(json.dumps({'templates': counts, 'feasible_three_orders': words,
                      'formula_agrees': True}, indent=2))
