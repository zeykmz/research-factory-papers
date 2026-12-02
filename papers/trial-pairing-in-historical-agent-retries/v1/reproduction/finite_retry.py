"""Reconstruct the finite two-attempt estimands from pinned public tau2 result files."""
import argparse
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
import hashlib
from itertools import permutations
import json
from pathlib import Path
import random
from urllib.error import URLError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parent
INDICES = tuple(range(4))
PERMUTATIONS = tuple(permutations(INDICES))
DERANGEMENTS = tuple(p for p in PERMUTATIONS if all(i != j for i, j in enumerate(p)))
TERMINATIONS = {"user_stop", "agent_stop", "max_steps", "too_many_errors"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def read(name):
    return json.loads((ROOT / name).read_bytes())


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=True).encode()).hexdigest()


def write_new(name, obj):
    payload = json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=True, default=str) + "\n"
    with (ROOT / name).open("x", encoding="utf-8", newline="\n") as file:
        file.write(payload)


def fetch(selection, item):
    path = selection["directory"] + "/" + item["file"]
    repo, rev = selection["repository"], selection["revision"]
    urls = [f"https://raw.githubusercontent.com/{repo}/{rev}/{path}",
            f"https://api.github.com/repos/{repo}/git/blobs/{item['blob']}"]
    errors = []
    for url in urls:
        try:
            req = Request(url, headers={"Accept": "application/vnd.github.raw+json"})
            with urlopen(req, timeout=35) as res:
                data = res.read(item["size"] + 1)
            git = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
            require((len(data), git) == (item["size"], item["blob"]), "source digest or length")
            return json.loads(data), {"url": url, "sha256": hashlib.sha256(data).hexdigest(),
                                      "retrieved_utc": datetime.now(timezone.utc).isoformat()}
        except (URLError, TimeoutError, ValueError) as exc:
            errors.append(type(exc).__name__ + ": " + str(exc))
    raise RuntimeError("Pinned source retrieval failed: " + repr(errors))


def project(raw, item, source, selection):
    info = raw["info"]
    agent, user = info["agent_info"], info["user_info"]
    require(agent["llm"] == item["model"] and user["llm"] == selection["user_model"], "agent/user model mismatch")
    require(info["num_trials"] == 4 and info["environment_info"]["domain_name"] == item["domain"],
            "domain or trial-count mismatch")
    tasks = {x["id"]: digest(x) for x in raw["tasks"]}
    require(len(tasks) == len(raw["tasks"]) and tasks, "invalid task roster")
    data, ids = {k: {} for k in tasks}, set()
    for s in raw["simulations"]:
        task, label, seed, ident = (s[k] for k in ("task_id", "trial", "seed", "id"))
        require(task in tasks and type(label) is int and label in INDICES, "unlisted task or trial")
        require(isinstance(ident, str) and ident and ident not in ids and label not in data[task], "duplicate attempt")
        require(seed is None or type(seed) is int, "invalid seed")
        reward = (s.get("reward_info") or {}).get("reward")
        term = s["termination_reason"]
        require(type(reward) in (float, int) and reward in (0, 1), "incomplete or nonbinary reward")
        require(term in TERMINATIONS, "unexpected termination")
        ids.add(ident)
        data[task][label] = {"reward": int(reward), "seed": seed, "termination": term}
    require(all(set(attempts) == set(INDICES) for attempts in data.values()), "incomplete attempts")
    require(info.get("seed") is None or type(info["seed"]) is int, "invalid base seed")
    return {
        **item, **source, "recorded_commit": info.get("git_commit"), "base_seed": info.get("seed"),
        "user_model": user["llm"], "agent_implementation": agent["implementation"],
        "agent_args_sha256": digest(agent.get("llm_args")), "user_config_sha256": digest(user),
        "environment_sha256": digest(info["environment_info"]), "max_steps": info["max_steps"],
        "max_errors": info["max_errors"], "tasks": tasks,
        "attempts": {k: [v[i] for i in INDICES] for k, v in data.items()},
    }


def score_pairs(a, b, pairs):
    return Fraction(sum(a[i] or b[j] for i, j in pairs), len(pairs))


def analyse_domain(first, second):
    for key in ("domain", "user_model", "tasks", "user_config_sha256", "environment_sha256", "max_steps", "max_errors"):
        require(first[key] == second[key], f"different release configurations: {key}")
    require(first["agent_implementation"] == second["agent_implementation"], "different agent wrappers")
    seeds = []
    for arm in (first, second):
        vectors = {tuple(v["seed"] for v in trials) for trials in arm["attempts"].values()}
        seeds.append(next(iter(vectors)) if len(vectors) == 1 else None)
    base = first["base_seed"]
    expected = None
    if type(base) is int:
        rng = random.Random(base)
        expected = tuple(rng.randint(0, 1000000) for _ in INDICES)
    verified = (expected is not None and base == second["base_seed"] and
                seeds[0] == expected == seeds[1] and len(set(expected)) == 4)
    distinct = [(i, j) for i in INDICES for j in INDICES if i != j]
    cross = [(i, j) for i in INDICES for j in INDICES]
    common = dict.fromkeys(PERMUTATIONS, Fraction(0))
    totals = Counter()
    counts = Counter()
    cases = []
    for task in sorted(first["tasks"]):
        a, b = ([v["reward"] for v in arm["attempts"][task]] for arm in (first, second))
        ac, bc = sum(a), sum(b)
        by_perm = {p: score_pairs(a, b, list(enumerate(p))) for p in PERMUTATIONS}
        lower, upper = Fraction(max(ac, bc), 4), Fraction(min(4, ac + bc), 4)
        require((min(by_perm.values()), max(by_perm.values())) == (lower, upper), "task bound verification")
        for p, s in by_perm.items():
            common[p] += s
        values = {"gpt_single": Fraction(ac, 4), "claude_single": Fraction(bc, 4),
                  "gpt_retry": score_pairs(a, a, distinct), "claude_retry": score_pairs(b, b, distinct),
                  "taskwise_lower": lower, "taskwise_upper": upper, "independent_16": score_pairs(a, b, cross),
                  "different_label_12": score_pairs(a, b, distinct), "same_label_4": by_perm[INDICES]}
        counts["variable_task_union"] += lower < upper
        counts["same_label_at_lower"] += values["same_label_4"] == lower
        counts["same_label_at_upper"] += values["same_label_4"] == upper
        totals.update(values)
        cases.append({"task": task, "gpt_success_count": ac, "claude_success_count": bc, **values})
    n = len(cases)
    mean = {k: v / n for k, v in totals.items()}
    common = {p: s / n for p, s in common.items()}
    mixed = [common[p] for p in DERANGEMENTS]
    require(sum(mixed) / 9 == mean["different_label_12"] and sum(common.values()) / 24 == mean["independent_16"],
            "permutation average inconsistency")
    mean.update(common_lower=min(common.values()), common_upper=max(common.values()),
                derangement_lower=min(mixed), derangement_upper=max(mixed))
    better = max(mean["gpt_retry"], mean["claude_retry"])
    compare = {k: v - better for k, v in mean.items() if k not in ("gpt_single", "claude_single", "gpt_retry", "claude_retry")}
    def signs(scores):
        return {"above": sum(s > better for s in scores), "equal": sum(s == better for s in scores),
                "below": sum(s < better for s in scores)}
    return {"task_count": n, "counts": counts, "means": mean, "stronger_repeat": better,
            "single_leaders": [k for k in ("gpt_single","claude_single") if mean[k] == max(mean["gpt_single"],mean["claude_single"])],
            "repeat_leaders": [k for k in ("gpt_retry","claude_retry") if mean[k] == better],
            "switch_minus_stronger_repeat": compare, "common_permutation_signs": signs(list(common.values())),
            "derangement_signs": signs(mixed), "seed_check": {"verified_release_convention": verified,
                 "base_seeds": [base, second["base_seed"]], "actual_vectors": seeds, "expected_first_vector": expected,
                 "same_seed_union": mean["same_label_4"] if verified else None,
                 "distinct_seed_union": mean["different_label_12"] if verified else None},
            "recorded_commits": [arm["recorded_commit"] for arm in (first, second)],
            "termination_counts": {arm["model"]: Counter(v["termination"] for trials in arm["attempts"].values() for v in trials)
                                   for arm in (first, second)},
            "common_scores": {"".join(map(str,p)): s for p,s in common.items()}, "tasks": cases}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["acquire", "analyse"])
    args = parser.parse_args()
    selection = read("selection.json")
    if args.action == "acquire":
        studies = []
        for item in selection["files"]:
            data, source = fetch(selection, item)
            studies.append(project(data, item, source, selection))
            del data
        write_new("projection.json", studies)
    else:
        studies = read("projection.json")
        require(len(studies) == len(selection["files"]), "source file count")
        for arm, item in zip(studies, selection["files"]):
            require(all(arm[k] == v for k, v in item.items()), "source roster changed")
        results = {domain: analyse_domain(*[arm for arm in studies if arm["domain"] == domain])
                   for domain in ("airline", "retail")}
        write_new("analysis.json", results)


if __name__ == "__main__":
    main()
