# Extremal trees for the modulus of a subtree root

The star uniquely maximizes the largest subtree-root modulus for every odd order at least three. For sufficiently large orders of both parities, the unique second tree is the double star with two and n-4 leaves, and its deficit from the star is asymptotic to 2 log(n-1)/(n-1)^2.

[Read the paper (PDF)](paper.pdf) · [Download the reproduction archive](reproduction.zip)

Public preprint edition `v1`. The research factory recorded an independent internal review of the exact manuscript. Journal submission and journal acceptance are separate decisions.

## Sources and supporting material

- [paper/v2/appendix.tex](paper/v2/appendix.tex)
- [paper/v2/main.tex](paper/v2/main.tex)
- [paper/v2/references.bib](paper/v2/references.bib)
- [study/priority.md](study/priority.md)
- [study/proof.md](study/proof.md)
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
python -B review-small/radii.py blind/small-packet.json
python -B review-small/domain.py blind/small-domain.json
python -B review-shapes/independent.py blind/shape-inputs.json
```

## Rights

Original proofs, synthetic trees, computations and cleared summaries for this preprint. Cited third-party works remain with their rights holders. No additional open license is granted.

[File digests](SHA256SUMS) · [Edition manifest](release-manifest.json)
