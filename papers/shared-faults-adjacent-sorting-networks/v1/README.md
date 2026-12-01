# Shared faults in adjacent sorting networks: Formula realization, wire complexity, and the cost of failure

A component may disable two comparisons in one adjacent sorting network. Computing the minimum destructive fault cost changes from polynomial at one use to APX-complete at two, even with unit prices. For a read-once monotone formula, the exact width of a single-token realization is two plus the number of conjunctions.

[Read the paper (PDF)](paper.pdf) · [Download the reproduction archive](reproduction.zip)

Public preprint edition `v1`. The research factory recorded an independent internal review of the exact manuscript. Journal submission and journal acceptance are separate decisions.

## Sources and supporting material

- [PRIORITY.md](PRIORITY.md)
- [PROOF-AUDIT.md](PROOF-AUDIT.md)
- [RESULTS.md](RESULTS.md)
- [REVIEW.md](REVIEW.md)
- [paper/v1/appendix.tex](paper/v1/appendix.tex)
- [paper/v1/main.tex](paper/v1/main.tex)
- [paper/v1/references.bib](paper/v1/references.bib)
- [submission/ai-disclosure.md](submission/ai-disclosure.md)
- [submission/checklist.md](submission/checklist.md)
- [submission/cover-letter.md](submission/cover-letter.md)
- [submission/cover-letter.pdf](submission/cover-letter.pdf)
- [submission/journal-fit.md](submission/journal-fit.md)
- [submission/metadata.md](submission/metadata.md)

## Reproduce the computations

Extract the reproduction archive and run from its root with Python 3.11 or newer.

```text
python -B reproduce.py --require-validator
python -B editorial/adversary_check.py
python -B validator/attack_check.py
```

## Rights

The listed project-authored materials are authorized for this public preprint. No separate open license has been granted. Applicable law and GitHub terms govern use. Bibliographic references identify external works; those works are available from their respective publishers or authors.

[File digests](SHA256SUMS) · [Edition manifest](release-manifest.json)
