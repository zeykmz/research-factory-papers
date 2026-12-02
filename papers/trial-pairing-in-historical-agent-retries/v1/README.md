# Should the Second Attempt Use a Different Agent? Trial Pairing in the Original tau2-Bench Results

In two historical interactive benchmark domains, uniform distinct-seed mixed retries improve finite-panel coverage over the stronger uniform same-agent retry by about 1.83 percentage points. One fixed, schedule-matched airline comparison ties. The pairing assumptions, task weighting and absence of deployment evidence are explicit.

[Read the paper (PDF)](paper.pdf) · [Download the reproduction archive](reproduction.zip)

Public preprint edition `v1`. The research factory recorded an independent internal review of the exact manuscript. Journal submission and journal acceptance are separate decisions.

## Sources and supporting material

- [method.md](method.md)
- [novelty.md](novelty.md)
- [paper/v1/appendix.tex](paper/v1/appendix.tex)
- [paper/v1/main.tex](paper/v1/main.tex)
- [paper/v1/references.bib](paper/v1/references.bib)
- [review.md](review.md)
- [scope.md](scope.md)
- [submission/ai-disclosure.md](submission/ai-disclosure.md)
- [submission/checklist.md](submission/checklist.md)
- [submission/cover-letter.md](submission/cover-letter.md)
- [submission/cover-letter.pdf](submission/cover-letter.pdf)
- [submission/journal-fit.md](submission/journal-fit.md)

## Reproduce the computations

Extract the reproduction archive and run from its root with Python 3.11 or newer.

```text
python -B reproduction/replay.py
python -B check-independent.py
python -B independent/recompute.py blind/packet.json --controls
```

## Rights

Each included file has a recorded distribution basis for this preprint and supplement. Sierra Research terms are retained for upstream factual projections. No new open license is granted here. No human authorship or conference submission is asserted.

[File digests](SHA256SUMS) · [Edition manifest](release-manifest.json)
