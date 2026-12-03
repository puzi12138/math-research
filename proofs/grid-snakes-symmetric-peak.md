# The greatest length of a symmetric square-grid snake

**English** · [简体中文](grid-snakes-symmetric-peak.zh-CN.md)

Write $`T_n`$ for the greatest snake length in the square and $`D_n`$ for the greatest length attained by a shape with a nonidentity lattice symmetry. Put $`t=\lfloor n/3\rfloor`$ and $`B_n=2t(2n-3t-2)+5`$. Then

```math
D_n=B_n+2\mathbf{1}_{3\nmid n}\qquad(n\ge733).
```

Every longest shape is asymmetric for $`n\ge301`$. For $`n\ge733`$, $`2n\gt 76+3d`$ and $`L=T_n-d\ge1`$, a symmetric shape of length $`L`$ exists exactly when $`L`$ is odd and $`L\le D_n`$. Truncating both ends of the same diagonally symmetric maximizer gives every odd length through $`D_n`$. There is a separate exact formula for the greatest symmetric even length. [Even-length theorem](grid-snakes-even-symmetry-exact.md)

## Box, template and phase estimates

Let $`R=3L-2n^2+4n`$. For the maximum it suffices to consider $`L\ge B_n`$, so $`R\ge15`$. A shape in a proper bounding box fits the $`n\times(n-1)`$ rectangle, whose maximum satisfies $`3T(n,n-1)\le2n^2-6n+88`$. At all the onsets below the relevant shape therefore spans the square and is noncollinear. Its nonidentity symmetry reverses the path, fixing at most one cell.

In the three-step corner accounting, $`2U+S\le2(42-R)`$ for the number $`U`$ of unpaid vacant-vacant edges and the remaining nonnegative slack $`S`$. The edge ends and the two path endpoints give at most $`s=2U+2\le56`$ sources. Throughout the ten-ring core, any row or column farther than two from the projected source positions is entirely good, and all such lines share a diagonal template. At most $`5s`$ row and $`5s`$ column positions are excluded. To see invariance under an isometry, first mark only path endpoints and vacant-vacant edges wholly inside the eight-ring core; these sources form an invariant set. The component containing all clean rows and columns is invariant. Enlarging the source set to propagate the template outwards leaves clean lines meeting the original component. [Phase anchors and corner accounting](grid-snakes-phase-anchor-audit.md)

Rotate the board so the template vacancies satisfy $`j-i\equiv c\bmod3`$. A symmetry changing the slope is excluded. The perpendicular diagonal contains at least $`\lfloor2(n-20)/3\rfloor-5s`$ occupied cells on good lines, more than one in the stated ranges. The parallel diagonal reflection and the half-turn are the remaining possibilities; both negate $`j-i`$, so $`c=0`$. Both preserve checkerboard color. A reversed path with either symmetry must have odd length, and a half-turn requires odd side and fixes the occupied middle cell.

There are $`\lfloor(n-29)/8\rfloor`$ candidate eight-arc blocks on each side for finding a cyclic state matching the common template. At most $`3(42-R)+6`$ blocks are unusable. At $`n\ge733`$ and $`R\ge15`$ at least 88 blocks are available and at most 87 unusable. The phase bounds can thus be used on all four sides. [Eight-arc anchor proof](grid-snakes-phase-anchor-audit.md)

## The diagonal corners

The two corners on the reflecting line both have local phase $`(+,0)`$. Each $`8\times8`$ corner and its two adjacent slices are transposition-invariant. Exactly one axis cell belongs to the path, so at most one corner can contain it. The degree deficit $`j`$ in each corner is even because the two endpoints are exchanged. The following minima include twice the assigned corner energy and the incoming and outgoing state prices.

| Occupied diagonal sites in the corner | $`j=0`$ | $`j=2`$ | Lower bound after adding $`7j`$ |
|---:|---:|---:|---:|
| 0 | 58 | 44 | 58 |
| 1 | 40 | 26 | 40 |

A column scan with mirror constraints and an independent scan by antidiagonal orbits give the same table. The latter retains the two preceding layers, two seam masks, the occupied diagonal count and total deficit. Its terminal layer has 28,884 states. [Independent mirror-corner certificate](verify_square_mirror_corner.cs)

The two off-axis corners each contribute at least $`(34,30,32)_{n\bmod3}`$, for local phase $`(-,n-1\bmod3)`$. The total deficit allowance is two, giving $`R\le102-\tfrac12\sum H`$ with all four corner contributions $`H`$ including the deficit charge. Consequently $`R\le(19,23,21)_{n\bmod3}`$. Rounding according to odd $`L`$ gives $`R\le(15,23,21)_{n\bmod3}`$. [Phase table and orientation conventions](grid-snakes-square-explicit-phase.md)

## The cost forced at the center of a half-turn

Take concentric square boxes about the fixed cell. Some radius from 3 through $`5s+3`$ has no source within two layers of its boundary, since each source excludes at most five radii. At $`n\ge733`$ these layers are well inside the boundary strips. Overlapping three-cell windows give one half-turn-invariant template on the ring, with a vacant diagonal through the center. Each template staircase meeting the box contributes two cut edges, and the staircases are exchanged in pairs. The number of actual cut edges is thus divisible by four. One arm from the center to an endpoint contains half the cut edges, and hence ends inside the box. Both endpoints are inside, giving zero degree deficit in all four boundary scans and corners. [Local template rule](grid-snakes-local-structure.md)

Extend the box to the infinite plane with its boundary template. Let $`f`$ be the actual occupied indicator minus the template indicator. Let $`s_v`$ count degree deficit at an occupied vertex or adjacent vacant cells at a vacancy. Both have finite support. Directly comparing four neighbours gives $`(2I+A)f=-s`$, with $`A`$ the grid adjacency operator. For $`e`$ vacant-vacant edges in the extension, summing gives $`3(-\sum f)=e+1`$. The center changes from vacant to occupied and all other changes occur in pairs, so $`e\equiv2\bmod6`$.

Suppose $`e=2`$ and rotate so the path runs horizontally through the center. Its northern and southern neighbours are vacant. The eastern neighbour already meets the center, so at least one of the northeastern and southeastern cells is vacant. This produces a vacant-vacant edge and its half-turn image, exhausting the two edges. Put the center at the origin and sum with weights $`z^y`$, where $`z=-2-\sqrt3`$ and $`z+z^{-1}=-4`$. The weighted left-hand side vanishes since its multiplier is $`4+z+z^{-1}`$. The four incidences of the two vacant edges contribute $`2(z+z^{-1})=-8`$. The two path endpoints would have to contribute $`z^b+z^{-b}=8`$. This is two for $`b=0`$, negative for odd $`b`$ and at least fourteen for a nonzero even $`b`$. Hence $`e\ge8`$, all unpaid by the sides and corners.

The zero-deficit four-corner contributions total at least $`(136,128,132)_{n\bmod3}`$. The bound becomes $`R\le95-\tfrac12\sum H-e`$, again yielding $`R\le(19,23,21)`$ before odd-length rounding.

## Attainment and exclusion at the unrestricted maximum

The two congruent standard triangular arms meet through a corner and have total length $`B_n`$. If $`3\nmid n`$, each terminal cap admits the five- or six-layer one-cell gain. Making the two changes as mirror images gives a diagonally symmetric path with residual $`(15,23,21)`$, attaining every upper bound. [Cap coordinates](grid-snakes-improved-corners.md) · [Diagonal arms](grid-snakes-diagonal-family.md)

The unrestricted construction has residual at least $`(36,35,33)`$. For excluding symmetry of a longest shape use these stronger lower bounds: $`s\le14,16,20`$ and the half-turn radii are at most $`73,83,103`$ respectively. The established per-residue anchor onsets $`229,253,301`$ each leave the box well inside the board and enough wholly good rows and columns; more than one occupied site remains on the transverse diagonal. Thus every longest shape in each residue at its respective onset is asymmetric, in particular for every $`n\ge301`$. Finally $`3J_n\le2n^2-6n+91`$ for the greatest symmetric even length, while $`3(T_n-d)\ge2n^2-4n+15-3d`$. This excludes even length in the asserted range and proves the fixed-deficit criterion.
