# Reproduce the subtree-root calculations

From the project directory, or the root of the extracted scientific archive, run the following with Python 3.11 or later. The program only uses the standard library.

~~~text
python paper/v1/replay.py
~~~

It executes the 30 sets of exact rational estimates used in the small-order proof, the two independent integer disk tests on 297 and 56 cases, their four input mutations, and a separate input generator for the 297 unlabelled trees. It compares identities and exact outputs to the sealed values and returns a nonzero exit code on disagreement. The analytic estimates for the infinite tail and the eventual second extremizer appear in the manuscript. The paper gives no effective threshold for second place.

The project audit also contains a separate disk test based on Graeffe iteration for 355 residual polynomials, a standard-library Prüfer/Cayley coverage check, and the original failed optimization-mode test. They supplement the proof. The two independent reviewers gave blind partial derivations before seeing the manuscript proofs. Neither reviewer signed for a human expert.

To compile the English manuscript, use pdfLaTeX, BibTeX, and two more pdfLaTeX passes in the directory holding main.tex, appendix.tex, and references.bib. Run with shell escape disabled.
