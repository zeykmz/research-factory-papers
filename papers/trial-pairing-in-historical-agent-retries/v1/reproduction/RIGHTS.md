# Source, transformations and file rights

Sierra Research published the tau2-bench repository. Its pinned root license names Sierra Research, gives 2025 as the copyright year, and grants the MIT license for the software and associated documentation subject to preserving its notice. The exact upstream license is included as `Sierra-LICENSE.txt`, Git blob `f0323a32227c1327820da33d2fb9d3338a27ac84`. The results directory identifies the four original paper trajectories as historical records. Inspection of the pinned tree found no separate license under the result path. The project does not claim an express blanket license for all model-generated conversations or underlying third-party content. [Official license](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/LICENSE) · [Official results note](https://github.com/sierra-research/tau2-bench/blob/eb922f20204e3ed2e639699c87c6844f294d48e2/data/tau2/results/final/README.md)

The source-derived entries are factual measurements and identifiers in a new projection, accompanied by attribution and the full upstream notice. Each arm retains the model, user model, agent wrapper, domain, run limits, base seed, source and recorded commit identifiers, source length, retrieval time, and integrity hashes. Each task has a benchmark task ID, a task-definition hash and four ordered observations. Each observation consists of a binary reward, integer configured seed and public termination category. Trial labels are the ordered indices 0 through 3. Fingerprints replace task definitions, environment settings and user/agent configurations. The ZIP includes no trajectories, dialogue, provider response bodies, prompts, task text, tool descriptions, personal records or API credentials.

| Member | Origin and basis for the proposed public copy |
|---|---|
| Sierra-LICENSE.txt | Verbatim upstream permission and copyright notice. |
| selection.json | Project selection rule expressed through upstream file paths, object identities, domains and byte counts. |
| projection.json | Factual observations derived from the four selected Sierra files as described above. |
| finite_retry.py | Project-authored input validation and exact finite-panel calculations. |
| acquire_git_blobs.py | Project-authored optional read-only acquisition code. |
| analysis.json | Project calculations over the factual projection, including per-task fractions and permutation scores. |
| matched_schedule.py | Project-authored matched-schedule calculation. |
| matched-schedule.txt | Numeric output of that calculation, with domain and schedule labels. |
| delete_one.py | Project-authored single-task omission calculation. |
| delete-one.json | Calculated margins indexed by benchmark task ID. |
| DESIGN.md | Project-authored study protocol with links to the upstream repository. |
| RESULTS.md | Project-authored descriptive report on these finite files. |
| ATTACK-PRIMARY.md | Project-authored account of the two post-design stress tests. |
| REPRODUCE.md | Project-authored offline instructions and provenance. |
| replay.py | Project-authored offline verification entry point. |
| RIGHTS.md | Project-authored account of sources and limited redistribution scope. |
| SHA256SUMS.txt | Generated checksums of all other members. |

This assessment supports a file-reviewed public copy of this specific supplement under the operator's authorization for the named research-papers repository. The upstream notice travels with the factual projection. The project adds no license grant for its own scripts or writing in this edition. Separate approval and rights review apply to broader releases, additional files and external submission.
