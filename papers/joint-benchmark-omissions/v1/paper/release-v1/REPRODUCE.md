# Reproducing the joint-omission audit

Use Python 3.11 or later with the standard library. Run the commands from the extracted supplement root, where `reproduction/` is a direct child. The scientific scripts read their inputs and print their findings. A failed integrity or scientific check exits with an error.

The release manifest also binds the following three independent calculation outputs. The empirical checker covers the 35 panel and budget cases plus the paired overlap. Its negative controls include a mutation preserving both marginal histograms while changing the overlap.

```text
python -I -B verify-public-interval/check.py verification/anonymous-packet.json
python -I -B verify-public-interval/domain.py verification/anonymous-domain.json
python -I -B verify-public-strict/check.py falsification/ballot-packet.json
```

## Public offline replay

```text
python -B reproduction/public.py
```

The last line should read `PASS: aggregate benchmark and strict-ranking controls.` The public input is a set of margin histograms. For each of seven surviving method panels and every surviving rival, a bin gives the doubled rank margin on a single task and the number of tasks having that value. Positive margins favor QUANT. The paired histogram gives DrCIF's two margins on the same task when STSF and TSF, respectively, are omitted. It preserves the association needed for the overlap calculation. These inputs discard the association with dataset names, most associations across rivals, individual accuracies, and predictions.

For each panel, rival and exact omission size, the checker subtracts the sum of the largest omitted margins from the full margin. This bound is attained. Only DrCIF survives the screen, and only for the STSF and TSF omissions. For those panels the checker counts labelled subsets by selecting zero or more tasks from each bin with the corresponding binomial multiplicity. It also applies this calculation to the paired histogram, and verifies both of its marginal distributions. The independent domain generator uses the stated methods, protected incumbent and omission limit to generate all 35 case identifiers.

| Quantity | Reproduced value |
| --- | ---: |
| Four-task subsets per method panel | 6,210,820 |
| Configurations removing four tasks and exactly one competitor | 37,264,920 |
| Strict defeats of QUANT / top ties | 983 / 1,854 |
| Strict defeats with STSF removed / with TSF removed | 540 / 443 |
| Distinct four-task subsets giving strict defeat with both removals tried separately | 141 |
| Distinct four-task subsets giving strict defeat with at least one removal | 842 |

All 35 outcome triples are compared with the frozen reference. Three distinct graph and ballot checks then run on synthetic data. The seven explicit strict profiles include the nonempty-row cap and distinguish a strict loss from a tie. Three actual input mutations must reproduce their original changed optima. Exhaustive probes check 34,044 signed budget instances, including 20,190 frequency-at-most-one cases. Finite graph checks cover 42 biclique source instances and the 64 simple four-vertex source graphs in the padded frequency-two construction. The manuscript's reductions supply the asymptotic arguments.

Run the domain generator for the baseline script to see its 35 case IDs. The second command lists the earlier aggregate driver's dependencies. The release manifest lists all files for this edition, including the three additional independent replay commands above. The offline input contains project-computed multiplicities. Per-dataset ranks, accuracy tables and correct totals stay with their original sources or in the internal audit.

```text
python -I -B verify-interval/domain.py falsification/interval-domain.json
python -B reproduction/public.py --list-files
```

## Rechecking the named datasets and score arithmetic

```text
python -B reproduction/public.py --from-source
```

The command retrieves seven score tables from the authors' repository at commit `779ee0c4aaef3eee5952abd291873044da9f97c3` and the UCR test-size table. The score filenames and SHA-256 digests are in `exploration/interval-input.json`. The SHA-256 for `DataSummary.csv` is `7fe2428588c5d513b88df2c480d71e25e4f113e8ad695e21ee2057dfac53c3ac`. Alternatively, place those eight original files in one directory, keeping their basenames, and run `python -B reproduction/public.py --source-dir PATH`. All byte hashes must match. [Frozen author score tables](https://github.com/time-series-machine-learning/tsc-bakeoff-2024/tree/779ee0c4aaef3eee5952abd291873044da9f97c3/results/interval) · [UCR dataset summary](https://www.cs.ucr.edu/~eamonn/time_series_data_2018/DataSummary.csv)

This source replay identifies the unique nearest integer number correct for each of 23,520 test accuracies. It sums counts over 30 resamples per method and dataset, verifies the digest of the reconstructed labelled ordinal input, and rebuilds every public histogram. It checks 69 tied method pairs, the minimum nonzero mean gap of 1/82,360, the intact rank sums and the four margins in the named STSF witness. It reproduces the 0.131-percentage-point mean accuracy advantage and the opposite rank ordering in 22 of its 30 resamples. It repeats the sensitivity calculation with exact decimal-string averages and ordinary left-to-right binary64 averages, obtaining 4,288 / 3,396 and 13,209 / 14,905 strict defeats / top ties, respectively. The binary64 convention yields 50 apparent strict defeats with four tasks removed and all methods retained. Source verification covers the 112-dataset interval panel. It uses published accuracy summaries; individual predictions and training runs lie outside its scope. [Description of the source study](https://doi.org/10.1007/s10618-024-01022-1)

## Full labelled replay in the research checkout

```text
python -B reproduction/run.py
python -B reproduction/public.py --orders falsification/interval-orders.json
```

Run these commands from the scientific project directory. The first command also checks the independently reconstructed integer totals in `exploration/denominators/correct_totals.csv` when that local file is present. It verifies SHA-256 digests for the frozen blind questions, inputs, implementations and reference outputs and compares complete reruns with the original results, domain and actual negative controls. The eight panel mutations include seven truncated label domains and one tie-breaking change. The latter changes the two-task STSF outcome from `[6216,0,0]` to `[6210,0,6]`. The post-disclosure enumeration independently checks the full nine-cell overlap table on labelled four-task subsets, both named witnesses, and the synthetic multi-rival controls. The second command regenerates every univariate and paired histogram directly from the frozen labelled ordinal matrix. Named witnesses and label-specific mutations require this matrix or a fresh source reconstruction. The separately written blind empirical implementation used the full labelled inputs.

The public histograms preserve exactly the margins and the one joint association consumed by the public calculations. An arbitrary new method deletion, named-task query or comparison whose answer depends on another association requires rebuilding the relevant data from source. The separate eight-method, 142-task exploratory scan cited for selection context is outside this interval-panel replay.
