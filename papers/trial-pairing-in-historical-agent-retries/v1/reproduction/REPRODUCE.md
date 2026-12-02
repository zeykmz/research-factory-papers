# Reproduce the two-attempt comparison

Extract the ZIP to a writable directory and run the following command there with Python 3.11 or later. It uses only the Python standard library.

```text
python -I -B replay.py
```

The command verifies the manifest and projection schema, copies the minimum necessary inputs to a temporary subdirectory, runs the primary analysis, and compares its complete output to the frozen analysis. It repeats the matched-schedule and single-task omission calculations and checks both full outputs. All three calculations run offline. The program prints domain sizes and exact margins. Temporary files are removed when the check finishes.

The historical sample consists of 50 airline and 114 retail tasks with four recorded trials per task for each of two agents. The union event gives one success when either attempt earns the benchmark's final binary reward. The main comparator is the more successful same-agent two-attempt policy under uniform draws without replacement in that domain. In the matched-schedule stress test, each of the policies receives the same fixed distinct-seed schedule. See `DESIGN.md` for the rules, `RESULTS.md` for the primary results and `ATTACK-PRIMARY.md` for the two post-design checks.

The package ships frozen facts for offline use. To inspect or refresh the public source projection, use a separate directory containing only `selection.json`, `finite_retry.py` and `acquire_git_blobs.py`. Run `python -I -B acquire_git_blobs.py` there with GitHub CLI available. This optional step uses the network, checks four Git blob identities and writes a new projection. Its retrieval timestamps reflect the new read. The supplied projection preserves the original observations and their acquisition times.

The fixed repository's results README identifies these as the archived June 2025 paper runs. The archived task definitions precede later fixes. The upstream maintainers report differences from current base tasks for 29 airline and 114 retail tasks. The archived records describe the original paper experiment. [Official historical results note](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/data/tau2/results/final/README.md)
