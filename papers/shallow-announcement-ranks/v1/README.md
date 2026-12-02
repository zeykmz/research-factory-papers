# How long can a depth-one public announcement keep changing a model?

For every one-atom, two-agent, depth-one public announcement on S5 models, eight local truth-table entries determine the exact uniform stabilization bound. Of 256 rules, 228 stabilize in at most three rounds and 28 admit arbitrarily long finite runs. A sharp path of at most 2H+1 worlds can preserve any specified source world's history through horizon H.

[Read the paper (PDF)](paper.pdf) · [Download the reproduction archive](reproduction.zip)

Public preprint edition `v1`. The research factory recorded an independent internal review of the exact manuscript. Journal submission and journal acceptance are separate decisions.

## Sources and supporting material

- [paper/v2/appendix.tex](paper/v2/appendix.tex)
- [paper/v2/main.tex](paper/v2/main.tex)
- [paper/v2/references.bib](paper/v2/references.bib)
- [study/method.md](study/method.md)
- [study/priority.md](study/priority.md)
- [study/review.md](study/review.md)
- [study/scope.md](study/scope.md)
- [submission/ai-disclosure.md](submission/ai-disclosure.md)
- [submission/checklist.md](submission/checklist.md)
- [submission/cover-letter.md](submission/cover-letter.md)
- [submission/cover-letter.pdf](submission/cover-letter.pdf)
- [submission/journal-fit.md](submission/journal-fit.md)

## Reproduce the computations

Extract the reproduction archive and run from its root with Python 3.11 or newer.

```text
python -B paper/v1/replay.py
python -B blind-projection-check/check.py blind/projection-packet.json
python -B blind-rule-check/check.py blind/rules-packet.json
python -B blind-rule-check/domain.py blind/rule-space.json
```

## Rights

Original proofs, synthetic data, code, results and rights-reviewed summaries for this preprint. Prior publications are attributed by citation and links. No additional open license is granted.

[File digests](SHA256SUMS) · [Edition manifest](release-manifest.json)
