"""Independent positive-edge network and truth-table audit of the supplied lift."""
from collections import Counter, defaultdict, deque
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent


class Network:
    def __init__(self):
        self.edges = []

    def edge(self, a, b, label=None):
        self.edges.append((a, b, label))

    def table(self, n):
        """Propagate sets of assignments through paid and free arcs in topological order."""
        incoming = Counter()
        outgoing = defaultdict(list)
        nodes = {"s", "t"}
        for a, b, paid in self.edges:
            nodes.update((a, b))
            incoming[b] += 1
            outgoing[a].append((b, paid))
        frontier = deque(sorted(v for v in nodes if not incoming[v]))
        universe = 1 << n
        masks = [sum(1 << m for m in range(universe) if m & (1 << k)) for k in range(n)]
        active = defaultdict(int)
        active["s"] = (1 << universe) - 1
        seen = 0
        while frontier:
            a = frontier.popleft()
            seen += 1
            for b, k in outgoing[a]:
                active[b] |= active[a] if k is None else active[a] & masks[k]
                incoming[b] -= 1
                if incoming[b] == 0:
                    frontier.append(b)
        if seen != len(nodes):
            raise ValueError("structural directed cycle")
        return active["t"]


def combine(base, modules, m):
    net = Network()
    labels = base["labels"]
    source = lambda v: v + ".out" if v in labels else v
    dest = lambda v: v + ".in" if v in labels else v
    for v, label in labels.items():
        net.edge(dest(v), source(v), label)
    for a, b in base["free_arcs"]:
        net.edge(source(a), dest(b))
    for index, module in enumerate(modules):
        d = module["threshold"]
        if m < d:
            continue
        # A state (i,j) follows i inspected labels and j paid increments.
        # Include only states reachable from the start that can still finish.
        state = {(i, j): f"module{index}.{i}.{j}" for i in range(m + 1) for j in range(d + 1)
                 if j <= i and d-j <= m-i}
        for tail in module["tails"]:
            net.edge(source(tail), state[0, 0])
        for (i, j), before in state.items():
            if (i + 1, j) in state:
                net.edge(before, state[i + 1, j])
            if (i + 1, j + 1) in state:
                net.edge(before, state[i + 1, j + 1], i + 5)
        for head in module["heads"]:
            net.edge(state[m, d], dest(head))
    return net


def abstract_slices(base, modules):
    rows = []
    for level in range(4):
        arcs = list(base["free_arcs"])
        for gate in modules:
            if level >= gate["threshold"]:
                arcs.extend((a, b) for a in gate["tails"] for b in gate["heads"])
        accepts = []
        for mask in range(32):
            allowed = {"s", "t"} | {v for v, k in base["labels"].items() if mask & (1 << k)}
            reached = {"s"}
            while True:
                new = {b for a, b in arcs if a in reached and b in allowed} - reached
                if not new:
                    break
                reached.update(new)
            if "t" in reached:
                accepts.append(mask)
        rows.append(accepts)
    return rows


def split_counts(mask):
    return {"special_mask": mask & 31, "extra_mask": mask >> 5, "total_weight": mask.bit_count()}


def check():
    gates_path = HERE.parent / "lower-gates.json"
    spec = json.loads(gates_path.read_bytes())
    base_path = gates_path.parent / spec["base"]
    base = json.loads(base_path.read_bytes())
    gates = spec["modules"]
    slices = abstract_slices(base, gates)
    for j, row in enumerate(slices):
        assert row == [mask for mask in range(32) if mask.bit_count() + j >= 3]
    shape = ["s", "L0", "L1", "L2", "M3", "M4", "M0", "R1", "R2", "R3", "t"]
    order = {v: i for i, v in enumerate(shape)}
    assert all(order[a] < order[b] for a, b in base["free_arcs"])
    assert all(max(order[a] for a in g["tails"]) < min(order[b] for b in g["heads"]) for g in gates)

    physical = []
    for m in range(10):
        net = combine(base, gates, m)
        accepted = net.table(m+5)
        universe = range(1 << (m+5))
        assert accepted == sum(1 << mask for mask in universe if mask.bit_count() >= 3)
        contacts = Counter(k for a, b, k in net.edges if k is not None)
        counts = [contacts[k] for k in range(m+5)]
        assert counts[:5] == [2, 2, 2, 2, 1]
        for i, count in enumerate(counts[5:]):
            expected = sum(max(0, min(i, d-1) - max(0, d-m+i) + 1)
                           for d in [g["threshold"] for g in gates] if d <= m)
            assert count == expected <= 8
        sum_bound = sum(d * (m - d + 1) for d in [g["threshold"] for g in gates] if d <= m)
        assert sum(counts[5:]) == sum_bound
        physical.append(dict(m=m, assignments=len(universe), accepts=accepted.bit_count(),
                             occurrences=counts, additional_contacts=sum_bound, edges=len(net.edges)))

    m = 3
    universe = range(1 << (m+5))
    expected = sum(1 << mask for mask in universe if mask.bit_count() >= 3)
    controls = []
    for index in range(len(gates) + 1):
        altered = deepcopy(gates)
        if index < len(gates):
            del altered[index]
            change = f"remove module {index+1}"
        else:
            altered[-1]["threshold"] = 2
            change = "lower final module threshold from 3 to 2"
        actual = combine(base, altered, m).table(m+5)
        failed = [mask for mask in universe if (expected ^ actual) & (1 << mask)]
        assert failed
        witness = failed[0]
        controls.append(dict(m=m, change=change, differences=len(failed), witness=split_counts(witness),
                             observed=bool(actual & (1 << witness)), expected=witness.bit_count() >= 3))
    return dict(inputs={p.name: sha256(p.read_bytes()).hexdigest() for p in (gates_path, base_path)},
                topological_exterior=shape, accepted_special_masks_by_extra_count=slices,
                physical_networks=physical, mutations=controls)


if __name__ == "__main__":
    report = json.dumps(check(), indent=2) + "\n"
    if sys.argv[1:] == ["--save"]:
        (HERE / "results.json").write_bytes(report.encode())
    elif not sys.argv[1:]:
        sys.stdout.write(report)
    else:
        raise SystemExit("use no arguments to print, or --save to update results.json")
