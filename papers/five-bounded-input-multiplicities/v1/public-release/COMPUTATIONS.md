# Reproducing the threshold calculations

From the extracted archive root, run the following command with Python 3.11 or newer. It checks the results using the standard library and writes the reconstructed proof container to a temporary directory.

```text
python -I -B public-release/reproduce.py
```

The command checks all 485 contradiction certificates, reconstructs both independent blind searches and both input domains, compares the complete keyed results with the disclosed predictions, and reruns the physical and structural controls. The four independent commands also appear separately in the generated replay instructions. In that sequence the driver receives `--registered-separately` and compares the archived findings with the reference. The builder runs the four registered commands in the newly extracted archive and checks their JSON against the archived output.

## Finite obstruction

Each line of [the proof data](order-exclusions.txt) is a JSON array containing a nine-character contact order, an excluded threshold, and an ordered list of integer clauses. The last clause is empty. The file contains 11,319,141 bytes in ASCII with LF line endings. Its SHA-256 is `64fef542b6e384d1126036175b10f59148006d41996943732fbf6b543104ba72`. The driver verifies those bytes before temporarily compressing them for the original checker. Recompression does not change any order, clause or literal.

For each order the checker regenerates the boundary-level formula. To accept a new clause it assumes the negation of all its literals and requires unit propagation to produce a contradiction. It checks the complete sequence and its terminal empty clause. Independently placing the singleton and partitioning the eight remaining positions into pairs supplies 945 normalized orders, paired into 485 reversal orbits. Every orbit occurs exactly once in the proof. Across 244,512 steps, the proof excludes threshold three on 192 orbits and threshold four on 293. Counting which orders support each threshold individually requires a separate search. [Checker](../lift-upper/upper_certificate.py) · [Proof corruption tests](../lift-upper/negative_controls.py) · [Individual feasible-order lists](../lift-upper/feasible-orders.json)

## Construction and controls

The base network has nine positive contacts and 18 free directed wires. Five transfer modules respond at outside thresholds one, one, one, two and three. Expanding each module as a directed graph yields the physical counts and acceptance tables. Removing each module in turn, or lowering the final module's threshold, changes a truth-table entry. Deleting subsets of the original 18 wires gives 262,144 subgraphs. Exactly one realizes threshold three, none realizes threshold four, and 225 realize threshold five. These counts concern the specified base graph. [Base graph](../capacity/dag-witness.json) · [Module interfaces](../lift/lower-gates.json) · [Physical checks and six mutations](../lift/check/results.json)

The chronological compactor replays 20 physical schedules on all 32 inputs apiece, with final widths of nine or ten gaps. A separate test constructs the two positive capacity witnesses directly. Removing the free gate from the all-two witness loses masks 13, 21, 25, 28 and 29. The pre-disclosure small-chain controls compare 182 word/threshold pairs and 36,228 assignment-specific schedule runs. [Physical schedules](../review-caps/physical.json) · [Width compiler](../capacity/compact_width.py) · [Concrete schedule checks](../verify-chron-current/disclosure_checks.py)

The independent physical expansion tests 32,736 assignments over sizes five through fourteen. At six labels the single outside label occurs three times. A separate base-graph checker physically removes the singleton edge and finds six lost masks. [Independent expansion](../lift/check/check.py) · [Base-graph checker](../static-review/only/check_contacts.py)

## Additional programs

The archive includes the original chronological word enumerator and its printed output, a three-gap subclass search, the staircase price calculation, and solver-assisted programs for checking the static census. To repeat the optional Glucose3 census in an environment with `python-sat`, run `python -B lift-upper/compare_census.py lift-upper/feasible-orders.json`. The direct path-and-cut encoding uses CaDiCaL through the same optional package. The discovery search uses Z3 through `z3-solver`. These packages are only needed to repeat those separate searches or regenerate learned clauses. [Chronological enumeration](../capacity/protected_search.py) · [Glucose3 census](../lift-upper/compare_census.py) · [CaDiCaL census](../lift/restrict-review/path_cut.py) · [Z3 order scan](../lift-upper/orders.py)
