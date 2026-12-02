# Relation to earlier work

The preprint considers synchronous repetition of one fixed public announcement on two-agent S5 models. For one propositional atom and static modal depth at most one, the update of a surviving world depends on its atom value and on whether each agent's current equivalence class contains an opposite-valued world. There are eight realizable inputs and 256 Boolean rules.

The preprint gives two results in this setting.

1. It classifies all 256 rules by their least uniform stabilization bounds. Bounds \(0,1,2,3\) occur for \(1,84,115,28\) rules respectively. The other \(28\) have arbitrarily long runs on finite models. The finite bounds apply to arbitrary S5 models.
2. For any source S5 model, fixed rule, specified source world and horizon \(H\), the preprint gives an alternating simple path of at most \(2H+1\) vertices that reproduces the root's live-or-deleted history through snapshot \(H\). Its map sends the path root to the specified source world, preserves atom values and maps labeled edges into the corresponding source agent relations. The size bound is sharp for each \(H\). At positive horizons, a projection may need to identify distinct path vertices.

## Public announcement dynamics

Yamada already defines stabilization ranks, relates world deletion and believed-announcement arrow restriction on S5, and characterizes uniform finite stabilization by consecutive relativizations and equality of powers. His Theorem 24 uses a depth-two rule to realize arbitrary nonzero ordinal ranks. Its depth-one child-existence subformula gives the standard one-sided propagation example on finite chains. That mechanism precedes the preprint's exhaustive classification. Ågotnes, van Ditmarsch and Wang study repeated announcements and changing truth along a run. [Yamada, arXiv v1, §4.2, Theorems 24–25](https://arxiv.org/html/2611.11911v1#S4.SS2) · [Ågotnes, van Ditmarsch and Wang, *True Lies*, author full text](https://arxiv.org/pdf/1606.08333).

Ciardelli and Otto construct S5 bisimilar covers with controlled acyclicity. Such covers can retain equivalence classes with more than two worlds. The preprint's path theorem uses only singleton and doubleton classes and preserves one specified root's finite membership history for one fixed rule. Its map is an edge-preserving projection that can identify distinct path vertices. [Ciardelli and Otto, Definition 3.16 and Lemma 3.17](https://doi.org/10.1017/jsl.2024.86).

## Exact overlap with homogeneous cellular automata

On alternating paths, write each site's survival as zero or one and order its two neighboring bits physically from left to right. The two parities can use distinct radius-one rules. At each site a dead center stays dead, so there are \(16\) choices at each parity. When the same physical rule is used at both parities, the resulting \(16\)-rule subdomain is covered by the established classification of homogeneous elementary cellular automata that emulate identity. Finite zero-padded paths and the corresponding homogeneous lattice rules have the same least uniform bounds, since any difference between two finite powers is witnessed in a finite neighborhood. [Rogers and Want, publisher abstract](https://doi.org/10.1016/0167-2789(94)90074-4) · [Fukś, §3, equation (9) and attribution to Rogers and Want](https://arxiv.org/pdf/1305.6533#page=5).

| Least uniform bound on paths | Elementary rule codes |
| --- | --- |
| \(0\) | 204 |
| \(1\) | 0, 4, 12, 68, 76, 200 |
| \(2\) | 8, 64, 72 |
| Unbounded | 128, 132, 136, 140, 192, 196 |

Boccara and Fukś already analyze the finite-run dynamics of the eight homogeneous rules that retain an all-live interior, after exchanging their two states. Their examples include the one-sided and two-sided deletion fronts. This gives prior work for all six unbounded codes in the table and for the finite-run mechanism used in the path-size lower bound. The arbitrary-source projection and the cases with distinct parity rules require the preprint's additional arguments. [Boccara and Fukś, author preprint, §2](https://arxiv.org/pdf/adap-org/9705004#page=4) · [Published chapter](https://doi.org/10.1007/978-94-015-9153-9_9).

The full texts of Rogers–Want and Li–Wang were unavailable in the literature check. Rogers–Want's exact homogeneous scope is traced through the publisher abstract and the explicit attribution in Fukś's full text. Li–Wang's publisher abstract reports decidability and a sound and complete axiomatization for single-agent S5 with regular operations on updates. The checked sources did not identify either full quantified result above. The access limits remain relevant to that judgment. [Rogers and Want, publisher record](https://www.sciencedirect.com/science/article/pii/0167278994900744) · [Li and Wang, publisher abstract](https://doi.org/10.1007/s10992-026-09865-3).
