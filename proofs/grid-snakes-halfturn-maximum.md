# The exact maximum length of a half-turn snake on an odd square

**English** · [简体中文](grid-snakes-halfturn-maximum.zh-CN.md) · [Integer verifier](verify_halfturn_maximum.py)

Let $`H_n`$ be the greatest number of cells inducing a path invariant under the half-turn of the odd $`n`$ by $`n`$ square. Set $`q=\lfloor n/3\rfloor`$ and $`B_n=2q(2n-3q-2)+5`$. Then

| $`n\bmod6`$ | $`H_n`$ | First side covered on this progression |
|---:|---:|---:|
|1|$`B_n`$|139|
|3|$`B_n-2`$|183|
|5|$`B_n+2`$|113|

The three constructions work for every odd $`n\ge17`$. The upper bounds give a common range of all odd $`n\ge179`$. For odd $`n\ge589`$, the largest diagonally symmetric snake has length $`B_n+2\mathbf{1}_{3\nmid n}`$. Thus the diagonal and the half-turn both attain the symmetric maximum precisely on $`n\equiv5\bmod6`$. On the other two odd progressions the half-turn falls two cells short. Trimming both ends gives every odd length through $`H_n`$ with the same half-turn. Every near-maximum placement fills the square at large sides, so the statement also identifies these shape symmetries up to translation. [Diagonal maximum](grid-snakes-diagonal-optimum.md) · [Symmetric maximum from side 589](grid-snakes-symmetric-maximum.md)

## Two independent corner replacements

Take the existing centrally joined construction on odd squares of side at least 17. Its lengths on the three progressions are $`B_n-8,B_n-10,B_n-6`$. It has a fixed midpoint at the centre and both endpoints two cells away. With zero-based row and column $`(i,j)`$, replace the north-west triangle $`i+j\le6`$ and its half-turn image. The table gives the occupied columns in each row of the north-west triangle, with column $`j`$ encoded as bit $`2^j`$. [Original construction and masks](grid-snakes-symmetric-centres.md)

| Row $`i`$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Old mask | 56 | 40 | 24 | 7 | 5 | 3 | 0 |
| New mask | 63 | 33 | 31 | 0 | 7 | 1 | 1 |

The occupied positions on the unchanged shell $`i+j=7`$ are $`(0,7),(1,6),(3,4),(4,3),(6,1)`$. The old data are uniform in $`n`$. Above the main diagonal, all cells of $`i+j\le7`$ have $`i\le3`$, so read the old fixed top masks $`(186,99,221,181,109,203)_{j\bmod6}`$, with the old north-west row masks $`(56,8,8,0,0,0)`$ applied on $`i+j\lt 6`$. Below the diagonal they are the half-turn image of the old arm next to the south-east corner. Only the double diagonals $`d,d+1`$ with $`d=1,4,7`$ meet this shell and its interior. All three are nonfinal bands when $`n\ge17`$. For $`d=1,7`$ the right-end trimming deletes the rotated positions $`(d,0),(d+1,0),(d+1,1)`$ and adds $`(d+2,0)`$. For $`d=4`$ the trim is at the far end. These rules give the old row and shell entries above, and the centre surgery is outside them.

The shell cell $`(0,7)`$ has no neighbour in either filling. The other four contacts pair as $`(1,6)\leftrightarrow(3,4)`$ and $`(4,3)\leftrightarrow(6,1)`$. With the old masks the two paths in the triangle have orders 7 and 7. With the new masks they have orders 13 and 5. The new paths in the indicated order of exterior contacts are

```math
\begin{aligned}
&(1,5),(0,5),(0,4),(0,3),(0,2),(0,1),(0,0),
 (1,0),(2,0),(2,1),(2,2),(2,3),(2,4),
\\ &(4,2),(4,1),(4,0),(5,0),(6,0).
\end{aligned}
```

The lists show all adjacencies, including those to the shell. Transposing these two lists gives the southeast four-cell improvement of the earlier unrestricted construction with initial phase zero. Here its interface occurs at both opposite corners of the centrally joined snake. Each replacement gains four cells and preserves the same two exterior connections. The two triangles and their shells are disjoint for $`n\ge17`$. Applying the half-turn pair of replacements gains eight cells and preserves a single induced path. [Earlier four-corner patch](grid-snakes-improved-corners.md)

## A central cost for a putative longer path

Write $`h=(n-1)/2`$ and $`R=3L-2n^2+4n`$. Every nontrivial half-turn reverses a noncollinear path and fixes its middle cell, because on an odd square the rotation interchanges no two adjacent cells. Any putative larger half-turn snake can therefore be trimmed in pairs down to order $`L`$ exactly two above the constructed value. On residues $`1,3,5`$ this gives

```math
R=23,15,27,\qquad L\equiv3\bmod4 .
```

Let $`E`$ count vacant-vacant edges and vacant exterior sides, so $`E=6n-1-R`$. Let $`U`$ count the unpaid edges in the guarded eight-layer corner bound and $`S`$ its nonnegative middle-run slack. The ordinary three-step corner prices give $`2U+S\le2(42-R)`$. If both endpoints have board depth at least eight, the entire charged frame has zero degree deficit. Restoring the 14 previously reserved for its two possible endpoint deficits gives $`2U+S\le2(35-R)`$. All vacant edges wholly inside the eight-layer core are unpaid. [Three-step corner accounting](grid-snakes-square-explicit-phase.md)

Use concentric square rings centred at $`(h,h)`$. A vacant core edge and its half-turn image forbid at most six candidate radii $`r`$ if the radii of their endpoints must avoid $`[r-2,r+2]`$. Indeed the two endpoints of an edge have equal or adjacent maximum-coordinate radii, and rotation gives the same radii. No board edge is fixed. The two path endpoints forbid at most a further five radii in total. Provided $`h\ge r+10`$, every $`3`$ by $`3`$ window centred on the radius-$`r`$ ring, enlarged by one cell on all sides, lies in the eight-layer core. In this situation the local template proof uses only vacant-vacant edges with both ends in the enlarged window and the absence of path endpoints there. Adjacent good windows give the same template by overlap. Thus a permitted radius yields a common template on the ring and the adjoining layers. [Local template proof](grid-snakes-local-structure.md)

First suppose the endpoints have depth at most seven. Their radii are at least $`h-7`$ and they do not obstruct any radii under consideration. For $`\Delta=42-R`$ there are at most $`\lfloor\Delta/2\rfloor`$ half-turn pairs of vacant core edges. Among

```math
3\le r\le3+6\lfloor\Delta/2\rfloor
```

there is a permitted radius. The three upper ends of this interval are $`57,81,45`$. The stated side onsets ensure $`h\ge r+10`$. The half-turn preserves the ring template and forces its central diagonal to be vacant. Each infinite occupied staircase meeting the box uses two cut edges, and half-turn exchanges distinct staircases. The occupied cut thus has size divisible by four. Each of the actual path's arms from the centre takes half of these cut edges and ends inside the box. This contradicts the assumed shallow endpoints. [Cut-parity lemma](grid-snakes-symmetric-centres.md)

The endpoints now have depth at least eight. Use $`\Delta_0=35-R`$ and forbid the five additional radii for the endpoint pair. The maximum permitted search radii $`8+6\lfloor\Delta_0/2\rfloor`$ are $`44,68,32`$ on the three progressions. The same argument produces a clean ring enclosing both endpoints.

Within this ring let $`e`$ be the number of vacant-vacant edges, extending by the ring template outside. Removing the defect by restoring the template subtracts exactly $`e`$ from the whole-board energy. Let $`D_0,D_1`$ count the losses of occupied cells from the infinite template to the actual extension on the centre checkerboard colour and on its other colour. The centre switches from vacant to occupied, so $`D_0`$ is odd and $`D_1`$ is even. The degree counting identity gives $`3(D_0+D_1)=e+1`$. Since $`L\equiv3\bmod4`$, both arms have odd edge length and the endpoints have the other colour. Comparing the changes in the two degree sums gives $`2D_0=2D_1+2`$, hence $`D_0+D_1\equiv1\bmod4`$ and $`e\equiv2\bmod12`$. The established central-edge lemma excludes $`e=2`$ on every such half-turn ring, giving $`e\ge14`$. [Exclusion of two central edges](grid-snakes-symmetric-centres.md)

## The remaining boundary charges

Restore the template inside the ring. The resulting configuration has no degree deficit anywhere. It has no filled unit square, since it agrees with the former configuration across a whole collar and with the template farther inside. The boundary inequalities use precisely these local conditions and apply to its collection of cycles. The whole charged frame and its neighboring slice retain their original masks. Each local corner or side forest read by the bound is therefore the restriction of the original induced path. Its whole-board energy is $`E'=6n-1-R-e`$. Writing $`U',S'`$ for the unpaid energy and slack, the zero-deficit three-step inequality gives

```math
2U'+S'\le 2(35-R-e).
```

For $`R=23`$ and $`27`$ the right side is negative. For $`R=15`$ it gives $`U'\le6`$ and $`3U'+S'\le18`$.

In this last case the marked ends of the unpaid edges exclude at most $`10U'`$ column positions from whole good core lines. Since $`n-20\gt 20U'`$ at the stated onset, there are a good column and its good half-turn image. A good row meets every good column, forcing the same phase on these lines. It is invariant under half-turn, with vacant intercept zero after reflecting the board to positive template slope. Each side has $`\lfloor(n-29)/8\rfloor`$ candidate eight-step phase-anchor blocks. Each unpaid edge forbids at most three and positive slack invalidates at most $`S'`$ more. There are no endpoints. For $`n\ge183`$ there are at least 19 blocks per side, so all four anchors exist. On $`n\equiv3\bmod6`$ the four phase-zero corner charges total at least 136, with both positive-slope corners at 34 and both negative-slope corners at 34. Using $`E'`$ gives

```math
R\le95-\tfrac12\,136-e\le13 ,
```

contradicting $`R=15`$. This proves the upper bounds, including the stated onsets. The exact integers and the complete replaced paths on odd sides through 201 were checked separately. [Corner table and anchors](grid-snakes-square-explicit-phase.md) · [Finite verification](verify_halfturn_maximum.py)

Run `python verify_halfturn_maximum.py --limit 201` to check all odd boards from 17 through 201 and the onset arithmetic. This verifier uses the Python standard library. [Download the verifiers and their dependencies](grid-snakes-count-certificates.zip)
