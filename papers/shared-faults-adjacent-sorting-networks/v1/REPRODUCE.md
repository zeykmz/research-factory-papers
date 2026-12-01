# Reproduce the shared-fault experiments

Extract the complete public download into one directory. From that directory run these commands with Python 3.11 or later. They use the standard library and synthetic inputs. Each command exits with status zero after all its checks pass.

```text
python -B reproduce.py --require-validator
python -B editorial/adversary_check.py
python -B validator/attack_check.py
```

The first command recomputes the author-side results, compares the frozen fixtures to their expected answers, then runs the separately written validator in a fresh temporary directory with only its question and raw inputs. It checks both its output and the effect of four input perturbations. The second command checks whether each queried bit remains pivotal for every chronological order of the distinct leaves in every ordered five-leaf formula. It also checks the number of positive answers on the adversary's rejecting trajectory.

| Program | Domain and comparison |
| --- | --- |
| `scout_formula.py` | 645 formulas through four leaves, 3,950 live masks and 101,364 permutations. Boolean formula values are compared with sorting success. |
| `reduction_check.py` | 71 nonempty graphs on two through four labeled vertices, 15,752 original masks and 1,349 destructive masks decoded. For the guard test the sole surviving gate in each private run is varied. |
| `frontier_check.py` | The twelve named instances and 600 seeded schedules. The latter use complete binary evaluation over 19,832 label masks. |
| `frontier.py` | 206 gap words, 26,452 word/pattern pairs, two weight profiles, 52,904 comparisons and eleven additional cases. Every returned finite witness is physically replayed. The positional oracle is also applied to all 206 gap words. |
| `scout_width.py` | 53 ordered distinct-leaf formulas through three leaves and the eight masks of the three-wire sorting control. |
| `validator/independent.py` | All permutations and failed-label masks of the twelve named schedules, and four deliberate mutations. The minimum price and minimum number of labels are optimized separately. |
| `editorial/adversary_check.py` | 224 ordered AND/OR trees, 120 bit orders per tree and 134,400 pivotal queries. |

The third command replays the proof auditor’s disclosed complete-graph decoder, three-wire path example and sharpness example.

The four original author programs are checked against `author-runs.json`, which contains the source and input hashes and the expected outputs. The independent checker is bound to its question, inputs and expected results by `validator/run/receipt.json`; its complete data output is `validator/run/stdout.json`. These files hold scientific inputs and results. See [review scope](REVIEW.md) and [proof audit](PROOF-AUDIT.md) for the distinction between the original blind exercise, the subsequent proof audit, and today's reproducible computations.

## Positional comparison in the public edition

The archived article cites an earlier positional algorithm whose proof is reproduced in its appendix. The public supplement supplies a fresh small-domain implementation, `positional_oracle.py`, in place of the earlier program used for that comparison. It branches on keeping or omitting each gate and keeps the cheapest history for every resulting permutation. Lemma 2.1 permits the descending starting order. Each state determines every later comparison, so retaining a cheapest prefix preserves an optimum. The final minimum is over unsorted permutations. This oracle can use factorial space and serves as a finite check. The polynomial positional algorithm is proved separately in the article.

The original shared-label frontier routine and its test domains are preserved in `frontier.py`. Only the self-test's positional comparator, import and output label changed for this release. The public driver verifies that oracle's hash. The independent blind checker, fixtures, author-run receipt and editorial adversary program retain their reviewed bytes.

To rebuild the article, run the following commands from `paper/v1` with TeX Live including pdfLaTeX, Latin Modern and BibTeX. A changed TeX distribution or creation timestamp may change PDF bytes. The distributed manuscript is the eleven-page PDF with SHA-256 `a5cf7ab1c2bd0a83778298e4765481943fa65943e06a18714a184dd5677837d4`.

```text
pdflatex -no-shell-escape main.tex
bibtex main
pdflatex -no-shell-escape main.tex
pdflatex -no-shell-escape main.tex
```
