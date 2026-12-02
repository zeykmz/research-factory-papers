"""Verify the immutable release facts and execute all three analyses offline."""
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent
FILES = {
    "Sierra-LICENSE.txt", "selection.json", "projection.json", "finite_retry.py", "acquire_git_blobs.py",
    "analysis.json", "matched_schedule.py", "matched-schedule.txt", "delete_one.py", "delete-one.json",
    "DESIGN.md", "RESULTS.md", "ATTACK-PRIMARY.md", "REPRODUCE.md", "RIGHTS.md", "replay.py",
}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def validate_payload():
    checks = {}
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
        checksum, name = line.split("  ", 1)
        require(name in FILES and name not in checks, "unexpected or duplicate manifest member")
        checks[name] = checksum
    require(checks.keys() == FILES, "manifest missing a required file")
    for name, checksum in checks.items():
        require(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == checksum, f"changed member {name}")
    data = json.loads((ROOT / "projection.json").read_bytes())
    selection = json.loads((ROOT / "selection.json").read_bytes())
    fields = set("agent_args_sha256 agent_implementation attempts base_seed blob domain environment_sha256 file "
                 "max_errors max_steps model recorded_commit retrieved_utc sha256 size tasks url "
                 "user_config_sha256 user_model".split())
    require(len(data) == len(selection["files"]) == 4, "arm count")
    counts = Counter()
    for arm, fixed in zip(data, selection["files"]):
        require(set(arm) == fields and all(arm[k] == v for k, v in fixed.items()), "unexpected metadata")
        require(arm["url"] == f"https://api.github.com/repos/{selection['repository']}/git/blobs/{arm['blob']}",
                "source URL")
        for k in ("agent_args_sha256", "environment_sha256", "user_config_sha256", "sha256"):
            require(re.fullmatch("[a-f0-9]{64}", arm[k]), "invalid metadata digest")
        require(arm["attempts"].keys() == arm["tasks"].keys(), "unmatched task")
        for task, trials in arm["attempts"].items():
            require(re.fullmatch("[0-9]+", task) and re.fullmatch("[a-f0-9]{64}", arm["tasks"][task]), "task identity")
            require(len(trials) == 4, "trial count")
            for trial in trials:
                require(set(trial) == {"seed", "reward", "termination"} and type(trial["seed"]) is int
                        and type(trial["reward"]) is int and trial["reward"] in (0, 1)
                        and trial["termination"] == "user_stop", "unexpected observation")
            counts[arm["domain"]] += len(trials)
    require(counts == {"airline": 400, "retail": 912}, "attempt totals")
    return counts


def run():
    counts = validate_payload()
    with tempfile.TemporaryDirectory(prefix="offline-replay-", dir=ROOT) as temporary:
        work = Path(temporary).resolve()
        require(work.parent == ROOT, "unexpected scratch directory")
        for name in ("finite_retry.py", "selection.json", "projection.json", "matched_schedule.py", "delete_one.py"):
            shutil.copyfile(ROOT / name, work / name)
        command = [sys.executable, "-I", "-B"]
        subprocess.run([*command, "finite_retry.py", "analyse"], cwd=work, check=True)
        derived = json.loads((work / "analysis.json").read_bytes())
        require(derived == json.loads((ROOT / "analysis.json").read_bytes()), "primary output")
        schedules = subprocess.check_output([*command, "matched_schedule.py"], cwd=work).decode().splitlines()
        require(schedules == (ROOT / "matched-schedule.txt").read_text(encoding="ascii").splitlines(), "matched schedules")
        omissions = json.loads(subprocess.check_output([*command, "delete_one.py"], cwd=work))
        require(omissions == json.loads((ROOT / "delete-one.json").read_bytes()), "omission output")
    for domain, result in derived.items():
        margin = Fraction(result["means"]["different_label_12"]) - Fraction(result["stronger_repeat"])
        print(f"{domain} tasks={result['task_count']} attempts={counts[domain]} distinct-seed margin={margin}")
    print(f"Replayed primary analysis, {len(schedules)} matched schedules and "
          f"{sum(x['task_count'] for x in derived.values())} task omissions.")


if __name__ == "__main__":
    run()
