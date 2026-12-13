# Excluding a ternary affine seven-cap of 269 points

> Reader copy of `UNION269.md`. File references point inside the [review ZIP](https://github.com/petershao666/cap7-upper279/releases/download/v1.3.0-rc.2/cap7-upper268-review.zip), relative to `workspace/research_2026-12-11-exact-goal/next269/`. [Guide](README.md)

**Claim under the project's retained low-dimensional classification and completion premises.** A cap in $\mathbb F_3^7$ has size at most **268**. The exact maximum remains unknown. The [236-point cap](cap_n7_edel_236.json) remains the construction endpoint.

Assume there is a cap of at least 269 points and take any 269 of them. All sizes, directions and centroids below concern this subset X. A normal up to sign specifies three parallel hyperplanes. There are 1,093 directions. Write M and m for the largest and smallest of the 3,279 section sizes. Neither maximality of X by inclusion nor any assumption about automorphisms is needed.

## Cover by maximum and minimum

Use the affine five-space bound 45, the six-space bound 112 and the known Hill classification and completion bridge at 105 (`../../research_2026-11-21-exact/upper/COMPLETION_BRIDGE_REVIEW.md`), with their recorded precursor assumptions. A section of size 105 through 112 is a Hill cap with at most seven points removed. The underlying intersection facts, including the previously classified five-dimensional parents and marked faces, are shared dependencies of the following individual checks.

| M | Exclusion with its own hypothesis |
|---|---|
| ≤103 | G172 (`SMALL_REVIEW.md`) then G188 (`PARENT_REVIEW.md`) |
| 112 | G223 (`FACE_CHECK.md`) |
| 111 | G230 (`ONE_HOLE_REVIEW.md`) |
| 110 | Two deletions (`TWO_HOLES_REVIEW.md`) |
| 109 | Face (`THREE_FACE_REVIEW.md`) and price (`THREE_PRICE_REVIEW.md`) |
| 108 | Face (`FOUR_FACE_REVIEW.md`) and price (`FOUR_PRICE_REVIEW.md`) |
| 107 | Face (`FIVE_FACE_REVIEW.md`) and price (`FIVE_PRICE_REVIEW.md`) |
| 106 | Corrected face bound (`SIX_HOLE_FACE_ERRATUM.md`) and G265 (`SIX_REVIEW.md`) |
| 105 | G269 (`SEVEN_REVIEW.md`) |

Apply the large cases in descending order, using the parallel restriction (`../max104/NEXT_REVIEW.md`) where invoked. This leaves M=104. Necessarily $m\ge269-2\cdot104=61$. G226 (`LAYER_REVIEW.md`) excludes $m\ge63$ and G339 (`COLOR_LAYERS_REVIEW.md`) excludes $m=62$, with the latter's own low-rank checks. Consequently $m=61$, attained only in splits $(61,104,104)$.

## Logical order at minimum 61

Translate the centroid $269^{-1}\sum_{x\in X}x$ to zero and let $\varepsilon=[0\in X]$. Define $Q(a)=\sum_{x\in X}a(x)^2$ over the ternary field. Mark the K directions of minimum at most 65 and write L for those of minimum exactly 61. In particular $L>0$. Each mark has two other layers of sizes between 100 and 104.

1. Use G209 (`PAIR_INTEGRATION.md`) and the initial noncompletion results (`DEEP_REVIEW.md`). By G307 (`HILL_SITES61_REVIEW.md`) any surviving Hill completion of a thick marked layer requires a vacant centroid, size 100 and at least 51 directions attaining 61. Already the two earlier corrected bounds 44 and 53 for that layer suffice. G349 (`CEIL61_REVIEW.md`), which permits completion at size 100, gives at most 40 at a vacant centroid. Hence there is no such completion. For the occupied centroid use G292 (`PHYSICAL61_REVIEW.md`) for the initial bound 35. The [supplementary check](AUDIT.md) records the precise quadratic count argument used in the earlier estimates.
2. The six-space pair test (`../graph/SIX_MATCH_REVIEW.md`) now applies to both thick marked rows. At size 104 also use the exclusions of 45 with 41 (`UPPER_MIN_REVIEW.md`), 44 with 41 (`../graph/ONE_OUTSIDE_REVIEW.md`) and 43 with 41 (`../graph/TWO_OUTSIDE_REVIEW.md`). For G360 a vacant centroid **of the 104-layer itself** has one through 44 secants by completion at 105 and the intrinsic bound (`../../research_2026-11-21-exact/projection/SECANT_REVIEW.md`).
3. Without assuming high rank, G344 (`JOINT61_REVIEW.md`) and G348 (`MIX61_REVIEW.md`) yield $101\le K\le151$. A mark attaining 61 has central height 61 by the first moment modulo three, so $Q(a)=208=1$ in the field. This excludes rank zero and the other rank-one class. G356 (`SMALL_RANK61_REVIEW.md`) and G359 (`LOW_MIX_REVIEW.md`) exclude rank one square and both rank-two determinants. Thus rank is at least three.
4. G353 (`L_LOW_REVIEW.md`) gives $20L+3K\ge555$. G355 (`COUNT_BLOCK_REVIEW.md`) gives $106\le K\le133$, hence $L\ge8$. Use the counting and physical projection identities of G352 (`COMMON61.md`). The two G360 packets (`CONSISTENT61.md`) have ordered upper numerators as follows by G363 (`CONSISTENT61_REVIEW.md`).

| Given | Quantity bounded above | Exact upper bound | Consequence |
|---|---|---|---|
| Initial restrictions | $-L$ | $-1049523285328058218381/(5\cdot10^{19})<-20$ | $L\ge21$ |
| Also $L\ge21$ | $-L$ | $-3333162257579111408143/10^{20}<-33$ | $L\ge34$ |

Each bound comes from 283,310,226 ordered grids, including all eligible pencils and re-rootings. The expressions added to the objective have nonnegative mean. The sign above therefore bounds the objective itself. Neither step assumes an upper bound from G358.

5. Starting separately from $L\le40$ or 35 according to occupancy and the same rank and section restrictions, use G358 and G358a (`HIGH_ANCHOR61.md`). The G362 ordered calculation (`HIGH_ANCHOR61_REVIEW.md`) covers 9,953,808 grids. The first two prices give 34 or 12, and the next two give **29 or 11**, respectively. This step does not use G360. The optional stronger bounds and later iterative tests are unnecessary.

Since $34>29$ and $34>11$, both centroid states are impossible. This completes the disjunction. The contradiction uses two different distributions on pencils of the same X. It requires the same scalar L in both and never identifies their conditional distributions.

## Evidence and scope

[G366](AUDIT.md) checks the assembly. Each linked proof states its inputs and exact or paper checks. The two final computational reviews reconstruct ordered grids independently of the producers, with shared geometric theorems, packet conventions and proposed coefficients. These checks do not reproduce the literature classifications. The 270 exclusion is not needed for the subset argument. The certificate imposes no restriction on the existence of a 268-point cap by itself. The next upper target is exclusion at size 268. The next construction target is 237 explicit points.
