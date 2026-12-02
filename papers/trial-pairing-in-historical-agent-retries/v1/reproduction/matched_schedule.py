"""Post-design stress test. Give mixed and homogeneous retries the same distinct-seed schedule."""
from fractions import Fraction
from itertools import permutations
import json
from pathlib import Path


def score(first, second, schedule):
    successful = sum(rows[index]["reward"] or second[task][other]["reward"]
                     for task, rows in first.items() for index, other in enumerate(schedule))
    return Fraction(successful, 4 * len(first))


if __name__ == "__main__":
    records = json.loads(Path(__file__).with_name("projection.json").read_bytes())
    for domain in ("airline", "retail"):
        gpt, claude = [item["attempts"] for item in records if item["domain"] == domain]
        for schedule in permutations(range(4)):
            if all(index != other for index, other in enumerate(schedule)):
                homogeneous = max(score(gpt, gpt, schedule), score(claude, claude, schedule))
                assert score(gpt, gpt, schedule) == score(gpt, gpt, tuple(schedule.index(i) for i in range(4)))
                mixed = score(gpt, claude, schedule)
                print(domain, "".join(map(str, schedule)), mixed, homogeneous, mixed - homogeneous)
