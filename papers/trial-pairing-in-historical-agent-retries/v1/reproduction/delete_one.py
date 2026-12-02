"""Post-design leave-one-task-out perturbation of the finite domain comparisons."""
from fractions import Fraction
from itertools import permutations
import json
from pathlib import Path


ROOT = Path(__file__).with_name("projection.json")
PERMUTATIONS = tuple(permutations(range(4)))
DERANGED = tuple(p for p in PERMUTATIONS if all(i != j for i, j in enumerate(p)))


def successes(left, right, order):
    return sum(a or right[j] for a, j in zip(left, order))


def calculate(task_ids, rows, omitted):
    retained = [rows[t] for t in task_ids if t != omitted]
    n = len(retained)
    mixed = {p: Fraction(sum(r["switch"][p] for r in retained), 4 * n) for p in PERMUTATIONS}
    repeat = {}
    for arm in ("gpt", "claude"):
        repeat[arm] = {p: Fraction(sum(r[arm][p] for r in retained), 4 * n) for p in DERANGED}
    uniform_self = max(sum(values.values()) / 9 for values in repeat.values())
    paired = {p: mixed[p] - max(values[p] for values in repeat.values()) for p in DERANGED}
    return {
        "min_common_minus_uniform_self": min(mixed.values()) - uniform_self,
        "uniform_distinct_minus_uniform_self": sum(mixed[p] for p in DERANGED) / 9 - uniform_self,
        "min_same_derangement_minus_self_on_that_derangement": min(paired.values()),
    }


def domain_result(a, b):
    task_ids = sorted(a)
    rows = {}
    for t in task_ids:
        first, second = ([attempt["reward"] for attempt in arm[t]] for arm in (a, b))
        rows[t] = {"switch": {p: successes(first, second, p) for p in PERMUTATIONS},
                   "gpt": {p: successes(first, first, p) for p in DERANGED},
                   "claude": {p: successes(second, second, p) for p in DERANGED}}
    full = calculate(task_ids, rows, None)
    values = {t: calculate(task_ids, rows, t) for t in task_ids}
    summary = {}
    for metric in full:
        low, high = min(v[metric] for v in values.values()), max(v[metric] for v in values.values())
        summary[metric] = {"full": full[metric], "minimum": low, "maximum": high,
                           "one_minimizing_task": next(t for t in task_ids if values[t][metric] == low),
                           "one_maximizing_task": next(t for t in task_ids if values[t][metric] == high),
                           "positive": sum(v[metric] > 0 for v in values.values()),
                           "zero": sum(v[metric] == 0 for v in values.values()),
                           "negative": sum(v[metric] < 0 for v in values.values())}
    return {"summary": summary, "by_omitted_task": values}


if __name__ == "__main__":
    data = json.loads(ROOT.read_bytes())
    results = {d: domain_result(*(arm["attempts"] for arm in data if arm["domain"] == d))
               for d in ("airline", "retail")}
    print(json.dumps(results, sort_keys=True, indent=2, default=str))
