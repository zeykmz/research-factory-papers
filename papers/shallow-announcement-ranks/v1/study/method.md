# How to read and replay the results

The study classifies all 256 one-atom, two-agent rules for repeated public announcements of modal depth at most one. Among these rules, 228 have a finite stabilization bound that holds even on infinite S5 models. The other 28 give arbitrarily long runs on finite paths. A separate result gives the smallest universal path-size bound for reproducing a selected world's survival through a finite horizon.

## Reading a truth table

A world carries a value `c`, either 0 or 1, for the atom `p`. Each agent has an equivalence class of worlds it regards as possible. At a live world, set `sees_a` to 1 exactly when some live world in the agent `a` class has the opposite value. Define `sees_b` the same way for `b`. The world itself supplies its own value in both classes by reflexivity. These two observation bits and `c` determine every announcement in the fragment.

The output for `(c, sees_a, sees_b)` is stored at bit `4*c + 2*sees_a + sees_b`, counting from zero at the least significant end. `rule-NNN` is the zero-padded decimal value of the eight-bit mask. For example, `rule-136` has bits 3 and 7 set, so it accepts either value exactly when both agents see an opposite value. Each round evaluates one fixed table on the current live domain, then retains all accepted worlds together. Stabilization rank is the first stage `t` at which the domains at `t` and `t+1` agree. The initial domain is stage zero. A final deletion to the empty domain counts as a strict update.

## Why a fourth deletion round matters

If a world dies after the first round, at least one of its observation bits must have just dropped. Choose a previously live opposite-valued witness in that class. The witness died exactly one round earlier. Repeating the choice from a fourth-round deletion gives four worlds deleted in order, one per round. At each of the two interior positions the next world is still available and supplies an opposite-valued witness. It must do so through the other agent, since the preceding class already lost its opposite value. Both interior worlds therefore pass with both bits and fail with a single bit. Their values are opposite and their remaining bits correspond to different agents.

These conditions also suffice for arbitrary delays. On an alternating path with a rejected type at the left endpoint, each deletion exposes an endpoint of the other rejected type. Both-bit acceptance preserves the interior, so a long enough path gives as many strict rounds as desired. The argument choosing a disappearing witness only compares two consecutive domains. It applies to arbitrary class sizes, including infinite classes. A rule that fails the two-interior-world test has no fourth-round deletion and is fixed by stage three.

| Least uniform rank | Number of tables |
| --- | ---: |
| 0 | 1 |
| 1 | 84 |
| 2 | 115 |
| 3 | 28 |
| Unbounded | 28 |

## How the finite class-profile checker works

For a bounded rule, three rounds suffice to determine the exact maximum rank. Represent an S5 model as a bipartite graph with `a` classes on one side, `b` classes on the other, and one edge per world, colored by its value of `p`. For each class and each color, record the first stage from 0 through 3 at which that color is absent. Use 4 to indicate that the color is still present at stage 3. Each class then has one of 25 two-coordinate profiles.

For every proposed edge between two profiles, the opposite-color coordinates determine its input bits at each stage. Applying the rule gives its predicted deletion round or survival through stage 3. The edge is compatible if its lifetime fits the recorded presence of its own color in both endpoint classes. Retain only profiles with a compatible incident edge that attains each positive coordinate. Repeat this pruning whenever a profile disappears, since its edges can no longer support others.

Every real class profile survives pruning. A positive coordinate through stage 3 has a world that dies at that exact time, and a coordinate of 4 has a witness still alive at stage 3. Conversely, the graph of all remaining compatible edges attains each retained profile. Its recorded color presences and actual color presences agree by induction on the three updates. Replaying that graph produces a finite witness for each positive bounded rank. This method checks the same rule census as the manuscript's direct truth-table tests.

## Why the projection bound is sharp

Fix a source model, a source world and a horizon `H`. An alternating path can reproduce the chosen world's live or absent status at every stage through `H` using at most `2H+1` vertices. Each path vertex maps to a source world of the same value. Each link maps into a source class for its agent, and the path root maps to the chosen source world. To extend either arm, take an opposite-valued witness whose source lifetime is maximal among the candidates through the horizon. This representative supplies the required observation bit whenever any candidate can. The arm labels alternate and each arm extends at most `H` edges.

For tightness, use `rule-136` on two opposite-valued source worlds sharing both classes. Both source worlds stay live. The same rule deletes the endpoints of any alternating path on every round, including the final singleton if one remains. A path root can survive through stage `H` only if its initial distance from each endpoint is at least `H`. A centered path of exactly `2H+1` vertices attains this, mapping alternately to the two source worlds. For positive `H`, this example requires multiple path vertices to map to the same source world.

## Replaying the finite evidence

From the extracted archive root, run `python paper/v1/replay.py` with Python 3.10 or later. The entry point uses the standard library and compares 256 rule results, 13 finite projection fixtures, the independently generated domain, and the executed mutations.

| Public ZIP contents | Paths relative to the extraction root |
| --- | --- |
| Replay code | `paper/v1/replay.py`, `blind/author_reference.py`, `blind-rule-check/check.py`, `blind-rule-check/domain.py`, `blind-projection-check/check.py` |
| Inputs and fixtures | `blind/rule-space.json`, `blind/rules-packet.json`, `blind/projection-packet.json`, `blind/world-fixtures.json` |
| Expected results and captured stdout | `blind/rules-reference.json`, `blind/projection-reference.json`, `blind-rule-check/run/stdout.json`, `blind-rule-check/domain-run/stdout.json`, `blind-projection-check/run/stdout.json` |

One executed negative control flips bit 3 of `rule-136`. The resulting `rule-128` rejects the both-agent input at value 0 and classifies at rank 2. This differs from `rule-136`'s unbounded result, so the comparison rejects the mutation. The observed value appears in `blind-rule-check/run/stdout.json`.

The research workspace retains the source provenance and run receipts, internal review records, and correspondence. The public archive provides the code, synthetic inputs, and scientific stdout needed for independent calculation.

## Scope and related work

The classification assumes exactly two S5 equivalence relations, one atom, a fixed static announcement of modal depth at most one, and synchronous permanent deletion from an unpointed domain. The projection theorem preserves one designated world's membership through a finite horizon and preserves the stated properties of the source map. More agents, additional atoms, nested modalities, or preservation of a richer model invariant require separate arguments. The replay is exhaustive for truth-table identities. The projection fixtures exercise finite examples and boundaries, and the proof supplies the general result.

Yamada gives the general stabilization-rank framework for public announcements, including the finite model size bound and a uniform-stabilization criterion. The census specializes the question to eight input rows and computes the exact bound of each table. [Yamada, §4.2](https://arxiv.org/html/2611.11911v1#S4.SS2)

On an alternating path, the update acts on a binary survival state and looks at the two neighboring states. When both path parities use the same local update, it is a homogeneous elementary cellular automaton with permanent dead sites. This case connects to the earlier classification of identity emulation. [Rogers and Want, publisher abstract](https://www.sciencedirect.com/science/article/abs/pii/0167278994900744), [Fukś, §3](https://arxiv.org/pdf/1305.6533)
