"""Optional search tool. Supply z3-solver on PYTHONPATH; check witnesses separately."""
import argparse
import json
from pathlib import Path

import z3


def solve(word, thresholds, timeout):
    assert sorted(word.count(i) for i in range(5)) == [1, 2, 2, 2, 2]
    assert sorted(set(thresholds)) == thresholds
    n = len(word) + 1
    wires = [(i, j) for i in range(n) for j in range(i + 1, n + 1)]
    solver = z3.Solver()
    solver.set(timeout=1000 * timeout)
    gates = {k: {e: z3.Bool(f"wire_{k}_{e[0]}_{e[1]}") for e in wires}
             for k in thresholds}
    for lo, hi in zip(thresholds, thresholds[1:]):
        for e in wires:
            solver.add(z3.Implies(gates[hi][e], gates[lo][e]))
    # Monotonicity of positive labelled reachability suffices on the boundary.
    for k in thresholds:
        for m in range(32):
            if m.bit_count() not in (k, k - 1):
                continue
            reachable = [z3.BoolVal(True)]
            for j in range(1, n + 1):
                if j < n and not (m >> word[j - 1] & 1):
                    reachable.append(z3.BoolVal(False))
                    continue
                flag = z3.Bool(f"reach_{k}_{m}_{j}")
                solver.add(flag == z3.Or([z3.And(reachable[i], gates[k][i, j])
                                          for i in range(j)]))
                reachable.append(flag)
            solver.add(reachable[-1] if m.bit_count() == k else z3.Not(reachable[-1]))
    result = solver.check()
    if result == z3.sat:
        model = solver.model()
        return str(result), dict(order=word, wires={k: [e for e in wires if
                                z3.is_true(model.eval(gates[k][e]))] for k in thresholds})
    return str(result), None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("order", help="topological contact labels, e.g. 012340123")
    parser.add_argument("--thresholds", default="345")
    parser.add_argument("--timeout", default=60, type=int, help="seconds")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result, certificate = solve(list(map(int, args.order)), list(map(int, args.thresholds)),
                                args.timeout)
    print(f"{args.order} {args.thresholds} {result}", flush=True)
    if certificate:
        payload = json.dumps(certificate, indent=2)
        if args.output is None:
            print(payload)
        else:
            args.output.write_text(payload + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
