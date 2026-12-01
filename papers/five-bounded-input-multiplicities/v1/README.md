# Threshold networks with five bounded input multiplicities

With four input labels allowed two contacts each and a fifth allowed one, acyclic positive-contact networks and chronological single-token programs realize different threshold levels. A five-input order criterion, a path argument and replayable finite certificates establish the distinction. The scalar price identity follows from Markov's classical results.

[Read the paper (PDF)](paper.pdf) · [Download the reproduction archive](reproduction.zip)

Public preprint edition `v1`. The research factory recorded an independent internal review of the exact manuscript. Journal submission and journal acceptance are separate decisions.

## Sources and supporting material

- [paper/v2/REPRODUCE.md](paper/v2/REPRODUCE.md)
- [paper/v2/appendix.tex](paper/v2/appendix.tex)
- [paper/v2/main.tex](paper/v2/main.tex)
- [paper/v2/references.bib](paper/v2/references.bib)
- [public-release/COMPUTATIONS.md](public-release/COMPUTATIONS.md)
- [public-release/INDEPENDENT-CHECKS.md](public-release/INDEPENDENT-CHECKS.md)
- [public-release/MANUSCRIPT-REVIEW.md](public-release/MANUSCRIPT-REVIEW.md)
- [public-release/PRIORITY.md](public-release/PRIORITY.md)
- [public-release/SCOPE.md](public-release/SCOPE.md)
- [submission/ai-disclosure.md](submission/ai-disclosure.md)
- [submission/checklist.md](submission/checklist.md)
- [submission/cover-letter.md](submission/cover-letter.md)
- [submission/cover-letter.pdf](submission/cover-letter.pdf)
- [submission/journal-fit.md](submission/journal-fit.md)

## Reproduce the computations

Extract the reproduction archive and run from its root with Python 3.11 or newer.

```text
python -B public-release/reproduce.py --registered-separately
python -B verify-chron-current/check_packet.py blind/reversal-packet.json
python -B verify-chron-current/domain.py blind/reversal-domain.json
python -B verify-static-current/check.py blind/static-packet.json
python -B verify-static-current/domain.py blind/static-spec.json
```

## Rights

The listed original materials are authorized for this public preprint. No separate open license has been granted. Applicable law and GitHub terms govern reuse. Bibliographic references identify works available from their authors or publishers.

[File digests](SHA256SUMS) · [Edition manifest](release-manifest.json)
