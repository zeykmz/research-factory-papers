"""Generate CNFs and check complete finite exclusion using stdlib RUP verification."""
import argparse
from collections import Counter
import gzip
from itertools import combinations
import json
from multiprocessing import Pool
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import perf_counter

if not __debug__:
    raise RuntimeError("Certificate checks require Python assertions; remove -O or PYTHONOPTIMIZE.")


def canonical(word):
    repeated = {}
    return "".join("4" if letter == "4" else repeated.setdefault(letter, str(len(repeated)))
                   for letter in word)


def order_domain():
    def partitions(positions):
        if not positions:
            yield []
            return
        a, *rest = positions
        for b in rest:
            for tail in partitions([p for p in rest if p != b]):
                yield [(a, b), *tail]

    words = set()
    for single in range(9):
        for pairs in partitions([p for p in range(9) if p != single]):
            letters = ["4"] * 9
            for label, (i, j) in enumerate(pairs):
                letters[i] = letters[j] = str(label)
            words.add("".join(letters))
    assert len(words) == 945
    reduced = sorted({min(word, canonical(word[::-1])) for word in words})
    assert len(reduced) == 485
    return reduced


def encoding(word, k):
    # Positions 0,10 are terminals; positions 1..9 are controlled contacts.
    variables = {}
    clauses = []

    def var(*key):
        if key not in variables:
            variables[key] = len(variables) + 1
        return variables[key]

    for weight in (k - 1, k):
        for live in combinations("01234", weight):
            active = [0] + [i for i, label in enumerate(word, 1) if label in live] + [10]
            row = "".join(live)
            for b, j in enumerate(active[1:], 1):
                if weight == k - 1:
                    # Every reachable predecessor with a selected wire forces j reachable.
                    for i in active[:b]:
                        c = [-var("wire", i, j)]
                        if i:
                            c.append(-var("row", row, i))
                        if j != 10:
                            c.append(var("row", row, j))
                        clauses.append(c)
                else:
                    # Every asserted reachable vertex must cite an earlier reachable predecessor.
                    choices = [] if j == 10 else [-var("row", row, j)]
                    for i in active[:b]:
                        wire = var("wire", i, j)
                        if i == 0:
                            choices.append(wire)
                        else:
                            why = var("reason", row, i, j)
                            choices.append(why)
                            clauses.extend([[-why, wire], [-why, var("row", row, i)]])
                    clauses.append(choices)
    return clauses, len(variables)


def check_proof(formula, nvars, proof):
    # Watched-literal propagation. Each RUP step temporarily assumes the negation
    # of every literal in the proposed clause. A contradiction justifies adding it.
    clauses = []
    watched = [[] for _ in range(2 * nvars + 1)]
    units = []

    def add(items):
        c = list(items)
        if len(c) == 1:
            units.append(c[0])
        elif len(c) > 1:
            idx = len(clauses)
            clauses.append(c)
            watched[c[0]].append(idx)
            watched[c[1]].append(idx)

    def contradicts(assumptions):
        assign = [0] * (nvars + 1)
        queue = list(units)
        queue.extend(assumptions)
        while queue:
            lit = queue.pop()
            sign = 1 if lit > 0 else -1
            a = abs(lit)
            if assign[a] == -sign:
                return True
            if assign[a]:
                continue
            assign[a] = sign
            false = -lit
            listening = watched[false]
            p = 0
            while p < len(listening):
                idx = listening[p]
                clause = clauses[idx]
                if clause[0] == false:
                    clause[0], clause[1] = clause[1], clause[0]
                assert clause[1] == false
                other = clause[0]
                if assign[abs(other)] == (1 if other > 0 else -1):
                    p += 1
                    continue
                for j in range(2, len(clause)):
                    v = clause[j]
                    if assign[abs(v)] != (-1 if v > 0 else 1):
                        clause[1], clause[j] = v, false
                        listening[p] = listening[-1]
                        listening.pop()
                        watched[v].append(idx)
                        break
                else:
                    queue.append(other)
                    p += 1
        return False

    for clause in formula:
        add(clause)
    assert type(proof) is list and proof and proof[-1] == []
    for i, clause in enumerate(proof):
        assert type(clause) is list and (clause or i == len(proof) - 1)
        assert all(type(lit) is int and 0 < abs(lit) <= nvars for lit in clause)
        assert len(set(clause)) == len(clause) and not any(-x in clause for x in clause)
        assert contradicts([-lit for lit in clause]), "failed RUP check"
        add(clause)


def build(word):
    from pysat.solvers import Glucose3
    for k in (4, 3):
        formula, _ = encoding(word, k)
        with Glucose3(bootstrap_with=formula, with_proof=True) as s:
            if not s.solve():
                proof = [[int(v) for v in line.split()[:-1]] for line in s.get_proof()
                         if not line.startswith("d")]
                return [word, k, proof]
    raise AssertionError(f"both thresholds possible on {word}")


def verify_row(pair):
    line, expected = pair
    record = json.loads(line)
    assert type(record) is list and len(record) == 3
    word, k, proof = record
    assert word == expected and type(k) is int and k in (3, 4)
    formula, nvars = encoding(word, k)
    check_proof(formula, nvars, proof)
    return k, len(proof)


def input_rows(source, domain):
    return list(zip(source, domain, strict=True))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--generate", action="store_true")
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    start = perf_counter()
    domain = order_domain()
    path = args.certificate
    temporary = None
    try:
        if args.generate:
            with NamedTemporaryFile(dir=path.parent, delete=False) as f:
                temporary = Path(f.name)
                with Pool(processes=args.jobs, maxtasksperchild=40) as pool:
                    with gzip.GzipFile(filename=path.stem, fileobj=f, mode="wb", mtime=0) as out:
                        for rec in pool.imap(build, domain):
                            out.write((json.dumps(rec, separators=(",", ":")) + "\n").encode())
        counts = Counter()
        checked_steps = 0
        with gzip.open(temporary or path, "rt", encoding="ascii") as f:
            rows = input_rows(f, domain)
        with Pool(args.jobs) as pool:
            for k, steps in pool.imap(verify_row, rows):
                counts[k] += 1
                checked_steps += steps
        if temporary:
            temporary.replace(path)
    finally:
        if temporary and temporary.exists():
            temporary.unlink()
    print(json.dumps(dict(orders=len(domain), excluded_thresholds=dict(counts),
                          rup_steps=checked_steps, seconds=round(perf_counter() - start, 2)),
                     sort_keys=True))


if __name__ == "__main__":
    main()
