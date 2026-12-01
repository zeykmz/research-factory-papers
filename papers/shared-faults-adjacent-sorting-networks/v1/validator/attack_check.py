"""Disclosed finite checks from the independent proof audit."""
from itertools import combinations, permutations

# The two edge labels are integer bit indices 2*e and 2*e+1.
edges = list(combinations(range(4), 2))
m = len(edges)
bundles = [[0, 0] for v in range(4)]
for i, (u, v) in enumerate(edges):
    for s in (0, 1):
        bundles[u][s] |= 1 << (2*i+s)
        bundles[v][s] |= 1 << (2*i+1-s)
chosen = 0
ties = 0
best = 2*m
for D in range(1 << (2*m)):
    options = [[s for s in (0,1) if (D & b[s]) == b[s]] for b in bundles]
    if not all(options):
        continue
    chosen += 1
    ties += int(any(len(a) == 2 for a in options))
    for mask in range(16):
        sides = [(mask >> i) & 1 for i in range(4)]
        if any(s not in a for s,a in zip(sides,options)):
            continue
        cut = sum(sides[u] != sides[v] for u,v in edges)
        assert 2*m-cut <= D.bit_count()
        assert 4-cut <= D.bit_count()-8
    best = min(best, D.bit_count())
print("K4 masks/feasible/with-ties/best", 2**(2*m), chosen, ties, best)

def three(word, failed, input_):
    a = list(input_)
    for t,j in enumerate(word):
        if t not in failed and a[j] > a[j+1]:
            a[j],a[j+1] = a[j+1],a[j]
    return tuple(a)

for delta in (set(), {2}, {0,2}):
    print("physical reverse binary", sorted(delta), three((0,1,0),delta,(1,1,0)))

f,q = 2,2
sizes = (f*q,f*q-1,f*q+1)
word = (0,)*sizes[0]+(1,)*sizes[1]+(0,)*sizes[2]
labels = [0,0,1,1] + list(range(2,2+sizes[1]+sizes[2]))
def score(group):
    ids = sorted(set(labels)) if group else list(range(len(word)))
    for k in range(len(ids)+1):
        winners = []
        for pick in combinations(ids,k):
            absent = {t for t,x in enumerate(labels) if x in pick} if group else set(pick)
            if any(three(word,absent,p) != (0,1,2) for p in permutations(range(3))):
                winners.append(pick)
        if winners: return k,winners
print("positional",score(False),"group",score(True))
