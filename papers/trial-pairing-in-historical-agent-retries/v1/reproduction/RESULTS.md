# What the four released files establish

In airline, trying both agents on distinct, uniformly sampled configured seeds attains 409/600, versus 199/300 for repeating GPT-4.1. In retail the corresponding scores are 1231/1368 and 67/76 for repeating Claude 3.7. The differences are 1.83 percentage points in each domain after rounding. This is an exact calculation for the released attempts and the specified sampling law. A caller's access to a success signal, retry latency, and behavior on future conversations were outside the data.

| Fraction of tasks solved at least once under each rule | Airline, 50 tasks | Retail, 114 tasks |
|---|---:|---:|
| Repeat GPT-4.1, two distinct trials | 199/300 | 575/684 |
| Repeat Claude 3.7, two distinct trials | 59/100 | 67/76 |
| Mixed, as labelled under the same configured seed | 139/200 | 17/19 |
| Mixed, independent draws from four trial labels each | 137/200 | 1639/1824 |
| Mixed, draws from 12 ordered distinct-seed cells | 409/600 | 1231/1368 |
| Mixed, extrema over all 24 common permutations | 133/200 to 7/10 | 135/152 to 415/456 |
| Mixed, extrema over nine common derangements | 133/200 to 139/200 | 407/456 to 415/456 |
| Mixed, extrema when each task can have its own permutation | 33/50 to 141/200 | 199/228 to 35/38 |

Relative to the better uniform homogeneous retry, every common permutation has a positive margin, as do all nine common derangements. The smallest common margins are 1/600 for airline and 1/152 for retail. Allowing task-specific permutations lowers the respective minimum margins to −1/300 and −1/114. The trial-specific rows supply information lost in the success-count margins. Eight airline tasks and 21 retail tasks have more than one attainable union count under taskwise permutation. No realized common schedule reversed the comparison with the specified uniform baseline.

## Same scheduling rule for both policies

After reading the primary result I checked an alternative operational comparison with the *same* globally fixed distinct-seed schedule for each candidate policy. For every derangement p, compare the mixed score with the larger of GPT/GPT and Claude/Claude under that same p. A same-agent deterministic schedule can score differently from a uniform homogeneous retry. In airline the result is eight wins and one tie for the mixed pair. The tied schedule maps trial indices (0,1,2,3) to (1,2,3,0). The nine margins range from 0 to 7/200. In retail all nine margins are positive and span 1/456 to 7/152. Reversing the order of agents permutes the set of schedules by inversion and leaves the range across all nine unchanged. The airline tie precludes a blanket assertion of strict dominance for matched scheduling rules. This stress test was introduced after the planned analysis.

## Acquisition, provenance and scope

The file selection and mathematical analysis were written before real reward access. The design SHA-256 was `89cee04b8286b52e00a4d68030c48c2a4d636195d7feb82da8735c0e12e16b06`, selection SHA-256 was `0eb84a0250e27b940ffc998980715647acc9cd8484b31dbfdbfafc7d50364cb2`, and primary script SHA-256 was `0cc9c524b77d663969c24a6cd0a013e1d48a1f3c0108f97faa3a814f006e1b1e`. A synthetic check exercised all 256 ordered pairs of binary four-trial outcome vectors. It preceded the real analysis.

The initial static source connection closed unexpectedly. Later attempts encountered incomplete chunked transfers, an inconsistent partial response and a cancelled HTTP stream. The successful fallback used bounded GitHub CLI requests to the same fixed Git blobs, with response bytes held in memory and checked against both length and Git blob identity. All four passed. `projection.json` contains selected fields and task-definition hashes. Its SHA-256 is `03e3ec4b10c9e4ad8bd96d061a9f64f693adfb057957a3b2d88087dd2f9831ed`. No dialog text was saved. `analysis.json` has SHA-256 `f839cfe8601d596d76a09f20b6ed77401cbf3f331b45cb281f34f0463b6adb01`. Its case-level results permit rechecking the extrema.

There are 1,312 unique-within-file attempt records, four labels per model and task, all with a final binary reward and user_stop termination. The two model files within each domain agree on their task IDs, task-definition hashes, environment and user configurations, simulation budget and wrapper. All four file headers declare base seed 300 and execution commit `c30d59aaa71c65f9b9eb6a8f8636b48945028fcf`. The public repository's commit endpoint returned HTTP 422 for that commit. The seed values directly recorded for labels 0–3 are (626729, 373753, 361454, 1567) for every task and agent. That vector matches generation by the published v0.1.0 runner. The released code assigns the configured seed to agent/user model arguments. Its LiteLLM configuration allows dropping unsupported parameters. These checks support shared *configured* seeds. They leave provider execution randomness and the exact recorded build unresolved. [Release runner](https://github.com/sierra-research/tau2-bench/blob/37199f36924c8896f5e048360691f8476cd89ba1/src/tau2/run.py) · [LLM wrapper](https://github.com/sierra-research/tau2-bench/blob/37199f36924c8896f5e048360691f8476cd89ba1/src/tau2/utils/llm_utils.py)

To replay in a fresh study directory, copy the two metadata and code inputs `selection.json` and `finite_retry.py` plus `acquire_git_blobs.py` and `matched_schedule.py`. Run the commands below. If `projection.json` is already present, skip the first command. Generated files require fresh output names or a fresh directory; the archive copies should be preserved. Acquisition timestamps change on a new read.

```text
python -I -B acquire_git_blobs.py
python -I -B finite_retry.py analyse
python -I -B matched_schedule.py
```
