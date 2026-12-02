# Does the apparent advantage survive the same schedule or one omitted task?

These two checks were added after observing the frozen analysis. Each calculation starts from `projection.json`. The primary results compare the mixed policy against the best *uniform* same-agent retry. A claim about every common fixed schedule requires a competitor that gets that schedule as well. A claim about dependence on any one particular task can be checked by dropping the task and recomputing the entire comparison.

## Identical schedules

`matched_schedule.py` computes the mixed union and both homogeneous unions on each of the nine shared distinct-seed permutations, using the larger homogeneous score for the comparison. The 18 exact rows in `matched-schedule.txt` give the domain, the mapping of indices 0,1,2,3 in order, the mixed score, the better homogeneous score and the difference. For example, the mapping 1230 pairs 0 with 1, 1 with 2, 2 with 3, and 3 with 0. In airline both policies attain 133/200 for that mapping. Across all nine, eight favor mixing and one ties. The advantage ranges from 0 to 7/200. In retail all nine favor mixing, with a range of 1/456 to 7/152.

## One omitted task

`delete_one.py` removes one complete task at a time. It recomputes both homogeneous policies and the mixed policy on the remaining 49 airline or 113 retail tasks, with uniform task weights. For each omitted task it retains the difference under uniform distinct-seed draws, the smallest difference across common permutations against the better uniform homogeneous policy, and the smallest difference using identical distinct-seed schedules for each policy. The calculations use exact fractions. The minima and maxima below are over the choice of omitted task.

| Switching advantage after one omission | Airline range | Airline positive / zero / negative | Retail range | Retail positive / zero / negative |
|---|---|---|---|---|
| Uniform distinct-seed draws for both policies | 5/588 to 5/196 | 50 / 0 / 0 | 13/1356 to 29/1356 | 114 / 0 / 0 |
| Worst common permutation against uniform self-retry | −5/588 to 5/588 | 42 / 0 / 8 | −1/452 to 13/1356 | 111 / 1 / 2 |
| Worst identical derangement for the competing policies | −1/98 to 1/98 | 10 / 32 / 8 | −3/452 to 3/452 | 103 / 6 / 5 |

For airline, dropping task 17 attains the lower endpoint for all three rows. For retail, dropping task 33 does the same. The positive average under the uniform distinct-seed rule survives every single-task deletion in both domains. The stronger result about the worst schedule depends on individual tasks. These are exact perturbations of a fixed file population. They provide no sampling interval for new tasks or future model runs.

```text
python -I -B matched_schedule.py
python -I -B delete_one.py
```

Compare the first stdout with `matched-schedule.txt` and the second as JSON with `delete-one.json`. The latter contains every omitted task and its three re-estimated margins.
