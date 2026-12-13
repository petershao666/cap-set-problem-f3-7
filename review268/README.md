# Upper bound 268 for caps in AG(7,3)

**12 December 2026 · [v1.3.0-rc.2](https://github.com/petershao666/cap-set-problem-f3-7/releases/tag/v1.3.0-rc.2) · Research pre-release**

A cap is a set of points containing no three distinct collinear points. Under the classification and completion assumptions in the [proof](PROOF.md) and [dependency audit](AUDIT.md), the project obtains **236 ≤ f(7,3) ≤ 268**. The [236 points](cap_n7_edel_236.json) give the lower bound. Existence at 237 and 268 remains open.

## Why 269 is enough

Every larger cap contains 269 points that still form a cap. In each of 1,093 directions, three parallel hyperplanes partition those points. Write M and m for the largest and smallest populations across all these partitions.

1. The [case table](PROOF.md#cover-by-maximum-and-minimum) rules out M below 104 and M from 105 through 112. The six-dimensional bound rules out anything larger.
2. With M = 104, subtraction gives m ≥ 61. The remaining exclusions force m = 61. Each direction attaining 61 must split the points as (61,104,104).
3. Let L count these directions. Two sets of integer inequalities bound the same L. The lower calculation gives L ≥ 21, then L ≥ 34. The upper calculation starts from separate prerequisites, with the following results.

| Position of the centroid | Initial upper bound | First upper check | Second upper check | Required lower bound |
|---|---:|---:|---:|---:|
| Outside the cap | 40 | 34 | 29 | 34 |
| In the cap | 35 | 12 | 11 | 34 |

Neither row permits an integer L. The [audit](AUDIT.md) explains why the two calculations can be combined. This argument does not need the prior 270 pre-release.

## Run the checks

From the repository root or the extracted review ZIP, run the following commands with Python 3.10 or newer, with assertions enabled.

```sh
python3 review268/verify.py
python3 review268/verify.py --replay-final
```

The first command checks the [file hashes](RECORD.json), tests all 27,730 pairs of the 236 points, and reads the recorded final bounds using exact fractions. For distinct points a and b in this space, the third point on their line is −a−b.

The second command also compiles and runs the two original verification programs. They use C++17, signed 128-bit integers and the compiler at `/usr/bin/clang++`. The release check ran on macOS arm64. Python needs only its standard library. No discovery optimizer is required.

| Program | Ordered grids in each domain | Recorded output |
|---|---:|---|
| [Lower check](final/consistent61_review.py) · [C++](final/consistent61_review.cpp) | 283,310,226 | [L ≥ 34](final/consistent61_review_run.log) |
| [Upper check](final/high_anchor61_review.py) · [C++](final/high_anchor61_review.cpp) | 9,953,808 | [L ≤ 29 or 11](final/high_anchor61_review_run.log) |

The grid counts measure the domains of the checks. A single cap could have many representations. The upper log also records optional stronger estimates. The proof uses the values following `raw`.

## Inspect the evidence archive

Download [cap7-upper268-review.zip](https://github.com/petershao666/cap-set-problem-f3-7/releases/download/v1.3.0-rc.2/cap7-upper268-review.zip) and [SHA256SUMS.txt](https://github.com/petershao666/cap-set-problem-f3-7/releases/download/v1.3.0-rc.2/SHA256SUMS.txt) together. GitHub's automatic source archives contain only the repository checkout.

```sh
shasum -a 256 -c SHA256SUMS.txt
unzip cap7-upper268-review.zip
cd cap7-upper268-review
python3 review268/verify.py --evidence
```

The ZIP contains the 1,422 files registered for the upper bound and 17 additional files for context, including selected reports on size 268. Start at `workspace/research_2026-12-11-exact-goal/next269/UNION269.md` and `UNION269_REVIEW.md`. The GitHub reader copies adapt their math formatting and reference links. The originals are unchanged in the ZIP.

The archive check compares exported files against `EVIDENCE.json` and source hashes against the upper-bound record in `THIRTY_FIRST_REGISTRY.json`. In 378 files, a machine-specific project directory was replaced with `<WORKSPACE>/`. The manifest records both digests. The final programs, inputs and output logs in this directory are byte-identical to their registered sources.

The records retain exploratory files and superseded steps for provenance. For instance, `next269/ceil61_first.json` is an empty historical output. The verified vacant-centroid calculation uses `ceil61_alpha_price.json`. Use the dependency audit to identify the accepted inputs. Some historical reports link to earlier work outside the export.

## Scope and open cases

The two final scans rely on earlier case exclusions, the five-dimensional cap classifications, the six-dimensional Hill model and completion results, and the incidence bounds identified in the audit. This release does not regenerate all earlier finite searches or reprove the classification inputs. The project used AI assistance. The checkers share the underlying geometric results and proposed coefficients. Replaying them is an internal reproducibility check. External peer review remains open.

For a hypothetical **268-point** cap, the maximum hyperplane population must be 103 or 104. At maximum 103, the number of directions with a layer of size at most 65 lies in 84–138 at a vacant centroid and 91–133 at an occupied centroid. The ZIP includes the corresponding reports in `next268/KERNEL105_REVIEW.md` and `next268/JOINT65_REVIEW.md` under the same campaign directory. These necessary conditions play no role in excluding 269.

The [stable 274 release](https://github.com/petershao666/cap-set-problem-f3-7/releases/tag/v1.2.0) and its [archived DOI](https://doi.org/10.5281/zenodo.22558919) retain their original scope.
