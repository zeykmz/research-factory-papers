"""Cross-check both per-threshold Z3 censuses using the separate asymmetric CNFs."""
import argparse
from collections import Counter
import json
from pathlib import Path

from upper_certificate import encoding, order_domain


def validate_wires(word, k, certificate):
    assert certificate["order"] == list(map(int, word))
    wires = certificate["wires"][str(k)]
    assert all(0 <= i < j <= 10 for i, j in wires)
    for m in range(32):
        live = {0}
        for j in range(1, 11):
            if j < 10 and not (m >> int(word[j - 1]) & 1):
                continue
            if any(a in live and b == j for a, b in wires):
                live.add(j)
        assert (10 in live) == (m.bit_count() >= k)


def main():
    from pysat.solvers import Glucose3
    parser = argparse.ArgumentParser()
    parser.add_argument("result", type=Path)
    parser.add_argument("--rebuild-from", type=Path,
                        help="directory containing the two Z3 per-threshold JSONL shard sets")
    args = parser.parse_args()
    if args.rebuild_from:
        all_rows = {}
        for k in (3, 4):
            rows = {}
            for file in args.rebuild_from.glob(f".rf-tmp-solo-{k}-*.jsonl"):
                for line in file.read_text(encoding="utf-8").splitlines():
                    row = json.loads(line)
                    word = row["word"]
                    assert word not in rows and row["status"] in ("sat", "unsat")
                    if row["status"] == "sat":
                        validate_wires(word, k, row["certificate"])
                    else:
                        assert row["certificate"] is None
                    rows[word] = row["status"]
            assert sorted(rows) == order_domain()
            all_rows[str(k)] = sorted(w for w, s in rows.items() if s == "sat")
        args.result.write_text(json.dumps(all_rows, indent=2) + "\n", encoding="utf-8")
    stored = json.loads(args.result.read_text(encoding="utf-8"))
    domain = order_domain()
    counts = Counter()
    for k in (3, 4):
        actual = []
        for word in domain:
            formula, _ = encoding(word, k)
            with Glucose3(bootstrap_with=formula) as s:
                if s.solve():
                    actual.append(word)
        assert actual == stored[str(k)]
        counts[k] = len(actual)
    assert not set(stored["3"]) & set(stored["4"])
    print(json.dumps(dict(order_orbits=len(domain), feasible_orders=counts, intersection=0)))


if __name__ == "__main__":
    main()
