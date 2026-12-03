# The exact maximum length for square grids of side two modulo six and a rigid core for side five modulo six

**English** · [简体中文](grid-snakes-residue-two.zh-CN.md) · [Certificate sources and integer tables](verify_square_residue_two.zip)

Let $`T_n`$ be the maximum number of occupied cells in an $`n\times n`$ square grid when the edge-adjacencies among those cells induce a path. For a path of order $`L`$ put $`Q=3L-2n^2+4n`$, and write $`Q_n`$ for this quantity at $`L=T_n`$.

**Theorem.** For every $`n\equiv2\pmod6`$ with $`n\ge560`$,

```math
Q_n=33,\qquad T_n=\frac{2n^2-4n+33}{3}.
```

For every $`n\equiv5\pmod6`$ with $`n\ge563`$, every path attaining $`Q=36`$ has no uncharged vacant–vacant edge in the eight-row boundary accounting. Consequently, after the outer nine layers are removed, its entire remaining square follows a single diagonal template. The companion construction attains 36 on this class, giving $`Q_n=36`$ from the first eligible side $`n=161`$ under the earlier upper bound. The core conclusion therefore applies to every longest path in residue five from $`n=563`$. [Previous bounds and the construction attaining 33](grid-snakes-square-explicit-phase.md) · [Construction attaining 36](grid-snakes-residue-five.md)

## The four corners and their allowances

Index cells from $`0`$ to $`N=n-1`$. Let $`E`$ count vacant–vacant unit edges and exterior unit sides of vacant cells. The edge-counting identity gives $`Q=6n-1-E`$. Partition the outer eight layers into four $`8\times8`$ corners and four side strips. The eight-row account charges all exterior sides and all vacant–vacant edges whose ends are both outside $`R=[8,N-8]^2`$. Thus $`U=E-E_*`$ counts precisely the vacant–vacant edges incident to $`R`$, where $`E_*`$ denotes the charged part of $`E`$. Let $`D`$ be the degree deficit charged by the side and corner tests. It is a lower bound on the true sum $`\sum(2-\deg)=2`$.

On the two residue classes in the theorem, the earlier upper bound and four-corner construction give $`Q_n\in\{33,36\}`$ for $`n\ge157`$. A path attaining 36 at these sizes is therefore maximal. It satisfies the three-phase inequality $`Q\le B-U-7(2-D)/2`$, where $`B`$ is 36 or 39 according to the intercept. Hence $`D=2`$, $`U\le3`$, and there is no path endpoint in $`R`$. If the four corner lower charges sum to $`C`$, the six-phase account gives $`2E_*\ge12(n-16)+C`$. Substitution yields the necessary inequality

```math
C\le118-2U. \qquad (1)
```

The same account gives $`2U+S\le12`$, where $`S`$ sums nonnegative integral reduced costs along the middle stretches of the four side strips. The earlier certificates establish these inequalities and the critical-state property used below. [Six-phase charges](grid-snakes-square-explicit-phase.md) · [Critical-state and slack certificates](grid-snakes-phase-anchor-audit.md)

## Locating the affected corners

Put $`J=[10,N-10]`$. A $`3\times3`$ window centred in $`J^2`$ is good when its centre has Chebyshev distance greater than two from both endpoints of every uncharged edge. The expanded window then lies in $`R`$, contains no path endpoint and meets no marked edge endpoint. The local triple rule gives a diagonal template, with vacancies at $`y\equiv\sigma x+c\pmod3`$, $`\sigma\in\{1,-1\}`$. Two adjacent good windows agree on six cells, which uniquely determine both parameters. Each marked edge excludes at most six coordinates from being a full good row or column. Full good rows and columns therefore exist and share one template $`P`$ through their intersections. [Local triple rule](grid-snakes-local-structure.md)

Every centre in $`J^2`$ at distance greater than 21 from all marked endpoints has template $`P`$. Indeed, among nineteen consecutive columns within distance 18 of that centre in $`J`$ there is a full good column. The short horizontal route to it consists of good windows. Along a side, write $`t`$ for clockwise position and $`y`$ for inward depth. If $`14\le t\le N-14`$ and $`(t,8)`$ has distance greater than 32 from every marked endpoint, the windows at depth ten above positions $`t-4,\ldots,t+3`$ have template $`P`$. At an occupied core cell three known neighbours and its degree two determine its fourth neighbour. A vacant core cell away from the marked edges has four occupied neighbours. Applying these rules successively at depths nine and eight recovers the template at depth seven in slices $`t-1,t,t+1`$ and at depth eight in slice $`t`$. These are the four entries used by the pure side transition. The six transitions next to each corner retain the ordinary side rules.

On each side divide state positions $`115,\ldots,N-115`$ into consecutive eight-arc blocks sharing end states. There are $`\lfloor(n-231)/8\rfloor`$ full blocks. Exclude states within tangential distance 34 of the endpoints of an uncharged edge. If their smaller projection is $`a`$, excluded block starts lie in $`[a-42,a+35]`$, which contains at most ten starts spaced eight apart. Exclude states within distance two of each actual path endpoint, discarding at most two blocks per endpoint. This covers both positive-deficit arcs and the nearby degree test used at depth seven. A positive-slack arc discards at most one block. The number discarded is at most

```math
10U+4+S\le16+8U\le40.
```

For $`n\ge559`$ there are at least 41 blocks. The critical-state certificate shows that any eight consecutive arcs of zero slack and zero charged degree deficit meet a critical state. Choose one such state as the side's anchor. The preceding local recovery determines its depth-seven bits. At an occupied depth-seven cell, the absence of an endpoint determines its depth-six neighbour as well. The anchor therefore reads the common template $`P`$. Split each side at its anchor and assign each half-side to its incident corner.

An uncharged edge can affect only steps within distance 32 of one of its endpoints. On a given side these steps all lie on the same side of the anchor. If an edge can affect two adjacent sides, both sets of steps belong to their common corner. Opposite sides are too far apart. The same reasoning puts the effects of **two** marked edges at a single corner whenever some pair of their endpoints has distance at most 40. On a single side, projections lying on opposite sides of the anchor and outside its exclusion interval would be at least 70 apart. On adjacent sides, an affected step has tangential distance at most $`8+32+1+40+1+32=114`$ from the common corner, while each anchor has distance at least 115. Thus at most $`U`$ corners require a relaxation of their side conditions. A close pair reduces this number to at most $`U-1`$.

## One isolated edge changes at most one specified entry

Suppose all endpoints on distinct marked edges have pairwise distance greater than 40. The forbidden window centres for one edge form an axis-parallel rectangle of dimensions at most six, clipped to $`J^2`$. These rectangles and their one-cell collars are pairwise disjoint. The outer collar inside $`J^2`$ is connected even when its rectangle meets one side or a corner of $`J^2`$. Every route that hits a forbidden rectangle can therefore be detoured around it while avoiding the other rectangles. All good windows are in the component of the full good lines, so all carry $`P`$.

Translate the side position $`t`$ to zero. If no marked endpoint lies in $`[-6,6]\times[7,12]`$, the depth-ten windows and the recovery at depths nine and eight already determine all four required entries. Otherwise at most one marked edge $`e`$ can meet the local calculation. In $`[-6,6]\times[7,17]`$, fix the template values in each good window centred at $`-4\le x\le4`$, $`10\le y\le15`$. Set endpoints of $`e`$ to zero. For the actual binary occupancy $`X`$, impose at $`-5\le x\le5`$, $`8\le y\le16`$ the equations

```math
2X(v)+\sum_{w\sim v} X(w)=4-\mathbf{1}_{\{v\in e\}}.
```

A term whose weight exceeds the remaining right-hand side must be zero. A term whose weight exceeds the remaining available weight minus the right-hand side must be one. Propagate these two implications to a fixed point and try the opposite template bit at each of $`(-1,7),(0,7),(1,7),(0,8)`$. The three intercepts and all relevant edge positions, including the empty-neighbourhood case, give 447 tests. The only surviving alternatives delete an occupied template cell $`(x,7)`$ directly above a vacant template cell $`(x,8)`$, with their common edge equal to $`e`$. There is one such alternative for each of the three tested depth-seven positions. Tangential reflection covers the other slope. In the empty-neighbourhood branch the checker uses only depth-ten windows and equations at depths eight and nine, so an edge farther inward cannot affect this inference.

Consequently a separated marked edge can invalidate the pure conditions on at most one half-side. Its sole possible change is a single deletion at depth seven. That deletion requires an edge normal to the side, so the same edge cannot cause a deletion on an adjacent side. One deleted bit can be observed in three consecutive transitions. The gap around the anchor keeps all of them on the same half-side.

## Corner costs with the local conditions

Each anchor has one of six phase labels. Its residue modulo three is fixed by $`P`$ and its remaining bit belongs to the whole side. For each choice of the four side bits, the initial intercept and the two units of degree deficit, the corner checker enumerates the occupied forest in the $`8\times8`$ corner with the two adjoining strip costs. Each corner component must reach an adjacent slice because the full path is connected and extends outside this corner. An ordinary strip transition uses the guarded degree test of the original graph. A pure transition fixes the four bits just derived and charges the true depth-seven deficit. If a depth-seven cell is occupied, write $`b`$ for its number of visible occupied neighbours and $`x`$ for the template bit at depth eight. Its true deficit $`2-b-x`$ is at least the guarded contribution $`[b=0]`$ on every admissible step. For a vacant cell both contributions are zero. The corrected reduced weights, which add seven times this difference, are nonnegative. Since $`D=2`$ already exhausts the true deficit of the path, the two conventions charge the same deficit along an actual candidate. Taking the minimum over the three starting intercepts and all allocations gives the following table.

| Maximum number of corners allowed two ordinary half-sides | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| $`n\equiv2\pmod6`$ | 120 | 116 | 114 | 112 |
| $`n\equiv5\pmod6`$ | 118 | 114 | 114 | 112 |

For $`n\equiv2\pmod6`$, (1) requires $`U\ge1`$ and exactly $`U`$ distinct affected corners. A close pair would leave too few affected corners. Each affected corner therefore has one pure half-side and at most one affected half-side. Recomputing the corner cost in both orders, ordinary/pure and pure/ordinary, uses 110 mixed prices. Among allocations that had passed (1) in the preceding table, the new minima for $`U=1,2,3`$ are respectively $`120,114,114`$. The respective thresholds are $`116,114,112`$. The $`U=2`$ case retains 108 allocations, 54 for each of two starting intercepts.

For an affected half-side, impose the isolated-edge rule on the three observed depth-seven bits and use the template value at depth eight. The only optional deletion has vacancy phase $`\phi=2`$, since its depth-eight neighbour must be vacant. Add one binary allowance to the six-phase shortest-path calculation, charging a deletion when its column is the middle slice. Keep the existing integer degree-deficit allowance. Start at each critical anchor at cost zero, relax the nonnegative reduced costs to their fixed point, and then take the original six ordinary end transitions. Truncating reduced distances above 25 preserves their lower-bound property. Allowing an unused deletion and leaving an adjacent slice outside the central run uncharged both give valid lower bounds. Combine the resulting cost with the opposite pure half-side and run the same corner-forest enumeration. Among the remaining allocations the 34 requisite prices give minimum 126, exceeding 114. This exhausts $`U=0,1,2,3`$ in residue two. The construction attaining 33 now proves the formula.

For $`n\equiv5\pmod6`$, $`U=3`$ also requires three distinct affected corners. The mixed bound is 114 against 112. For $`U=1`$ the single-deletion bound is 118 against 116. For $`U=2`$ affecting two distinct corners, the two marks must be separated, and the single-deletion bound is 126 against 114. It remains to treat two marks assigned to one corner.

## Two edges assigned to one corner in residue five

Only the corner of local phase $`(-1,2)`$ allows (1) with both adjoining half-sides ordinary and the other three corners pure. There are 64 surviving allocations. In coordinates increasing from that corner along its two grid edges, $`P`$ has vacancies at $`x+y\equiv2\pmod3`$. Impose the single-deletion condition on just one half-side and use the ordinary price on the other. For each order the total charge is at least 116. With both single-deletion prices it is at least 118. Hence a candidate at threshold 114 must violate the single-deletion condition on both half-sides.

If the two marked edges were more than 20 apart in minimum endpoint distance, their forbidden rectangles with collars would still be disjoint, and each local test above could meet at most one source. Each discrepancy would then require its own actual edge between depths seven and eight. If one half-side had two deletions, these would use both edges at tangential coordinates at least 13. Seen from the adjacent grid side, its whole depth-ten line of window centres would be good, and outward recovery would make its half-side pure. If each half-side had at most one deletion, both would satisfy the single-deletion condition. Thus a pair of marked endpoints has distance at most 20.

More generally, if every marked endpoint had $`x\ge13`$, the depth-ten line parallel to the left side would be good and that half-side pure. The analogous conclusion holds for $`y`$. Therefore each axis has a marked endpoint of coordinate at most 12. The two unit edges have combined coordinate span at most 22 on either axis, so all their coordinates are at most 34. Each uncharged edge is incident to $`R`$, so all endpoint coordinates are at least seven. Both edges lie in $`[7,34]^2`$.

There are 1,458 unit edges in this box incident to $`x,y\ge8`$. Of their unordered pairs of distinct edges, 106,221 satisfy the two coordinate minima and the distance bound. Fix the endpoints as vacant. A centre whose horizontal or vertical coordinate is more than two from all corresponding endpoint projections belongs to a full good line, so its window is fixed to $`P`$. On $`[8,44]^2`$ impose

```math
2X(v)+\sum_{w\sim v}X(w)=4-m(v),
```

where $`m(v)`$ is the endpoint multiplicity at $`v`$ of the two marked edges. On the exposed seventh row and column use the upper bound $`4-m(v)`$ with the visible neighbours. These are necessary inequalities both for an occupied cell of degree at most two and for a vacant cell with at least $`m(v)`$ vacant neighbours. Binary propagation leaves 74 pairs. In every one, the remaining domains force at least one of the two half-sides to satisfy the single-deletion condition. The checker inspects tangential positions 13 through 41 at depth seven and 14 through 41 at depth eight. At position 13 the phase makes $`(13,7)`$ vacant. From position 14 onward the depth-eight test also checks that every allowed deletion has a vacant template neighbour. At larger positions the complete good lines starting at $`t-4\ge38`$ give the usual outward recovery, since the two edges have coordinates at most 34. Thus all 74 pairs contradict the bound 116 and $`U=2`$ is excluded.

It follows that $`U=0`$ for every residue-five path attaining $`Q=36`$ in the stated range. Every window centred in $`J^2`$ is now good. Their union is $`[9,N-9]^2`$, proving the claimed pure core. The bound $`n\ge559`$ used for both congruences is sufficient for the four protected anchors. On a smaller board where the preliminary phase bounds hold, the same corner argument applies whenever four anchors can be certified at positions $`115\le t\le N-115`$ with the stated clearances. The first admissible sizes supplied by the uniform block count are 560 and 563, respectively.

## Reproducing the finite checks

The certificate enumerates the two units of degree deficit over twelve positions, the incoming strip, outgoing strip and corner interior at each of the four corners. There are $`\binom{13}{2}=78`$ allocations. For each of three starting intercepts it tries all sixteen choices of side bits. A corner with strip deficits $`i,j`$ and corner deficit $`z`$ uses entry $`z`$ of its table, less $`7(i+j)`$ to remove the strip surcharge. One implementation reads the four local phases from the physical square coordinates. The tables for the initial ordinary and pure conditions each have 144 triples.

Two local propagators check the same 447 single-edge cases. One uses sums of available weights, the other enumerates the 32 possible assignments to each five-variable equation. The 110 mixed tables, 34 single-deletion tables and 27 tables for two edges at one corner each have three entries. Scanning the corner after transposition exchanges the two end prices and transfers the cost of the directed seam. This verifies all $`3(110+34+27)=513`$ entries of the new tables. The separate two-edge verifier checks the 106,221 pairs directly.

In the extracted archive, `python run_certificate.py` checks the displayed minima and the one-edge and two-edge propagations. Use `python run_certificate.py --rebuild` to generate the strip profiles and recompute the corner tables in both orientations as described in the archive. [Certificate archive](verify_square_residue_two.zip) · [Original six-phase certificate](verify_square_phase.zip) · [Transposed corner enumeration](verify_square_corner_calibration.cs)
