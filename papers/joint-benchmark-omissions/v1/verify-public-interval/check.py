import json
import sys
from collections import Counter
from copy import deepcopy
from itertools import combinations
from math import comb
from pathlib import Path


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def expand(rows, dimension, count, label):
    require(isinstance(rows, list), f"{label}: expected histogram rows")
    coordinates = set()
    gaps = []
    for row in rows:
        require(isinstance(row, list) and len(row) == dimension + 1,
                f"{label}: invalid histogram row width")
        require(all(type(value) is int for value in row),
                f"{label}: histogram values must be integers")
        coordinate = tuple(row[:-1])
        require(row[-1] > 0, f"{label}: multiplicity must be positive")
        require(coordinate not in coordinates, f"{label}: duplicate coordinate")
        coordinates.add(coordinate)
        require(len(gaps) + row[-1] <= count, f"{label}: task count mismatch")
        gaps.extend([coordinate] * row[-1])
    require(len(gaps) == count, f"{label}: task count mismatch")
    return gaps


def subset_distributions(gaps, maximum):
    zero = (0,) * len(gaps[0])
    distributions = [Counter() for _ in range(maximum + 1)]
    distributions[0][zero] = 1
    for index, gap in enumerate(gaps, start=1):
        for size in range(min(index, maximum), 0, -1):
            for sums, multiplicity in distributions[size - 1].items():
                new_sums = tuple(old + change for old, change in zip(sums, gap))
                distributions[size][new_sums] += multiplicity
    for size, distribution in enumerate(distributions):
        require(sum(distribution.values()) == comb(len(gaps), size),
                f"subset total mismatch at size {size}")
    return distributions


def enumerate_tail(gaps, size):
    """Identify the exact weak event by enumerating possible labelled witnesses."""
    threshold = sum(gaps)
    order = sorted(gaps, reverse=True)
    if size == 0:
        return {(): 0} if threshold <= 0 else {}
    if sum(order[:size]) < threshold:
        return {}

    # Every other term of any candidate is bounded above by the largest size-1 gaps.
    # Ignoring the index being tested in this bound permits extra candidates only.
    cutoff = threshold - sum(order[:size - 1])
    candidates = [index for index, gap in enumerate(gaps) if gap >= cutoff]
    tail = {}
    for selected in combinations(candidates, size):
        removed_sum = sum(gaps[index] for index in selected)
        if removed_sum >= threshold:
            tail[selected] = removed_sum - threshold
    return tail


def solve(spec, margins):
    incumbent = spec["incumbent"]
    methods = set(spec["methods"])
    no_omission = spec["no_method_removed_label"]
    number_tasks = spec["task_count"]
    maximum = spec["maximum_omitted_tasks"]
    paired_omissions = spec["paired_method_omissions"]
    paired_rival = spec["paired_rival"]
    require(margins["task_count"] == number_tasks, "task count metadata mismatch")
    require(margins["incumbent"] == incumbent, "incumbent metadata mismatch")
    require(0 <= maximum < number_tasks, "invalid omission limit")
    require(incumbent in methods and no_omission not in methods, "invalid method labels")
    rivals = methods - {incumbent}
    require(len(paired_omissions) == len(set(paired_omissions)) == 2,
            "expected two distinct paired panel omissions")
    require(set(paired_omissions) <= rivals - {paired_rival} and paired_rival in rivals,
            "invalid paired omissions or rival")

    panels = margins["panel_rival_histograms"]
    require(set(panels) == rivals | {no_omission}, "incorrect panel coverage")
    checked_panels = {}
    results = {}
    audit = {"rivals": {}, "cases": {}}
    for panel, histograms in panels.items():
        require(set(histograms) == rivals - {panel}, f"{panel}: incorrect rival coverage")
        checked_panels[panel] = {}
        audit["rivals"][panel] = {}
        panel_statistics = {}
        for rival, rows in histograms.items():
            name = f"{panel}/{rival}"
            values = expand(rows, 1, number_tasks, name)
            gaps = [value[0] for value in values]
            bound = 2 * len(histograms)
            require(all(abs(gap) <= bound for gap in gaps), f"{name}: rank gap out of range")
            checked_panels[panel][rival] = Counter(gaps)
            total = sum(gaps)
            largest = sorted(gaps, reverse=True)[:maximum]
            distributions = subset_distributions(values, maximum)
            panel_statistics[rival] = []
            for size, distribution in enumerate(distributions):
                strict = sum(count for (removed,), count in distribution.items() if removed > total)
                tied = distribution[(total,)]
                tail = enumerate_tail(gaps, size)
                direct_strict = sum(delta > 0 for delta in tail.values())
                require((strict, tied) == (direct_strict, len(tail) - direct_strict),
                        f"{name}: labelled enumeration mismatch at size {size}")
                smallest_remaining_margin = total - sum(largest[:size])
                require(bool(tail) == (smallest_remaining_margin <= 0),
                        f"{name}: largest-gap bound mismatch at size {size}")
                panel_statistics[rival].append((smallest_remaining_margin, strict, tied))
            audit["rivals"][panel][rival] = {
                "total_gap": total,
                "largest_gaps": largest,
                "minimum_remaining_gaps": [row[0] for row in panel_statistics[rival]],
                "strict_counts": [row[1] for row in panel_statistics[rival]],
                "tie_counts": [row[2] for row in panel_statistics[rival]],
            }

        for size in range(maximum + 1):
            case = f"{panel}_{size}"
            possible = [rival for rival in histograms if panel_statistics[rival][size][0] <= 0]
            require(len(possible) <= 1, f"{case}: rival overlap is unidentified ({possible})")
            strict = sum(panel_statistics[rival][size][1] for rival in possible)
            tied = sum(panel_statistics[rival][size][2] for rival in possible)
            results[case] = [comb(number_tasks, size) - strict - tied, strict, tied]
            audit["cases"][case] = {"possible_rivals": possible}

    joint_key = "_".join(["joint", paired_rival, *paired_omissions])
    joints = expand(margins[joint_key], 2, number_tasks, joint_key)
    coordinates = list(zip(*joints))
    for panel, gaps in zip(paired_omissions, coordinates):
        require(Counter(gaps) == checked_panels[panel][paired_rival],
                f"{joint_key}: marginal mismatch for {panel}")
        active = audit["cases"][f"{panel}_{maximum}"]["possible_rivals"]
        require(set(active) <= {paired_rival}, f"{panel}: paired event uses another rival")

    thresholds = [sum(gaps) for gaps in coordinates]
    both, first_only, second_only, neither = 0, 0, 0, 0
    strict_sets = []
    for gaps in coordinates:
        strict_sets.append({subset for subset, delta in enumerate_tail(gaps, maximum).items()
                            if delta > 0})
    for (low, high), count in subset_distributions(joints, maximum)[maximum].items():
        if low > thresholds[0] and high > thresholds[1]:
            both += count
        elif low > thresholds[0]:
            first_only += count
        elif high > thresholds[1]:
            second_only += count
        else:
            neither += count

    first, second = strict_sets
    require((both, first_only, second_only) == (len(first & second), len(first - second),
                                                len(second - first)), "paired tail mismatch")
    require([len(first), len(second)] == [results[f"{panel}_{maximum}"][1]
                                        for panel in paired_omissions], "paired strict marginal mismatch")
    require(both + first_only + second_only + neither == comb(number_tasks, maximum),
            "paired partition mismatch")
    case = f"paired_{maximum}"
    results[case] = [both, both + first_only + second_only]
    audit["paired"] = {
        "panels_in_order": paired_omissions,
        "rival": paired_rival,
        "thresholds": thresholds,
        "first_only": first_only,
        "second_only": second_only,
        "both": both,
        "neither": neither,
        "marginal_projections_verified": True,
    }
    return results, audit


def negative_controls(spec, margins, results):
    size = spec["maximum_omitted_tasks"]
    first, second = spec["paired_method_omissions"]
    rival = spec["paired_rival"]
    first_case = f"{first}_{size}"
    paired_case = f"paired_{size}"
    total = comb(spec["task_count"], size)
    sole, strict, tied = results[first_case]
    changed = [sole, strict + tied, 0]
    require(changed != results[first_case], "threshold control did not change result")
    controls = [{"case": first_case, "mutation": "classify equality as a strict defeat",
                 "outcome": "rejected", "observed": changed}]
    separate_events = [0, strict + results[f"{second}_{size}"][1]]
    require(separate_events != results[paired_case] and separate_events[1] <= total,
            "disjointness control did not change result")
    controls.append({"case": paired_case, "mutation": "force the strict events to be disjoint",
                     "outcome": "rejected", "observed": separate_events})

    joint_key = "_".join(["joint", rival, first, second])
    swapped = deepcopy(margins)
    bins = Counter({(x, y): count for x, y, count in swapped[joint_key]})
    bins[(4, 4)] -= 1
    bins[(6, 6)] -= 1
    bins[(4, 6)] += 1
    bins[(6, 4)] += 1
    swapped[joint_key] = [[x, y, count] for (x, y), count in bins.items() if count]
    swapped_results, _ = solve(spec, swapped)
    require(swapped_results[paired_case] != results[paired_case],
            "marginal-preserving reassignment did not change overlap")
    require(all(value == results[case] for case, value in swapped_results.items() if case != paired_case),
            "marginal-preserving reassignment changed a panel result")
    controls.append({"case": paired_case,
                     "mutation": "switch (4,4) and (6,6) to (4,6) and (6,4), preserving marginals",
                     "outcome": "rejected", "observed": swapped_results[paired_case]})

    malformed = []
    broken = deepcopy(margins)
    broken["panel_rival_histograms"][first][rival][0][-1] += 1
    malformed.append((first_case, "increment a panel bin count", broken, "task count mismatch"))
    broken = deepcopy(margins)
    broken["panel_rival_histograms"][first][rival][0][-1] = 0
    malformed.append((first_case, "give a panel bin zero multiplicity", broken, "multiplicity must be positive"))
    broken = deepcopy(margins)
    broken["panel_rival_histograms"][first][rival][0][0] = True
    malformed.append((first_case, "give a panel bin a boolean coordinate", broken, "values must be integers"))
    broken = deepcopy(margins)
    broken[joint_key][0][0] += 1
    malformed.append((paired_case, "change a joint coordinate without updating panel marginals",
                      broken, "marginal mismatch"))
    broken = deepcopy(margins)
    original_bin = broken[joint_key][0]
    original_bin[-1] -= 1
    broken[joint_key].append([*original_bin[:-1], 1])
    malformed.append((paired_case, "split a joint bin into duplicate rows", broken, "duplicate coordinate"))
    broken = deepcopy(margins)
    first_panel = broken["panel_rival_histograms"][first]
    other = next(other for other in first_panel if other != rival)
    negatives = (spec["task_count"] - size) // 2
    first_panel[other] = [[-2, negatives], [2, spec["task_count"] - negatives]]
    malformed.append((first_case, "make a second rival capable of tying in one panel", broken,
                      "rival overlap is unidentified"))
    for case, mutation, broken, expected_error in malformed:
        try:
            solve(spec, broken)
        except ValueError as error:
            require(expected_error in str(error), f"{mutation}: unexpected rejection {error}")
            controls.append({"case": case, "mutation": mutation, "outcome": "rejected",
                             "observed": {"error": str(error)}})
        else:
            raise ValueError(f"{mutation}: malformed data accepted")
    return controls


def main():
    packet_path = Path(sys.argv[1]).resolve()
    packet = read_json(packet_path)
    project = packet_path.parent.parent
    spec, margins = [read_json(project / relative) for relative in packet["inputs"]]
    results, audit = solve(spec, margins)
    require(set(results) == set(packet["domain"]) and len(results) == len(packet["domain"]),
            "computed cases do not match the packet domain")
    controls = negative_controls(spec, margins, results)
    report = {"results": results, "negative_controls": controls}
    if sys.argv[2:] == ["--audit"]:
        report["audit"] = audit
    else:
        require(len(sys.argv) == 2, "expected packet path with optional --audit")
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
