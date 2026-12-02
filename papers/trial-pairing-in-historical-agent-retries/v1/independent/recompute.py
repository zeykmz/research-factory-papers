"""Blind calculation on the projected binary release panels (Python standard library)."""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction
from hashlib import sha1, sha256
from itertools import permutations
import json
from pathlib import Path
from random import Random
import subprocess


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def table(left, right):
    return [[int(a == 1 or b == 1) for b in right] for a in left]


def mapped(matrix, mapping):
    return sum(matrix[i][j] for i, j in enumerate(mapping))


def panel(models):
    g, c = models
    check(g["tasks"] == c["tasks"] and g["tasks"], "task fingerprints differ")
    for m in models:
        check(set(m["tasks"]) == set(m["attempts"]), "attempt ID coverage")
    ks = list(g["tasks"])
    n = len(ks)
    maps = list(permutations(range(4)))
    der = [p for p in maps if all(i != j for i, j in enumerate(p))]
    global_hits = {p: 0 for p in maps}
    g_self, c_self = {p: 0 for p in der}, {p: 0 for p in der}
    lo = hi = 0
    for k in ks:
        raw = [[s["reward"] for s in m["attempts"][k]] for m in models]
        check(all(len(row) == 4 and all(type(v) in (float, int) and v in (0, 1) for v in row)
                  for row in raw), "four binary observations required")
        a, b = raw
        mixed, aa, bb = table(a, b), table(a, a), table(b, b)
        orbit = {p: mapped(mixed, p) for p in maps}
        for p, v in orbit.items():
            global_hits[p] += v
        for p in der:
            g_self[p] += mapped(aa, p)
            c_self[p] += mapped(bb, p)
        min_hits, max_hits = min(orbit.values()), max(orbit.values())
        check((min_hits, max_hits) == (max(sum(a), sum(b)), min(4, sum(a) + sum(b))), "marginal bound")
        lo += min_hits
        hi += max_hits
    scores = {p: Fraction(h, 4*n) for p, h in global_hits.items()}
    def serialize(p):
        return "".join(map(str, p))
    fair = {p: Fraction(global_hits[p] - max(g_self[p], c_self[p]), 4*n) for p in der}
    def mean(hits):
        return str(Fraction(sum(hits), len(hits) * 4*n))
    return dict(task_count=n, gpt_retry=mean(list(g_self.values())), claude_retry=mean(list(c_self.values())),
                independent_16=mean(list(global_hits.values())), different_label_12=mean([global_hits[p] for p in der]),
                same_label_4=str(scores[tuple(range(4))]), common_lower=str(min(scores.values())),
                common_upper=str(max(scores.values())), derangement_lower=str(min(scores[p] for p in der)),
                derangement_upper=str(max(scores[p] for p in der)), taskwise_lower=str(Fraction(lo, 4*n)),
                taskwise_upper=str(Fraction(hi, 4*n)), common_scores={serialize(p):str(s) for p,s in scores.items()},
                fair_derangements={serialize(p):str(s) for p,s in fair.items()})


def read_inputs(packet):
    packet = packet.resolve()
    spec = json.loads(packet.read_bytes())
    source = next(parent for parent in (packet.parent, packet.parent.parent)
                  if all((parent/path).is_file() for path in spec["inputs"]))
    selected, rows = [json.loads((source/path).read_bytes()) for path in spec["inputs"]]
    file_keys = ("domain", "model", "file", "size", "blob")
    signature = lambda x: tuple(x[k] for k in file_keys)
    check(len(rows) == len(selected["files"]) == 4 and
          {signature(x) for x in rows} == {signature(x) for x in selected["files"]}, "selection identity")
    sets = {k: sorted((x for x in rows if x["domain"] == k), key=lambda x:x["model"],reverse=True)
            for k in spec["domain"]}
    for models in sets.values():
        check(len(models) == 2 and models[0]["model"].startswith("gpt-") and models[1]["model"].startswith("claude-"),
              "model pair")
    return sets


def main(path, mutate):
    models = read_inputs(path)
    results = {k: panel(v) for k,v in models.items()}
    if not mutate:
        return results
    controls = []
    for case, rows in models.items():
        altered = deepcopy(rows)
        for obs in altered[1]["attempts"].values():
            obs[0], obs[1] = obs[1], obs[0]
        observed = panel(altered)
        check(results[case] != observed, "relabel did not change outcome")
        invariants = ("independent_16", "common_lower", "common_upper", "taskwise_lower", "taskwise_upper",
                      "gpt_retry", "claude_retry")
        check(all(observed[k] == results[case][k] for k in invariants), "invariance failure")
        controls.append(dict(case=case, outcome="rejected", mutation="Swapped Claude labels 0 and 1 throughout this domain while preserving outcomes, seeds and task IDs.",observed=observed))
    return dict(results=results, negative_controls=controls)


def source_audit(packet):
    """Public immutable blobs are parsed in memory. Never print messages or task content."""
    all_models = read_inputs(packet)
    findings = []
    for models in all_models.values():
        fingerprints = []
        for model in models:
            endpoint = "repos/sierra-research/tau2-bench/git/blobs/" + model["blob"]
            raw = subprocess.check_output(["gh", "api", "-H", "Accept: application/vnd.github.raw+json", endpoint])
            blob = sha1(b"blob " + str(len(raw)).encode() + b"\x00" + raw).hexdigest()
            check(len(raw) == model["size"] and blob == model["blob"]
                  and sha256(raw).hexdigest() == model["sha256"], "original byte identifiers")
            data = json.loads(raw)
            info = data["info"]
            check(info["num_trials"] == 4 and info["seed"] == model["base_seed"]
                  and info["git_commit"] == model["recorded_commit"] and info["max_steps"] == model["max_steps"]
                  and info["max_errors"] == model["max_errors"], "original run configuration")
            check(info["agent_info"]["llm"] == model["model"] and info["user_info"]["llm"] == model["user_model"]
                  and info["environment_info"]["domain_name"] == model["domain"], "original domain/model")
            tasks = {str(t["id"]): t for t in data["tasks"]}
            check(len(tasks) == len(data["tasks"]) and set(tasks) == set(model["tasks"]), "original task list")
            def canonical(obj):
                return sha256(json.dumps(obj, sort_keys=True, separators=(",",":"), ensure_ascii=False).encode()).hexdigest()
            signatures = {k:canonical(t) for k,t in tasks.items()}
            check(signatures == model["tasks"], "original task fingerprints")
            fingerprints.append(signatures)
            raw_labels = sorted({s["trial"] for s in data["simulations"]})
            check(raw_labels in ([0,1,2,3],[1,2,3,4]), "unexpected trial range")
            check(len(raw_labels) == 4 and all(type(s) is int for s in raw_labels), "trial labels")
            seed_rng = Random(info["seed"])
            seeds = [seed_rng.randint(0, 1_000_000) for _ in raw_labels]
            visited = set()
            for s in data["simulations"]:
                key = str(s["task_id"])
                i = raw_labels.index(s["trial"])
                bit = s["reward_info"]["reward"]
                check(type(bit) in (float,int) and bit in (0,1), "source binary score")
                check((key,i) not in visited and key in tasks and s["seed"] == seeds[i], "source ID or seed")
                visited.add((key,i))
                check(model["attempts"][key][i] == dict(reward=bit,seed=s["seed"],termination=s["termination_reason"]),
                      "original outcome/seed/termination projection")
            check(len(visited) == 4 * len(tasks), "incomplete original panel")
            findings.append(dict(domain=model["domain"],model=model["model"],git_blob=blob,
                                 sha256=sha256(raw).hexdigest(),size=len(raw),task_hashes_matched=len(tasks),
                                 checked_observations=len(visited),raw_labels=raw_labels,
                                 release_base_seed=info["seed"],per_label_seeds=seeds))
        check(fingerprints[0] == fingerprints[1], "different source task definitions across models")
    return findings


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("packet", type=Path)
    parser.add_argument("--controls", action="store_true")
    parser.add_argument("--audit-source", action="store_true")
    args = parser.parse_args()
    output = source_audit(args.packet) if args.audit_source else main(args.packet, args.controls)
    print(json.dumps(output, indent=2, sort_keys=True))
