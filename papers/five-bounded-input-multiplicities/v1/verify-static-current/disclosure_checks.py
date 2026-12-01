"""Independent post-disclosure checks of the hand-order rule and physical lift."""
import collections
import itertools
import json
from pathlib import Path

from check import transfer
from domain import normalize, restricted


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
EMPTY = {"modules": []}


def load(path):
    return json.loads(path.read_bytes())


def order_rule(word):
    return (word[4] == "4" and set(word[:4]) == set(word[5:]) == set("0123")
            and word[3] != word[5])


def row_witness(word):
    a, d = word[5], word[3]
    p, q = sorted(set("0123") - {a, d})
    named = {"a": a, "d": d, "p": p, "q": q, "e": "4"}
    left = ["La", "Lp", "Lq"]
    right = ["Rp", "Rq", "Rd"]
    edges = [("s", v) for v in left] + [(v, "t") for v in right]
    for m, incoming, outgoing in [("Md", "aq", "p"), ("Me", "ap", "qd"), ("Ma", "q", "dp")]:
        edges += [("L" + c, m) for c in incoming] + [(m, "R" + c) for c in outgoing]
    edges += [("Md", "Me"), ("Me", "Ma")]
    vertices = left + ["Md", "Me", "Ma"] + right
    labels = {v: int(named[v[-1]]) for v in vertices}
    rank = {v: (word[:5].index(str(labels[v])) if v in left + ["Md", "Me"] else
                5 + word[5:].index(str(labels[v]))) for v in vertices}
    rank.update(s=-1, t=9)
    assert all(rank[u] < rank[v] for u, v in edges)
    return {"labels": labels, "free_arcs": edges}


def physical(base, gates, m):
    labels = base["labels"].copy()
    edges = list(map(tuple, base["free_arcs"]))
    for i, module in enumerate(gates["modules"]):
        k = module["threshold"]
        if k > m:
            continue
        previous = []
        for j in range(k):
            layer = []
            for value in range(j, m - k + j + 1):
                v = (i, j, value)
                labels[v] = 5 + value
                layer.append(v)
                if j == 0:
                    edges.extend((tail, v) for tail in module["tails"])
                else:
                    edges.extend((u, v) for u in previous if u[-1] < value)
                if j == k - 1:
                    edges.extend((v, head) for head in module["heads"])
            previous = layer
    indegree = collections.Counter(v for u, v in edges)
    successors = collections.defaultdict(list)
    for u, v in edges:
        successors[u].append(v)
    todo = [v for v in [*labels, "s", "t"] if not indegree[v]]
    seen = 0
    while todo:
        u = todo.pop()
        seen += 1
        for v in successors[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                todo.append(v)
    assert seen == len(labels) + 2
    return {"labels": labels, "free_arcs": edges}


def main():
    results = load(HERE / "checked.json")["results"]
    counts = [2, 2, 2, 2, 1]
    strata = collections.Counter()
    for word in restricted(counts.copy()):
        if word != normalize(word, counts):
            continue
        key = "order-" + min(word, normalize(word[::-1], counts))
        t3, t4 = results[key]
        assert t3 == order_rule(word)
        c = word.index("4")
        n_cross = len(set(word[:c]) & set(word[c + 1:]))
        assert not (n_cross == 4 and t4)
        strata["words"] += 1
        if t3:
            net = row_witness(word)
            for mask in range(32):
                assert transfer(net, EMPTY, 0, mask) == (mask.bit_count() >= 3)
                strata["row_truth_entries"] += 1
            strata["row_templates"] += 1
    base = load(ROOT / "capacity/dag-witness.json")
    gates = load(ROOT / "lift/lower-gates.json")
    lifts = {}
    for m in range(7):
        graph = physical(base, gates, m)
        costs = collections.Counter(graph["labels"].values())
        assert [costs[i] for i in range(5)] == counts
        outside = [costs[i] for i in range(5, m + 5)]
        assert max(outside, default=0) <= 8
        for mask in range(1 << (m + 5)):
            assert transfer(graph, EMPTY, 0, mask) == (mask.bit_count() >= 3)
        lifts[m + 5] = outside
    print(json.dumps({"rows": dict(strata), "outside_copies_by_n": lifts}))


if __name__ == "__main__":
    main()
