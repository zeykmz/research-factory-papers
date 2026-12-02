# When benchmark tasks and comparison methods are omitted together

An exact audit of an archived time-series benchmark finds 983 rank reversals across 37,264,920 simultaneous task-and-method omissions, even though either omission budget alone preserves the winner. The analysis verifies the integer denominators behind the ranks and classifies the complexity of the corresponding strict Borda decision by total deletions.

[Read the paper (PDF)](paper.pdf) · [Download the reproduction archive](reproduction.zip)

Public preprint edition `v1`. The research factory recorded an independent internal review of the exact manuscript. Journal submission and journal acceptance are separate decisions.

## Sources and supporting material

- [paper/release-v1/appendix.tex](paper/release-v1/appendix.tex)
- [paper/release-v1/main.tex](paper/release-v1/main.tex)
- [paper/release-v1/references.bib](paper/release-v1/references.bib)
- [public-release/METHOD-EVIDENCE.md](public-release/METHOD-EVIDENCE.md)
- [public-release/PRIOR-WORK.md](public-release/PRIOR-WORK.md)
- [public-release/REVIEW-SUMMARY.md](public-release/REVIEW-SUMMARY.md)
- [public-release/SCOPE.md](public-release/SCOPE.md)
- [submission/ai-disclosure.md](submission/ai-disclosure.md)
- [submission/checklist.md](submission/checklist.md)
- [submission/cover-letter.md](submission/cover-letter.md)
- [submission/cover-letter.pdf](submission/cover-letter.pdf)
- [submission/journal-fit.md](submission/journal-fit.md)

## Reproduce the computations

Extract the reproduction archive and run from its root with Python 3.11 or newer.

```text
python -B reproduction/public.py
python -B verify-public-strict/check.py falsification/ballot-packet.json
python -B verify-public-interval/check.py verification/anonymous-packet.json
python -B verify-public-interval/domain.py verification/anonymous-domain.json
```

## Rights

The individually listed original materials are cleared for this preprint. No additional open license is granted. Archived third-party scores and the complete labelled rank matrix are excluded. Source links and hashes support a separate original-input reconstruction.

[File digests](SHA256SUMS) · [Edition manifest](release-manifest.json)
