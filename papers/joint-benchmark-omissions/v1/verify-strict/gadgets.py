"""Post-disclosure finite controls for the two ballot constructions."""
from itertools import combinations, product


def ballot(gap, universe):
    return ("A", *sorted(gap), "B", *sorted(universe - gap))


def oracle(rows, r, c):
    # Enumerate the retained-row choice, then tally every individual name deletion
    # by literal reranking. Name effects add on strict rankings.
    names = set(rows[0]) - {"A", "B"}
    gap = lambda row: row.index("B") - row.index("A")
    original = [gap(row) for row in rows]
    losses = {x: [base - gap(tuple(z for z in row if z != x))
                  for row, base in zip(rows, original)] for x in names}
    initial = sum(original)
    total = {x: sum(scores) for x, scores in losses.items()}
    optimum = [initial, initial, initial]
    for count in range(1 + min(r, len(rows)-1)):
        for omitted in combinations(range(len(rows)), count):
            m = initial - sum(original[i] for i in omitted)
            gain = [max(0, total[x] - sum(losses[x][i] for i in omitted)) for x in names]
            value = m - sum(sorted(gain, reverse=True)[:c])
            optimum[0] = min(optimum[0], m)
            optimum[2] = min(optimum[2], value)
            if not omitted:
                optimum[1] = value
    return optimum


def balanced(n, m, edges, k):
    names = set(range(m))
    sets = []
    for i in range(n):
        absent = {j for j in range(m) if (i, j) not in edges}
        private = set(range(len(names), len(names) + m+1-len(absent)))
        names.update(private)
        sets.append(absent | private)
    real_sets = sets[:]
    for j in range(m):
        sets.extend([{j}] * (n+1-sum(j in row for row in real_sets)))
    target = k * (m+2) + k * (n+1) - 1
    current = sum(1+len(row) for row in sets)
    sets.extend([set()] * max(0, target-current))
    positives = [ballot(group, names) for group in sets]
    negatives = [("B","A",*sorted(names))] * max(0, current-target)
    return oracle(positives+negatives, k, k)


def degree_two(edges):
    k, n = 3, 4
    padded = edges + [(n+2*j,n+2*j+1) for j in range(k)]
    names = set(range(2*len(padded)))
    sets = [{x for x in names if i in padded[x//2]} for i in range(n+2*k)]
    rows = [ballot(group,names) for group in sets]
    rows.extend([("B","A",*sorted(names))] * (len(sets)-k+1))
    return oracle(rows,k,2*len(padded)-6)


def main():
    checks = 0
    for n,m in product((1,2),repeat=2):
        cells = list(product(range(n),range(m)))
        for mask in range(1<<len(cells)):
            edges = {p for i,p in enumerate(cells) if mask >> i & 1}
            for k in range(1,min(n,m)+1):
                answer = any(all(x in edges for x in product(left,right))
                             for left in combinations(range(n),k)
                             for right in combinations(range(m),k))
                row,name,joint = balanced(n,m,edges,k)
                assert row>0 and name>0 and (joint<0)==answer
                checks += 1
    print("Balanced source graph and k instances:", checks)
    possible = list(combinations(range(4),2))
    yes = 0
    for mask in range(1<<len(possible)):
        edges = [p for i,p in enumerate(possible) if mask >> i & 1]
        answer = any(all(p in edges for p in combinations(vertices,2))
                     for vertices in combinations(range(4),3))
        row,name,joint = degree_two(edges)
        assert row>0 and name>0 and ((answer and joint==-1) or (not answer and joint>=1))
        yes += answer
    print("Doubled frequency-two source graphs:", 64, "strict yes:", yes, "strict no:",64-yes)


if __name__ == "__main__":
    main()
