# The exact maximum length of a diagonally symmetric square-grid snake

**English** · [简体中文](grid-snakes-diagonal-optimum.zh-CN.md) · [Independent corner verifier](verify_diagonal_reflection.py)

Let $`T_n^{\rm diag}`$ be the largest number of cells in an induced path on the $`n\times n`$ grid invariant under reflection across a board diagonal. Write $`q=\lfloor n/3\rfloor`$ and $`B_n=2q(2n-3q-2)+5`$. Then

```math
T_n^{\rm diag}=B_n+2\mathbf{1}_{3\nmid n}\qquad(n\ge733).
```

Every placement attaining this bound has its unique middle cell among the first eight diagonal cells from one of the two ends of its reflection axis. Since the unrestricted four-corner construction has length $`B_n+6+\mathbf{1}_{3\mid n}`$, the gap is at least seven cells if $`3\mid n`$ and at least four cells otherwise. [Unrestricted construction](grid-snakes-improved-corners.md)

## A reflected construction

Use coordinates $`0\le i,j\le N=n-1`$, and set $`L_0=n-2`$. In $`D_{L_0}=\{(x,y)\in\mathbb Z_{\ge0}^2:x+y\le L_0\}`$ take the diagonal arm starting at $`(0,L_0)`$. Its bands have sums $`t,t-1`$ with $`t=L_0,L_0-3,\ldots\ge1`$. Each successive pair of bands is joined at their alternating ends, at a cost of two cells. Map this arm to $`(i,j)=(x,N-y)`$, so it lies in $`i\lt j`$ with entry $`(0,1)`$. Its transpose lies in $`i\gt j`$ with entry $`(1,0)`$. Join the two entries through $`(0,0)`$. As the open half-boards have no common edge, the result is a diagonally symmetric induced path of $`B_n`$ cells. [Diagonal bands and their joins](grid-snakes-diagonal-family.md)

If $`L_0\equiv2\pmod3`$ replace the arm’s last two bands in $`D_5`$ by the walk `URUULUURRDRRUR` from $`(0,5)`$. If $`L_0\equiv0\pmod3`$ use `UURRUULLUURRRDRRUR` from $`(0,6)`$ in $`D_6`$. Here $`R,L,D,U`$ have increments $`(1,0),(-1,0),(0,1),(0,-1)`$, and one interchanges the two coordinates when the entry is on the other axis. At the cut $`x+y=a+1`$ for $`a=5,6`$, the preceding connector is the only occupied cell. It has only one neighbour in $`D_a`$, the retained entry. The two walks replace 14 cells by 15 and 18 by 19 respectively. Make the same replacement on the reflected arm. For the theorem it suffices to use these choices for $`n\ge15`$. They give the asserted lower bound, including the original $`B_n`$ at $`3\mid n`$. [Tail coordinates and adjacency check](grid-snakes-improved-corners.md)

## What the reflection forces

It suffices to bound a reflected path of length at least the construction. An isometry fixing the vertices of a noncollinear path pointwise is the identity. Diagonal reflection must therefore reverse the path. It cannot interchange the ends of a grid edge: a cell outside the diagonal moves in both coordinates. Hence the length $`L`$ is odd, and the path has exactly one occupied diagonal cell, its unique middle vertex. The two endpoints are exchanged. In either of the $`8\times8`$ corners at the ends of the diagonal, the sum $`j`$ of $`2-\deg(v)`$ over occupied cells is consequently 0 or 2.

Write $`Q=3L-2n^2+4n`$. The lower construction gives $`Q\ge15`$. In the four-corner accounting let $`E`$ count vacant–vacant edges and exposed unit sides of vacant cells, let $`U`$ count uncharged vacant–vacant edges, and let $`S`$ be the sum of reduced costs on the middle side runs. Thus $`E=6n-1-Q`$ and $`2U+S\le2(42-Q)`$. Mark the ends of the $`U`$ edges and the two path endpoints. There are at most $`2U+2\le56`$ marks. In the core coordinate interval $`J=[10,n-11]`$ at most five column coordinates per mark are forbidden for a row of overlapping good $`3\times3`$ windows; the same holds for rows. A complete good row meets every complete good column, fixing a common pattern of diagonal vacancies. If this pattern did not leave the main diagonal empty, it would occupy at least $`2\lfloor(n-20)/3\rfloor`$ main-diagonal cells in $`J`$. At most $`280`$ of their column coordinates could fail to have a complete good column. For $`n\ge733`$ this forces more than the single permitted middle cell. After fixing the main diagonal as the axis, its global vacancy phase must therefore be $`j-i\equiv0\pmod3`$. [Local vacancy patterns](grid-snakes-local-structure.md) · [Short side anchors and corner accounting](grid-snakes-square-explicit-phase.md)

On each side the number of disjoint eight-step blocks eligible for the anchor test before marking is $`\lfloor(n-29)/8\rfloor`$. A marked edge or a path endpoint can obstruct at most three blocks. Additional blocks with positive reduced cost number at most $`S`$. Thus at most $`S+3U+6\le3(42-Q)+6\le87`$ blocks on any side fail. At $`n=733`$ there are 88 blocks. The seven-step acyclicity test therefore supplies a recurrent state with the common interior phase on each side. This checks the use of phase-dependent corner prices at the stated threshold, including paths of the length under consideration. [Anchor and phase estimates](grid-snakes-square-explicit-phase.md)

## Charges at the two corners fixed by reflection

Use local corner coordinates $`0\le x,y\le7`$ with the incoming and outgoing seam slices at coordinate 8. Let $`E_C`$ be the corner’s vacant-edge energy: count internal vacant–vacant edges, the two exterior sides, and the outgoing seam. The incoming seam is charged on its adjoining side. Write $`Z_C=2E_C+F(\mathrm{in})+G(\mathrm{out})`$ using the matched three-phase, deficit-seven boundary prices. Each fixed corner has slope $`+1`$ and offset 0. Transposition fixes its eight-by-eight occupancy, identifies its last column with its last row, and makes the two seam masks equal. Let $`h`$ be its number of occupied diagonal cells.

| $`h`$ | Minimum $`Z_C`$ at $`j=0`$ | Minimum $`Z_C`$ at $`j=2`$ | Lower bound on $`Z_C+7j`$ |
|---:|---:|---:|---:|
| 0 | 58 | 44 | 58 |
| 1 | 40 | 26 | 40 |

The independent verifier enumerates symmetric columns directly. On choosing column $`x+1`$, its first $`x+1`$ bits are already known from transposition. Reject a filled unit square or degree above two. Check the degrees of the first seven cells of each of the first seven columns, charging their deficits immediately. At the last column append a single mask $`u`$ for both external seam slices. Each off-diagonal cell in that last column counts twice with its transposed mate in the last row, and $`(7,7)`$ counts once. If $`b`$ is the last column, the two prices used in the table are $`F(u,b)`$ and $`G(b,u)`$. Taking the minimum across all eligible masks gives exactly the four entries. This local relaxation includes every possible corner of the path. [Direct enumeration](verify_diagonal_reflection.py) · [Price data](phase_g7_25_s1_c0.bin) · [Price regeneration](diagonal_corner_prices.py)

At least one fixed corner has $`h=0`$. Their combined charge $`Z_C+7j`$ is at least $`98`$. The other two corners have slope $`-1`$ and offset $`n-1\bmod3`$, and each has charge at least $`H=34,30,32`$ on residues $`n\equiv0,1,2\pmod3`$. The bound on the four central side runs then gives

```math
2E\ge 12(n-16)+98+2H-14,\qquad Q\le102-\tfrac12(98+2H).
```

The term 14 pays seven times the total degree deficit of the entire path. The three raw upper bounds on $`Q`$ are $`19,23,21`$. As $`L`$ is odd, $`Q`$ is odd and satisfies $`Q\equiv-2n^2+4n\pmod3`$. Rounding the three bounds gives $`15,23,21`$, exactly the three values of $`Q`$ attained above. If the middle cell were outside both fixed corners, replace 98 by 116; the resulting raw bounds $`10,14,12`$ all fall below $`Q(B_n)`$. This proves the middle-cell assertion as well. [Corner phases and side summation](grid-snakes-square-explicit-phase.md)

Run `python verify_diagonal_reflection.py` alongside the supplied table and the four-corner construction verifier. To regenerate the 131,072-byte table from the public eight-row graph, run `python diagonal_corner_prices.py` with NumPy installed. The SHA-256 is `a8d85399da568c91cd65a4740a91210525b7b8d216d7b8c828683a4847d27e3f`. The corner enumeration itself uses the Python standard library.

## How many diagonally symmetric shapes attain this length?

Let $`A_n^{\rm diag}`$ count shapes of length $`T_n^{\rm diag}`$ admitting reflection across a board diagonal. Then

```math
\lim_{n\to\infty}(A_n^{\rm diag})^{1/n}=\rho^{1/6},\qquad
R(\rho)=0,\quad 60\lt \rho\lt 61,\quad
R(t)=t^4-57t^3-188t^2-164t+16 .
```

Here $`\rho`$ measures growth per six paired boundary columns. A single square has just one freely chosen triangular arm when the other arm is its mirror image.

For the lower bound take $`L_0=n-2`$ and $`m=\lfloor(n-27)/6\rfloor`$. On the two outer sides of the first arm begin at tangential coordinates $`L_0-11`$ and $`L_0-14`$ and read $`m`$ successive six-column blocks toward smaller coordinates. On either side the unchanged first and last cut state is $`A=(216,183)`$. The terminal tip replacements in $`D_5`$ or $`D_6`$ affect neither cut; when $`3\mid n`$ the original triangular tip is retained. The paired-boundary transfer has $`a_m`$ accepted fillings, each with the original number of cells, a single open component and the same entry and exit. In particular

```math
\sum_{m\ge0}a_m z^m
=\frac{1-8z-184z^2-376z^3}{1-57z-188z^2-164z^3+16z^4},
\qquad a_m=\Theta(\rho^m).
```

Reflect the entire chosen arm and join the two copies at $`(0,0)`$. The right and bottom edges are still reached by their unchanged terminal chambers or first boundary joins. Together with $`(0,0)`$ this fixes the full square as the bounding box, and $`(0,0)`$ is the unique path midpoint. A congruence between two such placements fixes that corner and the square. It is either the identity or main-diagonal reflection, both of which leave each constructed placement invariant. Hence the $`a_m`$ choices give $`a_m`$ distinct shapes of the maximum diagonally symmetric length. [Block interfaces, exact recurrence and geometric checks](grid-snakes-sector-spectrum.md)

For the upper bound the unrestricted deficit $`T_n-T_n^{\rm diag}`$ is bounded. The common-phase description gives polynomially many choices for the global template, exceptional cells, endpoints and exceptional boundary positions. Once these are fixed, specifying the cells in the half-board $`j\gt i`$ specifies the reflected half-board as well. Only the positive signed-difference sector remains, of total length at most $`n+O(1)`$, with a bounded number of cut intervals. Its weighted transfer and complete endpoint pairings give at most $`C n^K\rho^{n/6}`$ fillings for absolute constants $`C,K`$. A choice of one of the two reflection axes contributes at most a factor of two. Combining this with $`a_m=\Omega(\rho^{n/6})`$ proves the limit. [One-sector recurrence and bound](grid-snakes-sector-spectrum.md)
