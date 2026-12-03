# An explicit residue class for longest induced paths in square grids

**English** · [简体中文](grid-snakes-square-explicit-phase.zh-CN.md) · [Finite certificate, source archive](verify_square_phase.zip) · [Short four-corner check](verify_square_phase_table.py)

Let $`T_n`$ be the number of vertices of a longest induced path in the $`n\times n`$ square grid. Then

```math
T_n=\frac{2n^2-4n+35}{3}\qquad(n\ge181,\ n\equiv1\pmod6).
```

For example, $`T_{181}=21\,611`$. Define $`Q_n=3T_n-2n^2+4n`$. On every residue class the previous four-corner construction comes within one vertex of the maximum under the thresholds below. The earlier eventual-periodicity theorem leaves the numerical residue values open. [Eventual periodicity](https://github.com/puzi12138/math-research/blob/ce43ee5776d304ff586371c10337e9c270654bd0/proofs/grid-snakes-square-periodicity.md) · [Four-corner construction](https://github.com/puzi12138/math-research/blob/ce43ee5776d304ff586371c10337e9c270654bd0/proofs/grid-snakes-improved-corners.md)

| $`n\bmod6`$ | Minimum $`n`$ for this bound | Possible $`Q_n`$ |
|---:|---:|---|
|0, 3|85|36, 39|
|1|181|35|
|4|109|35, 38|
|2, 5|157|33, 36|

## The same interior pattern reaches all four sides

All coordinates start at zero. For a path of $`L`$ vertices let $`E`$ count vacant–vacant unit edges and vacant exterior unit sides. Edge counting gives $`Q=3L-2n^2+4n=6n-1-E`$. The degree deficits $`2-\deg`$ of the occupied cells sum to two. The four-corner construction attains $`Q=36,35,33`$ according as $`n\equiv0,1,2\pmod3`$, for $`n\ge15`$.

Traverse each side clockwise, reading eight-cell slices from the exterior inward. Its central run consists of the positions $`8,\ldots,n-9`$. For a transition $`(a,b)\to(b,c)`$, $`g`$ counts the vacant exterior side and the vacant–vacant edges within $`b`$ and across to $`c`$. The outer seven degrees are known. At an occupied eighth cell three neighbours are visible. Reject a known degree above two and add one deficit if none is visible. Write $`\delta`$ for this guarded deficit. It bounds the total true deficit in the slice from below. Reject full unit squares and deficits above two. The side graph has $`44\,631`$ states and $`709\,158`$, $`1\,682\,211`$, $`1\,917\,480`$ arcs of deficits $`0,1,2`$. These local conventions also underlie the eight-row perimeter bound. [Eight-row certificate](grid-snakes-second-term.md)

Give the arc weight $`w=2g-3+7\delta`$. Minimizing path weights from initial potential zero gives $`-12\le p\le0`$ with reduced costs $`r=w+p(\mathrm{in})-p(\mathrm{out})\ge0`$. Reserve the four $`8\times8`$ corners. Each corner counts its internal vacant–vacant edges, its two exterior sides and its outgoing seam. The incoming seam belongs to the preceding run. Write $`E_*`$ for all energy counted by these central runs and corners, and $`U=E-E_*`$. Absorb three neighbouring steps on either side into each corner. At the incoming boundary propagate $`p`$ forward three steps with weight $`w`$ and at the outgoing boundary propagate $`-p`$ backward three steps. Upper clipping both final potentials at ten only reduces the charges. For corner degree deficit $`j=0,1,2`$, the minima of twice its energy plus the two propagated boundary potentials are $`30,23,16`$. Adding $`7j`$ gives at least 30. Denote by $`S`$ the sum of $`r`$ on the middle parts of the four runs after these three steps at either end. Summing, using at most two units of deficit, gives

```math
2E_*\ge12(n-16)+120-14+S,\qquad 2U+S\le2(42-Q). \qquad (1)
```

The finite minimizations throughout this proof allow every corner of a genuine path. Read its eight columns successively with a fictitious zero exterior column. Each step chooses the next column and the neighbour of its eighth cell across the other seam, checks all eight degrees and counts its assigned unit edges. The two crossing masks on the second seam cannot have consecutive common occupied positions. At the end the two possible boundary states are known. Keeping a lower bound for unfinished suffixes allows exact branch-and-bound minimization. Full-square and degree checks suffice for all numerical tables below.

Mark the endpoints of the $`U`$ unpaid vacant–vacant edges and the two path endpoints. In $`J=[10,n-11]`$, each $`3\times3`$ window whose one-cell enlargement avoids the marks has vacancies described by $`y\equiv \sigma x+c\pmod3`$ for some $`\sigma=\pm1`$. Adjacent good windows in a full row or column have a $`2\times3`$ overlap determining their common pattern. Set $`\Delta=42-Q`$, so $`U\le\Delta`$. If $`n-20\gt 5(2\Delta+2)`$, the mark projections cannot cover all row or column coordinates of $`J`$ within distance two. A completely good row meets all completely good columns, and conversely. Thus these rows and columns share one global pattern. [The local three-cell rule](grid-snakes-local-structure.md)

On a side, use $`x`$ for the clockwise position and $`y`$ for depth. For $`14\le t\le n-15`$ more than six positions from each projected mark, the good windows at depth ten give the global pattern at depths nine and ten over $`t-4\le x\le t+3`$. At an occupied cell of known degree two, three known neighbours determine the fourth. At a vacant cell the outward neighbour must be occupied if their edge is unpaid and unmarked. Applying these rules at depths nine and eight fixes depth seven at $`t-2,\ldots,t+1`$. Applying the first rule to the occupied depth-seven cells in the two slices $`t-1,t`$ also fixes their depth-six bits.

The $`r=\delta=0`$ graph has two cyclic strongly connected components, each of size 33. After their removal its longest walk has seven arcs. In the range $`14,\ldots,n-15`$ form $`\lfloor(n-29)/8\rfloor`$ disjoint eight-arc blocks with shared end states. At most $`S`$ blocks meet a positive reduced-cost arc. A positive-deficit arc has a true endpoint at its slice. Each endpoint projection invalidates at most three blocks, as does each unpaid edge, whose endpoints project to positions at distance at most one. Indeed the potentially affected block starting positions lie in an interval of span at most 21 and are spaced by eight. Consequently at most $`S+3U+6\le3\Delta+6`$ blocks fail. When the block count exceeds this number, choose one state in a cyclic component of a surviving block on each side. Call it that side's anchor. Its two deepest bits obey the same interior pattern as the other three anchors.

It suffices to find anchors on any putative counterexample to the announced upper bounds. In the four rows of the opening table such a counterexample has respectively $`Q\ge42,38,41,39`$, because $`Q\equiv-2n^2+4n\pmod3`$. Thus $`\Delta\le0,4,1,3`$. The respective thresholds $`85,181,109,157`$ give enough blocks and good rows. For an assertion about every maximizer, the construction instead supplies $`\Delta\le6,7,9`$ in classes $`n\equiv0,1,2\pmod3`$. Corresponding sufficient side lengths for anchors on **every** maximizing path are $`229,253,301`$. The cyclic states can equivalently be computed using a potential calculated on the regular arcs alone. The sum of reduced weights on a regular cycle equals its original weight, and a nonnegative sum vanishes only when every summand vanishes.

## Six labels and a budget of two endpoint deficits

Write the side pattern as $`y\equiv\sigma x+c\pmod3`$ for vacancies. The residue for the current slice is $`\phi=\sigma x+c`$. An anchor state $`(a,b)`$ satisfies $`b_7=[7\not\equiv\phi]`$ and, when $`b_7=1`$, also $`b_6=[6\not\equiv\phi]`$. The preceding mask $`a`$ passes these checks with $`\phi-\sigma`$. On the 66 cyclic states these tests give exactly one $`(\sigma,\phi)`$ each. Each component admits labels $`u\in\mathbb Z/6`$ increasing by one on every component arc, with $`u\equiv\sigma\phi\pmod3`$. Assign the least-indexed state the representative $`0,1`$ or $`2`$ of its residue, using lexicographic mask order, then propagate and verify all arcs. Class sizes in order $`u=0,\ldots,5`$ are $`(3,5,5,9,7,4)`$ for $`\sigma=+1`$ and $`(5,3,4,7,9,5)`$ for $`\sigma=-1`$. Thus at its anchor each side has one bit $`b_k\in\{0,1\}`$ with $`u=x+\sigma c+3b_k\pmod6`$. Use the same bit on both sides of that anchor.

For each slope lift all guarded states by this six-valued label, advancing it by one on **every** arc. From anchors of matching label, minimize the sum of nonnegative $`r`$ over paths with exactly $`i`$ units of guarded deficit, $`i=0,1,2`$. Do the same toward the anchor in the reverse direction. Both distance tables may be capped above at 25. At resource zero the matching anchors have distance zero. The certificate checks each forward inequality $`D_{i+\delta}(v)\le D_i(u)+r(u,v)`$ and its backward counterpart. Thus every real path segment with the indicated resource satisfies the resulting bound, including segments of length zero. Denote the forward bound plus $`p`$ by $`F_i`$ and the backward bound minus $`p`$ by $`G_i`$. The two $`p`$ terms at an actual side anchor cancel when the half-sides are summed.

At a corner take $`x`$ along its outgoing side and $`y`$ inward. If its pattern is $`(\sigma,c)`$, the next corner has $`(-\sigma,n-1+\sigma c\bmod3)`$ by a quarter turn of coordinates. Reflect the square to make the initial slope positive. At corner $`k`$, the incoming and outgoing labels are

```math
u=n-8+\sigma_{k-1}c_{k-1}+3b_{k-1},\qquad v=8+\sigma_k c_k+3b_k\pmod6.
```

These labels satisfy $`u\equiv c_k-7`$ and $`v\equiv8+\sigma_kc_k\pmod3`$. Let $`\alpha=\lfloor u/3\rfloor`$, $`\beta=\lfloor v/3\rfloor`$ for the representatives $`0,\ldots,5`$. For a local budget $`d`$, split $`d=i+j+z`$ into the incoming and outgoing guarded deficits and the actual corner deficit. Minimize $`2E_C+F_i(\mathrm{in})+G_j(\mathrm{out})-7(i+j)`$ with $`z`$ fixed in the corner enumeration, then minimize over the splits. The following triples give the answer at $`d=0,1,2`$ in that order.

| $`(\sigma,c)`$ | $`\alpha\beta=00`$ | $`01`$ | $`10`$ | $`11`$ |
|---|---|---|---|---|
|$`(-1,0)`$|33,23,19|36,26,16|30,26,16|33,23,19|
|$`(-1,1)`$|32,26,18|33,25,19|33,25,19|34,26,18|
|$`(-1,2)`$|34,28,20|35,27,21|35,27,21|36,28,20|
|$`(+1,0)`$|35,27,21|34,28,20|36,28,20|35,27,21|
|$`(+1,1)`$|31,25,17|32,24,18|32,24,18|33,25,17|
|$`(+1,2)`$|31,25,17|32,24,18|32,24,18|33,25,17|

Sum over the four corners and minimize over the 16 side-bit choices and $`d_0+\cdots+d_3\le2`$. For the resulting minimum $`C`$, one has $`2E_*\ge12(n-16)+C`$ and $`Q_n\le(192-C)/2-1`$. The phase of the initial corner indexes the three columns. [Independent short check using only the displayed triples](verify_square_phase_table.py)

| $`n\bmod6`$ | $`c_0=0`$ | $`c_0=1`$ | $`c_0=2`$ |
|---:|---:|---:|---:|
|0|122|112|112|
|1|116|116|116|
|2|120|112|112|
|3|124|110|110|
|4|114|114|114|
|5|118|112|112|

For $`n\equiv1\pmod6`$, $`C=116`$ gives $`Q_n\le37`$. Since $`Q_n\equiv2\pmod3`$ and the construction gives 35, equality $`Q_n=35`$ follows. The other rows give upper bounds $`39,39,39,38,39`$ on classes $`0,2,3,4,5`$ after rounding.

## Excluding the top candidate for $`n\equiv2\pmod3`$

The same forward and backward calculation with three labels $`\phi`$, with all endpoint costs retained at rate seven, gives the following per-corner lower bound $`H`$ for $`2E_C+F+G+7z`$. The first three columns below give $`H`$ in order $`c=0,1,2`$. Summation yields $`Q_n\le102-\sum H/2-U`$; one may also add $`7(2-D)/2`$ to the left, where $`D`$ is the total accounted deficit. For $`n\equiv2\pmod3`$ the four-corner sums are $`132,126,126`$ according to $`c_0`$. The putative $`Q_n=39`$ requires $`U=0`$ and $`D=2`$. Thus no core cell is an endpoint and all vacant–vacant edges incident to the core $`[8,n-9]^2`$ are absent.

| slope | ordinary $`H_{0},H_{1},H_{2}`$ | $`H_{0},H_{1},H_{2}`$ if $`U=0`$, $`D=2`$ |
|---|---|---|
|$`-1`$|30,32,34|30,32,38|
|$`+1`$|34,31,31|34,32,32|

Under this equality condition the enlarged local windows in the core all obey the one template. The degree determination used above extends it out to depth seven throughout the middle of each side. In particular for $`14\le x\le n-15`$ the depth-seven cells at $`x-1,x,x+1`$ and the depth-eight cell at $`x`$ are fixed. Use these prescribed bits and compute the exact degree of the eighth cell. From the side anchor to either end, all but the last six or first six steps, respectively, obey these stricter transitions. Apply six ordinary steps at each corner end. Exact minimization gives the last column of the table. With these charges each of the three possible initial phases has four-corner sum 132, so $`Q_n\le36`$, excluding 39. For $`n\equiv1\pmod3`$ the same argument shows that $`Q_n=38`$ would require $`c_0=0`$.

The bounds use finite integer tables of size independent of the board. The source archive rebuilds the mask graphs, the lower-bound potentials and the corner tables. A separate enumeration scanned each corner in the transposed direction, correcting for the change of seam, and checked all 144 six-label resource tables. [Reproducible sources](verify_square_phase.zip) · [Independent audit](grid-snakes-phase-anchor-audit.md)
