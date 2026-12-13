# G366. Dependency audit of the size 269 exclusion

> Reader copy of `UNION269_REVIEW.md`. File references point inside the [review ZIP](https://github.com/petershao666/cap7-upper279/releases/download/v1.3.0-rc.2/cap7-upper268-review.zip), relative to `workspace/research_2026-12-11-exact-goal/next269/`. [Guide](README.md)

**Pass under the retained classification and verification premises.** All possible maximum and minimum section sizes of a ternary affine seven-cap of size 269 are covered. The last high-rank case requires $L\ge34$ and simultaneously $L\le29$ or $L\le11$ according to centroid occupancy. Taking subsets preserves caphood, so this gives the conditional upper bound 268. It neither settles feasibility at 268 nor determines the exact maximum.

I checked the implication graph and the points of contact between the individual proofs. This is a paper integration using the prior numerical checks, including my own G363 and earlier geometry and pricing reviews. I did not replay their numerical searches or the low-dimensional classifications. The older case map (`STATUS_269.md`) was a record of the frontier before the final contradiction. The statements therein about the 61 case still being open are superseded by G362 and G363.

## The six-dimensional ingredients

The inherited inputs include the dimension-five ceiling 45, the classification and geometry of large five-caps used in the completion gates, and the Hill 112 model including its spectrum and translates. The 105 completion audit (`../../research_2026-11-21-exact/upper/COMPLETION_BRIDGE_REVIEW.md`) proves containment in the same six-space, independently of any seven-cap. This single threshold suffices for every size above 104. Choose 105 of the points inside a Hill parent H. Only seven sites of H are missing. Its center has 56 disjoint secants and every other point outside H has ten, so no additional point of the cap can lie outside H. In particular no section exceeds 112.

Here are the intrinsic gates on a row **already proved noncompletable**. They apply to all its directions.

* For sizes 99 through 104 the second largest cell is at most 41 by G316 (`../graph/SIX_MATCH_REVIEW.md`). This also supplies every weaker two-large-cell gate used earlier in the size 269 argument. The proof concerns six-dimensional caps and its seven-dimensional applications are downstream.
* At size 104 and second largest 41, the largest is at most 42 by the three separate cases 45 (`../../research_2026-11-19-direct237/nc104_seeds/REPORT.md`), 44 (`../graph/ONE_OUTSIDE_REVIEW.md`) and 43 (`../graph/TWO_OUTSIDE_REVIEW.md`). This is an all-direction statement. It does not use an exclusion limited to the first negative label of an intrinsic pricing scheme.
* For size 104 and **any** site y, the number p of unordered secants through y satisfies $(1-i)\le p\le44(1-i)$, with $i=[y\text{ occupied}]$. An occupied y has zero by caphood. A vacant y with no secant could be adjoined, giving a completion by the 105 implication. The upper bound is checked below.

### Audit of the pointwise 44

The needed theorem is the original secant proof (`../../research_2026-11-21-exact/projection/SECANT.md`) and its separate review (`../../research_2026-11-21-exact/projection/SECANT_REVIEW.md`). It precedes the G335 direction counts. Its mention of 270 concerns one earlier application. Neither 270 nor a centroid hypothesis enters its proof.

For a 104-cap Y noncontained in any H, suppose $|Y\cap H|\ge94$. Let $d=|H\setminus Y|\le18$, $k=|Y\setminus H|=d-8>0$. No exterior point can be the center and each requires ten distinct omitted endpoints, one per secant. For two distinct exterior points the endpoint sets intersect in at most five by the three-translate bound (`../../research_2026-11-21-exact/hill/SEVEN_HOLES.md`) for H and its two translates. Thus $d\ge10$ and the omission multiplicities $s_i$ satisfy
$$
 \sum s_i=10k,\qquad \sum s_i(s_i-1)\le5k(k-1).
$$
Cauchy gives $(20-d)k\le d$. The concave difference $(20-d)(d-8)-d$ is positive at both 10 and 18, a contradiction.

Now translate a vacant y to zero. If $p\ge45$ there are p full projective axes and $104-2p$ singleton representatives. The full axes form a projective cap and no pair of full axes is collinear with a singleton axis, by choosing the available signs. On the singleton representatives join x,z if their projective line meets a full axis. The axis of $x+z$ would violate caphood, so an edge gives the full axis of $x-z$. A triangle would give three differences summing to zero. They are on three distinct axes since the representatives are distinct and noncollinear. This is impossible. A projective line contains at most three singleton axes, because their chosen representatives together with zero form an affine cap in the corresponding two-space.

For $p\ge49$ take 49 full axes. For $p=48,47$ add one singleton or two nonadjacent singletons. For 46 take an independent set of four from twelve, of which three are noncollinear. For 45 take an independent set of five from fourteen. At most two projective lines can each contain a triple among these five, since triples on different lines share at most one point. They forbid at most four of the five four-subsets. This gives 49 projective cap points in each case. The elementary triangle-free graph bounds used here follow from an independent triple on six vertices, then an independent four on nine (a degree at most two suffices, otherwise the only obstruction would be a 3-regular graph of odd order), then five on fourteen by the same neighborhood argument.

I checked the published [Barát–Edel–Hill–Storme statement](https://combinatorialpress.com/article/jcmcc/Volume%20049/vol-049-paper%202.pdf#page=1). In $\mathrm{PG}(5,3)$ it extends **every** such 49-cap to a 56-cap. The additional hyperplane hypothesis in the abstract concerns size 48. Both signs on the 56 axes give a Hill 112 containing at least 98 of Y for $p\ge49$ and at least $49+p\ge94$ otherwise. This contradicts the overlap bound and proves the claimed 44.

For G363, y is the **intrinsic row centroid**. At projected height z, occupancy and secants are recovered in expectation by
$$
 I=(364z-121h)/243,\qquad
 A=(364\binom z2-40\binom h2)/81-(h-1)I,\qquad h=104.
$$
This subtracts the exceptional pairs containing y. It counts the remaining opposite pairs once, not twice. Thus the expected slacks $A-1+I$ and $44(1-I)-A$ have the required sign irrespective of ambient occupancy. This use requires noncompletion as established below. Earlier prices that permit a completion may use elementary pair bounds instead.

## Exhaustion by maximum section M

The maximum section is taken over all affine hyperplanes. Introduce the parallel restriction G167 (`../max104/NEXT_REVIEW.md`) at total size 269. Two parallel rows cannot both reach 105. Its derivation uses the earlier physical-pose data and the 269 third population, independently of excluding 270. If $105\le M\le112$, deleting $d=112-M$ points from a Hill parent realizes the maximum row. Order the companion sizes $b\ge c$. Their sum is $157+d$, so
$$
       \lceil(157+d)/2\rceil\le b\le104,\qquad c=157+d-b.
$$
In particular one cannot impose b less than 104 without proof. At a transverse cut the common height labels satisfy $k+i+j=0$, equivalently $k=j-i$ on reflecting the last row. A high transverse section of at least 105 points has a Hill parent with at most seven omissions, in its own six-space. The geometry and numerical assumptions agree in this order.

| M | b range | Verified discharge |
|---|---|---|
|112|79–104|G214 (`SHARED_REVIEW.md`) with G223 (`FACE_CHECK.md`). The aligned central 40 is allowed.|
|111|79–104|G230 (`ONE_HOLE_REVIEW.md`), using the relaxed inequalities for one omission.|
|110|80–104|G237 (`TWO_HOLES_REVIEW.md`). The transverse ceiling 111 follows already from the 112 exclusion.|
|109|80–104|G243 (`THREE_FACE_REVIEW.md`) allows high intersections only at an ordinary central 37–40, with companions at most 36. This suffices for G244 (`THREE_PRICE_REVIEW.md`).|
|108|81–104|G255 (`FOUR_FACE_REVIEW.md`) with the positive-height correction (`FOUR_HOLE_FACE_ERRATUM.md`) supplies G250 (`FOUR_PRICE_REVIEW.md`). A thin central intersection is allowed.|
|107|81–104|G264 (`FIVE_FACE_REVIEW.md`) supplies G259 (`FIVE_PRICE_REVIEW.md`) with every outer high intersection excluded.|
|106|82–104|G265 (`SIX_REVIEW.md`), including the case $k=5,u=6$ (`SIX_HOLE_FACE_ERRATUM.md`) where the correct intermediate upper bound is ten.|
|105|82–104|G269 (`SEVEN_REVIEW.md`) includes the face recovery at the seven-omission endpoints and the price check.|
|$\le103$|all|G188a (`PARENT_REVIEW.md`) covers both $1\le K\le85$ and $K\ge86$. Existence of a mark follows from G179 (`SMALL103_REVIEW.md`).|

The maximum-at-most-103 proof uses an envelope. At a completion trigger, a single actual parent works over the whole set of directions. On other compatible cuts the price dominates that parent's price. With no trigger the local price is nonnegative. This does not require noncompletion of an arbitrary 103. The stricter small-section rules below are unnecessary for this proof.

## Maximum 104 down to the true minimum

The other two populations in any direction total at most 208, so every population is at least 61. At minimum 61 or 62 the corresponding triple is forced, respectively $(61,104,104)$ or $(62,103,104)$. In this case mark all directions of minimum at most 65 and let their count be K. At most one height of a mark can be thin since $65+65+104<269$.

* A minimum at least 63 contradicts G227 (`LAYER_REVIEW.md`). Its use of $K\ge55$ follows from G194 (`CEILING_REVIEW.md`), which leaves only minima 63 and 64 under this assumption and gives 55 and 98 respectively. It uses the G199 parent envelope rather than the later noncompletion result.
* For any marked split the two thick layers total at least 204. They cannot both complete by G209 (`PAIR_INTEGRATION.md`). Even G195 (`RANGE_REVIEW.md`) at the already established ceiling 104 suffices, since the total omission count is at most 20. This licenses the **companion** restriction when one layer is hypothesized complete. By itself it does not forbid one completion.
* At true minimum 62, G252 (`DEEP_REVIEW.md`) excludes each individual completion in all eight marked profiles. This permits the intrinsic gates on the thick rows in those profiles. The verified K intervals progress through 86–144 (`RANGE62_REVIEW.md`), 90–133 (`SELF62_REVIEW.md`) and 94–133 (`BLOCK62_REVIEW.md`), without a rank hypothesis. The centered form takes value 1 on the direction of minimum 62, since its central population is 103. Hence zero rank is impossible. The rank-one (`RANK_ONE62_REVIEW.md`), anisotropic rank-two (`NORM_PLANE_REVIEW.md`) and split rank-two occupied (`NORM_SPLIT_REVIEW.md`) and vacant (`VACANT_SPLIT_REVIEW.md`) checks cover all smaller ranks. For rank at least three G339 (`COLOR_LAYERS_REVIEW.md`) uses $K\ge94$ and excludes this minimum.
* At true minimum 61 the **floor-61** version of G252 initially covers only the marked profiles attaining 61 or 62. No conclusion about all eight profiles at floor 62 is transferred to this branch.

## The 61 branch without circular premises

Now L counts the directions with smallest layer 61. It is positive. The 61 is central, since the other two heights agree modulo three, and the value of Q is 1. Throughout these charges the sampling convention must match the family. With a uniform root among K marks, followed by a uniform incident pencil, averaging the root choices on a pencil uses all its K-family marks. A price rooted only at the L directions averages only those. Weight one on the chosen root and 364 on each other member of its pencil estimates a **full-space** directional sum at every fixed root. Thus an unconditional quadratic charge may require the average over the whole stated root family. No pointwise positivity on a single flag is inferred.

One detail in G282 (`SINGLE61_REVIEW.md`) requires the binary choice correction (`../graph/BINARY_NOTE.md`). A split binary part can represent zero five times, so it cannot be chosen indiscriminately after fixing other coordinates. At rank at least three select two equal nonzero diagonal coefficients, which exist over the ternary field. Their sum of squares up to a common factor has one zero and four representations of each nonzero value. At rank two the target 2 is nonzero and has at most four solutions. At rank one the represented color 1 forces a square. Hence the bound $N_2\le 2\cdot3^5=486$ used at size 269 is valid. The direct recurrence in G346 (`COLOR61_REVIEW.md`) also gives the smaller-dimensional color inequalities. This correction changes no input price.

1. G277 (`DEEP61_AUDIT.md`) and G292 (`PHYSICAL61_REVIEW.md`) use the earlier gates and elementary 61-mark charges, with the initial ceilings $109,35$ for vacant and occupied centroid. In G297 (`DEEP_CENTER_REVIEW.md`), both choices of a completing thick row are covered for unequal populations, one choice for equal rows. The 12 ordered candidates at minimum 63–65 include two already eliminated by G277. The remaining checks leave only vacancy and the three roots $(100,104,65),(101,103,65),(102,102,65)$, with the first entry denoting the completed row.
2. Use the **corrected** G302a packet checked in G307 (`HILL_SITES61_REVIEW.md`), including the zero-site correction when the two addresses are dependent. At 102 the two deletion classes require $L\ge994,294$, and at 101 they require $L\ge216,653$, all above 109. At 100 they require $L\ge44,53$, respectively. Therefore each thick row of size at least 101 in any marked split is noncompletable. The 100 remains allowed at this step.
3. G349 (`CEIL61_REVIEW.md`) permits completion of size 100, and imposes the thick-row restrictions only at sizes above 100. For vacancy it proves $L\le40$, contradicting both remaining G302a thresholds. Thus **both** thick layers of every mark are noncompletable, and $L\le40-5\varepsilon$. This argument does not need the additional G306, G321 and G346 lower thresholds 51, 59 and 95. The stronger route cited in several reviews is consistent but optional.
4. G344 (`JOINT61_REVIEW.md`) and G348 (`MIX61_REVIEW.md`) use the wider domain allowing the size 100 completion and imply $101\le K\le151$ for all ranks. The low-rank forms after splitting off a norm-one vector are $x^2,x^2+y^2,x^2-y^2$ with remaining coordinates radical. G356 (`SMALL_RANK61_REVIEW.md`) gives the L ceilings by rank and occupancy. G359 (`LOW_MIX_REVIEW.md`) uses the two rank-two ceilings and the earlier K interval to exclude all three forms, using $K_{64}\ge5$ from G194 where needed. It does not assume the stronger high-rank K interval.
5. At rank at least three G353 (`L_LOW_REVIEW.md`) proves $20L+3K>554$, hence $20L+3K\ge555$. G355 (`COUNT_BLOCK_REVIEW.md`) gives $106\le K\le133$, so $L\ge8$. The two G363 lower prices (`CONSISTENT61_REVIEW.md`) use the intrinsic 104 secant bound and these common intervals, with $\widehat L+3\widehat K/20-555/20$ first. A strict upper price below $-20$ on an expression of mean at least $-L$ implies $L\ge21$. Only now may the rootwise conditional mean of $\widehat L-21$ and the narrower integer interval for L enter the second packet. The strict test below $-33$ gives **$L\ge34$**. Neither test uses the following upper refinement.
6. Independently at these ranks G362 (`HIGH_ANCHOR61_REVIEW.md`) starts at $40,35$ for vacancy and occupancy. The first two prices test $L\ge35,13$ and give $L\le34,12$. The next pair uses precisely those outputs to test $L\ge30,12$ and give **$L\le29,11$**. Its K, joint K–L and floor-eight charges vanish. Neither G363's lower prices nor the optional endpoint refinements of G362 are required in this upper proof. The second pair matters because the first vacant bound allows equality at 34.

Both sides count the same projective directions of profile $(61,104,104)$, even when the occupied-centroid upper proof deletes the centroid in a projection identity. The price signs and threshold directions are therefore incompatible for both occupancies. No maximum, minimum, rank, or centroid case remains at size 269 under the stated premises.
