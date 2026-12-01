# Shared faults in adjacent sorting networks

Two uses of a component suffice to change the complexity of finding the cheapest failure. The input is an explicitly listed sequence of ascending adjacent comparisons. A failed component bypasses all comparisons with its label. The price of a failed set is the sum of its distinct label prices, and it is destructive if some input emerges unsorted.

| Result in the paper | Conditions |
| --- | --- |
| A monotone formula can be represented exactly as sorting success. | One gate per leaf occurrence, with additional protected gates and at most quadratically many gates in all. |
| A read-once formula needs exactly two more chain positions than it has conjunctions. | One largest key advances on a fixed chain, with one positive instruction per variable. Success means reaching the last position. |
| Computing the optimum is polynomial when each label occurs once, and APX-complete when it may occur twice. | The hardness construction has unit prices, no protected gates, an initially sorting network and growing wire count. |
| A backward walk gives an exact weighted algorithm exponential only in label overlap across time cuts, up to polynomial factors. Pricing positions separately and projecting gives a multiplicity-factor approximation. | Prices are nonnegative. The example approaching that factor concerns this particular algorithm. |

The three-wire schedule with gaps 1, 2, 1 and distinct labels sorts every input exactly when all three labels are live. The single-token model needs four positions for the same conjunction. The separation is a reason to state the acceptance criterion explicitly. In another example, a shared label can disable both outside gates of this word. A formal path may then move at one occurrence and mark the other. The path certifies a destructive superset of omissions by monotonicity; it need not describe the physical trajectory of any key.

For a prospective author, trace the two-entry induction, both directions of the cut decoder (including masks erasing a whole guard), the neutral-leaf adversary and the projection from positions to labels. Use the three-wire examples to challenge stronger interpretations. Check the tenability of priority claims against the cited originals, run the offline calculations, and decide personally whether the proof and computation can be defended. [Proof audit](PROOF-AUDIT.md) · [Reproduction](REPRODUCE.md) · [Prior work](PRIORITY.md) · [Independent checks](REVIEW.md)
