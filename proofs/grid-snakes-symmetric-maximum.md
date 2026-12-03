# The exact maximum length of a symmetric square-grid snake

**English** · [简体中文](grid-snakes-symmetric-maximum.zh-CN.md)

Let $`T_n`$ be the maximum number of cells inducing a path in the $`n`$ by $`n`$ grid. Let $`Y_n`$ be the same maximum over shapes with a nonidentity symmetry, allowing translations, rotations and reflections in the definition of congruence. Put $`q=\lfloor n/3\rfloor`$ and $`B_n=2q(2n-3q-2)+5`$. For every $`n\ge1000`$,

```math
Y_n=B_n+2\mathbf{1}_{3\nmid n}.
```

A reflection in a diagonal attains the bound in every residue class. The known unrestricted construction has length $`B_n+6+\mathbf{1}_{3\mid n}`$. Consequently the number of symmetric longest shapes is exactly zero, and there are eight placements of each longest shape on its square. More generally there are no symmetric shapes of length $`T_n-d`$ for $`0\le d\le6`$ when $`3\mid n`$, or for $`0\le d\le3`$ otherwise. The finite checks at sides 11 and 12 give respectively six and zero symmetric longest shapes. [Four-corner construction](grid-snakes-improved-corners.md) · [Finite checks](grid-snakes.md)

## A symmetric competitor fills the square

It suffices to consider a snake with order $`L\ge B_n`$. Every placement in a proper bounding box fits in an $`n`$ by $`n-1`$ rectangle after a quarter-turn if necessary. The eight-row rectangle bound gives $`3L\le 2n^2-6n+88`$ there, while $`3B_n\ge 2n^2-4n+15`$. Thus any such snake spans the square. Its isometries preserve the square. It is noncollinear, so the restriction to the path is faithful: an isometry fixing all the cells fixes three noncollinear centres. Every nonidentity symmetry reverses the path. This excludes quarter-turns. [Rectangle bound](grid-snakes-second-term.md)

Write $`Q=3L-2n^2+4n`$ and $`E=6n-1-Q`$. The latter counts vacant-vacant unit edges and exterior unit sides of vacant cells. Here $`Q\ge15`$. In the guarded eight-row corner estimate let $`U`$ be the number of uncharged edges and $`S`$ the nonnegative total slack on the middle portions of the four sides. Then $`2U+S\le 2(42-Q)`$ and $`U\le27`$. Mark both ends of the uncharged vacant-vacant edges and both path endpoints, at most 56 cells. The eight-transition blocks used to find a phase anchor have eight-spaced starts. An edge and its two projections together spoil at most three blocks, as does one endpoint. Positive-degree-defect transitions already project to endpoint blocks. Positive slack spoils at most $`S`$ others. Each side therefore loses at most $`3U+S+6\le87`$ blocks. It has $`\lfloor(n-29)/8\rfloor\ge88`$ for $`n\ge733`$. The phase-dependent corner bounds apply throughout the asserted range. [Guarded corners and anchor proof](grid-snakes-square-explicit-phase.md)

Among the central $`n-20`$ rows, all but at most $`5\cdot56`$ carry a common diagonal vacancy template throughout their central span, including the adjacent rows seen by the local windows. The same holds for columns, with the same template by intersection. Applying any square symmetry leaves more than zero common good rows or columns for comparison because $`n-20\gt 2\cdot5\cdot56`$. Overlapping $`3`$ by $`3`$ windows identify the template uniquely. Horizontal and vertical reflections interchange the two slopes and cannot preserve it. After rotating the board we may take its vacant lines to be $`j-i\equiv c\pmod3`$. On a diagonal reflection axis a noncollinear path has exactly one occupied cell: the reflection preserves checkerboard colour, so it cannot interchange adjacent middle cells. The transverse diagonal would have at least $`2\lfloor(n-20)/3\rfloor-280\gt 1`$ occupied cells. The parallel diagonal would be fully occupied in all good rows if $`c\ne0`$. Thus the mirror must be parallel to the vacant lines and $`c=0`$. A half-turn also forces $`c=-c`$, hence $`c=0`$. On an even square a half-turn fixes no cell and interchanges no two adjacent cells, excluding it entirely.

## Bounds for the two possible symmetries

For a diagonal mirror, use the two fixed $`8`$ by $`8`$ corners. Their actual degree deficits are even because the endpoints are interchanged. After adding seven times the local deficit, each such corner costs at least 58 if its diagonal is empty and at least 40 if it contains the unique middle vertex. At least one is empty. The two remaining corners each cost at least $`34,30,32`$ on residues $`n=0,1,2\bmod 3`$, respectively. Debiting the two endpoints once in the four-side inequality gives the upper bounds $`Q\le19,23,21`$. The matching lower construction and both independent corner enumerations are given in the diagonal proof. [Diagonal mirror bound and construction](grid-snakes-diagonal-optimum.md)

For a half-turn on an odd square, put the origin at its centre. In the integer interval $`3,\ldots,283`$ there is a radius $`r`$ such that the maximum-coordinate distance of every marked cell from the centre avoids $`[r-2,r+2]`$: each mark forbids at most five choices. The square of radius $`r`$ and its collar lie inside the uncharged core at $`n\ge1000`$. The $`3`$ by $`3`$ windows centred along its boundary share a template, by overlap. The half-turn fixes the collar and forces its template to be vacant on the diagonal through its centre. Each infinite occupied staircase crossing this square uses two cut edges, because both its coordinates are monotone along it. The half-turn pairs distinct staircases. Hence the number of occupied cut edges is divisible by four. The half-turn pairs the two arms from the centre, so each arm crosses the cut an even number of times and ends inside. The choice of $`r`$ provides two clean layers around the cut. In particular both endpoints are absent from all four charged boundary strips.

Extend the arrangement inside this ring to the infinite lattice using its own template. Every selected vertex has degree two except the two endpoints. All vacant-vacant edges in the extension are uncharged edges of the original board. Write $`e`$ for their number, $`e_v`$ for their incidence at a vertex, $`\eta_v`$ for the endpoint indicator, and $`f(v)`$ for the actual vacancy indicator minus its value in the infinite template. Directly distinguishing a vacant and an occupied vertex gives

```math
2f(v)+\sum_{w\sim v}f(w)=e_v+\eta_v,\qquad 3\sum_v f(v)=e+1.
```

Here $`f`$ has finite support. The centre changes from vacant to occupied and every other change comes in pairs. Thus $`e\equiv2\pmod6`$.

To rule out $`e=2`$, orient the centre's occupied neighbours horizontally, and take $`x=j-i`$ after a reflection preserving this orientation if needed. The right neighbour of the centre must turn. If it is an endpoint or goes straight, the two vacant cells above and below it each touch a vacant cell above or below the centre, yielding at least four edges with their half-turn images. A turn already forces one edge and its image. Their endpoint levels $`x`$ are either $`(0,1)`$ and $`(-1,0)`$, or $`(1,2)`$ and $`(-2,-1)`$. Put $`s_t=\sum_{x(v)=t} f(v)`$ and $`h_t=\sum_{x(v)=t}(e_v+\eta_v)`$. Summing the displayed identity over a level gives $`h_t=2(s_{t-1}+s_t+s_{t+1})`$. The second alternative needs endpoints on four distinct levels to make all $`h_t`$ even. In the first the endpoints must lie on levels $`-1,1`$. Then $`h_{-1}=h_0=h_1=2`$ and the other entries vanish. The unique finitely supported solution is $`s_0=1`$ and $`s_t=0`$ elsewhere, by considering the outermost nonzero term of a homogeneous solution. But the template is vacant on level zero, so $`f\le0`$ there. This proves $`e\ge8`$.

With no endpoints in the outer frame, its four ordinary phase-dependent charges sum to $`H=136,128,132`$ on residues $`0,1,2\bmod3`$. The central edges just proved are disjoint from that charge. Thus $`2E\ge12n-192+H+2e`$, giving $`Q\le95-H/2-e\le19,23,21`$, respectively. Both remaining symmetry types have odd order $`L`$. Rounding each bound using $`Q\equiv3-2n^2+4n\pmod6`$ gives $`15,23,21`$. These are precisely the attained corrections for $`B_n+2\mathbf{1}_{3\nmid n}`$. [Phase-dependent corner charges](grid-snakes-square-explicit-phase.md) · [Attaining diagonal paths](grid-snakes-diagonal-optimum.md)

## Counting the largest symmetric shapes

Let $`C_n`$ count congruence classes of symmetric shapes of order $`Y_n`$. Let $`\rho`$ be the unique real root in $`(60,61)`$ of $`t^4-57t^3-188t^2-164t+16`$. Then

```math
\lim_{n\to\infty} C_n^{1/n}=\rho^{1/6}.
```

The diagonal construction with a freely chosen arm and its reflected copy gives at least a constant times $`\rho^{n/6}`$ classes at the attained order. Conversely $`T_n-Y_n`$ takes only boundedly many integer values, by the perimeter bound and the construction. For any such fixed deficit, a placement with a parallel diagonal mirror or a half-turn has only one independent sector in each ordinary interval. The single-sector estimate, after summing over exceptional positions, gives at most a polynomial in $`n`$ times $`\rho^{n/6}`$ placements. Taking the largest polynomial over the finitely many deficits covers all symmetric maximizers. [Counted arm and endpoint conditions](grid-snakes-diagonal-optimum.md) · [One-sector upper bound](grid-snakes-square-recurrence.md)

## Earlier sufficient bounds and every attainable symmetric length

Put $`r=n\bmod3`$ and $`C_n=B_n+2\mathbf{1}_{3\nmid n}`$. The equality $`Y_n=C_n`$ holds whenever $`n`$ satisfies the bound in its row, in particular for every $`n\ge589`$.

| $`r`$ | $`3C_n-2n^2+4n`$ | Largest $`\Delta`$ in a counterexample | Largest number of marks $`s`$ | Sufficient bound on $`n`$ | First side in this class |
|---:|---:|---:|---:|---:|---:|
| 0 | 15 | 21 | 44 | 589 | 591 |
| 1 | 23 | 13 | 28 | 397 | 397 |
| 2 | 21 | 15 | 32 | 445 | 446 |

Let $`J_n`$ be the greatest even length of a shape with a nonidentity lattice symmetry fitting in the square. For $`n\ge182`$ its exact formula is $`3J_n=2n^2-6n+j_r`$, where $`(j_0,j_1,j_2)=(42,40,34)`$. Thus $`J_n\lt C_n`$ throughout the table. Since $`C_n`$ is odd and attained by the diagonal construction, any longer symmetric competitor has length at least $`C_n+2`$. Its residual $`Q`$ is at least $`21,29,27`$ in the three rows. With $`\Delta=42-Q`$ and $`s\le2\Delta+2`$ this gives the displayed bounds. [Exact even maximum](grid-snakes-even-symmetry-exact.md) · [Diagonal construction](grid-snakes-diagonal-optimum.md)

At the three thresholds the numbers of available eight-arc blocks on each side are at least $`70,46,52`$, respectively. These exceed the corresponding bounds $`3\Delta+6\le69,45,51`$ on unusable blocks. In each row $`n-20\gt 10s`$, so enough whole good lines remain to identify the template under every symmetry. The transverse diagonal has at least $`2\lfloor(n-20)/3\rfloor-5s`$ occupied sites, at least $`158,110,122`$ respectively. In the odd-square half-turn case the required clean ring has radius at most $`5s+3\le223,143,163`$ respectively. Even the two-cell collar of the largest such ring lies inside the eight-ring core, since $`5s+5\le(n-1)/2-8`$ in every row. The earlier full-box, mirrored-corner and central half-turn arguments therefore apply with these parameters. They bound the residual of an odd symmetric competitor by $`15,23,21`$ after rounding, contradicting $`L\gt C_n`$. [Anchor bounds](grid-snakes-phase-anchor-audit.md) · [Corner and center proofs](grid-snakes-symmetric-peak.md)

For each of these board sizes, a positive integer $`L`$ occurs as the length of an intrinsically symmetric shape in the square exactly when

```math
\bigl(L\text{ odd and }L\le C_n\bigr)\quad\text{or}\quad\bigl(L\text{ even and }L\le J_n\bigr).
```

The diagonal construction attains the odd maximum. A half-turn about the center of an $`(n-1)`$ by $`n`$ box attains the even maximum. Removing one vertex from each end preserves the respective symmetry and leaves an induced path, producing all the indicated lengths down to one or two. The two maxima supply the converse. The half-turn uses the center of the shape's own box.
