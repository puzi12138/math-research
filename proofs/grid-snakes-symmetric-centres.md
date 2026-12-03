# The endpoints of half-turn-symmetric snakes on odd squares

**English** · [简体中文](grid-snakes-symmetric-centres.zh-CN.md) · [Integer construction verifier](verify_square_symmetric_centres.py)

Write $`T_n`$ for the largest number of cells in an induced path of the $`n\times n`$ grid, $`N=n-1`$, $`q=\lfloor n/3\rfloor`$ and $`B_n=2q(2n-3q-2)+5`$. The known bounds give $`B_n\le T_n\le B_n+23`$ for $`n\ge17`$. The midpoint of an odd path means its central vertex in path order. [Perimeter bound](grid-snakes-second-term.md) · [Staircase construction](grid-snakes-diagonal-family.md)

**Theorem 1.** Every odd square of side $`n\ge17`$ admits a snake invariant under the board half-turn, with its midpoint at the board centre and both endpoints two steps from that centre. Its length is $`B_n-8,B_n-10,B_n-6`$ for $`n\equiv1,3,5\pmod6`$, respectively. Its deficit from $`T_n`$ is at most $`31,33,29`$ in these three classes.

For every $`n\ge17`$ and $`7\le k\le n-8`$, a main-diagonal-invariant snake has midpoint $`(k,k)`$, endpoints $`(k-2,k),(k,k-2)`$ and length $`B_n-4-2a_{n\bmod6}`$, where $`(a_0,\ldots,a_5)=(2,2,4,3,1,1)`$.

**Theorem 2.** Let a noncollinear snake of length at least $`T_n-d`$ be invariant under the board half-turn about a cell $`v`$, or under a board diagonal reflection through $`v`$. Suppose $`v`$ is its path midpoint. If the distance from $`v`$ to every side is at least $`733+30d`$, the two endpoints lie within Chebyshev distance $`723+30d`$ of $`v`$. In particular the conclusion holds for the board half-turn on every odd square with $`n\ge1467+60d`$. This permits $`d=o(n)`$.

## A clean square ring

The core after deleting eight outer rings has at most $`e=71+3d`$ vacant-vacant edges. Mark the ends of those edges and the two path endpoints. The number of marks is at most $`M=2e+2`$. Each mark forbids at most five integer radii, so some $`3\le r\le5M+3`$ has no mark at Chebyshev distance $`r-2`$ through $`r+2`$ from $`v`$. The entire ring lies in the core. Every $`3\times3`$ window centred on the boundary of the radius-$`r`$ box therefore has a clean one-cell enlargement. By the three-cell rule its vacancies form one class $`j-\sigma i=c\pmod3`$, $`\sigma\in\{-1,1\}`$. Side-adjacent windows determine the same phase on their overlap. The resulting template $`P`$ occupies the whole ring at radii $`r-1,r,r+1`$. [Three-cell rule](grid-snakes-local-structure.md) · [Core energy estimate](grid-snakes-second-term.md)

The ring is invariant under the symmetry. For the half-turn, put $`l(i,j)=j-\sigma i`$. Uniqueness of the phase gives $`c=2l(v)-c\pmod3`$, so $`v`$ is vacant in $`P`$. In the reflection case only $`v`$ is selected on the axis, since the symmetry reverses path order. Three consecutive diagonal cells where the axis meets the ring are vacant. Thus a vacant line of $`P`$ coincides with the reflection axis.

Let $`Q`$ be the closed radius-$`r`$ box. Count selected edges crossing its boundary. The count agrees for the snake and the template. In the template each component inside $`Q`$ has two crossing edges, since the infinite components are bi-infinite staircases. The components inside $`Q`$ occur in exchanged pairs. An invariant finite path would have a fixed vertex or a swapped edge. The template has no fixed selected vertex, and neither lattice isometry can swap adjacent vertices. The crossing count is consequently $`0\pmod4`$.

In the actual snake precisely the component containing $`v`$ is invariant. If both true endpoints lay outside $`Q`$, every component in $`Q`$ would again have two crossing edges. The total this time would be $`2\pmod4`$. Since symmetry exchanges the endpoints, both must lie inside $`Q`$. This proves the asserted radius bound.

## The exact minimum local loss

Extend the configuration inside $`Q`$ by the infinite template outside $`Q`$. Let $`h`$ be the decrease in the number of selected cells relative to the template, and let $`e_Q`$ count vacant-vacant edges having an endpoint in $`Q`$. Replacing the interior by $`P`$ removes the two degree deficits and all $`e_Q`$ edges. For any selected set in the finite square, $`3L=2n^2+2n-E-\delta/2`$, where $`\delta`$ is the sum of $`2-\deg`$ over selected cells and $`E`$ counts vacant-vacant edges and exterior sides of vacant cells. Applying the identity before and after the replacement gives $`3h=e_Q+1`$. The occupied counts inside the box have opposite parities by symmetry, so $`e_Q\equiv2\pmod6`$.

In fact $`e_Q\ge8`$ for both symmetries. Let $`f`$ be the finite difference between the extended occupancy and $`P`$. For each selected cell let $`s`$ be its degree deficit, and for each vacant cell let $`s`$ be its number of vacant neighbours. Counting selected neighbours yields the Laurent polynomial identity

```math
(2+X+X^{-1}+Y+Y^{-1})f=-s,
```

with monomial $`X^xY^y`$ for cell $`(x,y)`$. Take $`v`$ as origin, with east and south positive, and $`z=-2-\sqrt3`$. Then $`s(1,z)=0`$.

At a half-turn midpoint the path goes straight. Choose its direction horizontal, so the north and south cells are vacant. The east neighbour has at least one vacant neighbour to the north-east or south-east. If $`e_Q=2`$, after a reflection the only vacant edges are north to north-east and south to south-west. Writing $`\pm b`$ for the endpoint ordinates gives $`z^b+z^{-b}=-2(z+z^{-1})=8`$. The values for $`|b|=0,1,2,\ldots`$ are $`2,-4,14,-52,\ldots`$, strictly increasing in absolute value. None is 8.

For the diagonal reflection take the axis $`x=y`$ and the two occupied midpoint neighbours east and south. The vacant north and west cells are adjacent to the vacant north-west axis cell. If these account for all vacant edges, the endpoints $`(a,b),(b,a)`$ with $`a\gt b`$ must satisfy $`z^a+z^b=-1-3z^{-1}=z^{-1}+z^{-2}`$. Put $`t=|z|\gt 3`$. The absolute value of such a sum belongs to $`[(1-t^{-1})t^a,(1+t^{-1})t^a]`$, and these intervals are disjoint for distinct $`a`$. Hence $`a=-1,b=-2`$. Now $`s=X^{-1}Y^{-1}(2+X+X^{-1}+Y+Y^{-1})`$, forcing $`f=-X^{-1}Y^{-1}`$. This contradicts the change of the centre from vacant to occupied. Thus both symmetries have $`h\ge3`$. The constructions below attain equality at midpoints sufficiently far from the outer boundary.

## Closing one triangular arm

Use the usual upper arm $`A`$ in the open triangle $`i\lt j`$. For $`t=0,\ldots,q-1`$ put $`d=1+3t`$ and traverse the staircase on $`j-i=d,d+1`$, starting from the top for even $`t`$ and the right for odd $`t`$. At each nonfinal end remove its final three cells and insert the boundary connector to the next band. This induced path has $`(B_n-1)/2`$ cells and both endpoints have row index below six. [Arm coordinates and joins](grid-snakes-diagonal-family.md)

Construct a cycle $`C`$ by retaining $`A`$ at rows $`i\ge5`$. For $`i\lt 5`$ select $`(i,j)`$ with $`i\lt j`$ according to bit $`i`$ of column mask $`(186,99,221,181,109,203)_{j\bmod6}`$. Replace the two end triangles $`i+j\lt 6`$ and $`i+N-j\lt 6`$ with the following row masks. The column bit is $`j`$ in the north-west and $`N-j`$ in the north-east, with bit zero the least significant bit.

| Location | Six row masks | Loss from the old arm |
|---|---|---:|
| North-west, all sizes | 56, 8, 8, 0, 0, 0 | |
| North-east, $`n\equiv0\pmod6`$ | 31, 17, 15, 0, 0, 0 | 2 |
| North-east, $`n\equiv1\pmod6`$ | 62, 3, 13, 7, 0, 0 | 2 |
| North-east, $`n\equiv2\pmod6`$ | 63, 1, 9, 7, 0, 0 | 4 |
| North-east, $`n\equiv3\pmod6`$ | 60, 7, 1, 5, 1, 1 | 3 |
| North-east, $`n\equiv4\pmod6`$ | 55, 29, 3, 2, 3, 1 | 1 |
| North-east, $`n\equiv5\pmod6`$ | 47, 25, 7, 4, 2, 1 | 1 |

Call a crossing between rows 5 and 6 a port identified by its column. In the ordinary part the old six-column masks are $`(183,109,219,182,108,216)`$ restricted to their low six bits. Both strips pair ordinary ports $`p,p+3`$ for $`p\equiv4\pmod6`$. The table gives the offsets from $`p`$ of each cap. The last column records the residues of a further path extending along the top side.

| Row | Old cap | New cap | Long path, residues mod 6 |
|---:|---|---|---|
|0| $`-4,-3,-2`$ | | $`1,2,3,4,5`$ |
|1| $`-4,-2,-1`$ | | $`0,1,5`$ |
|2| $`-4,-3,-1,0`$ | $`-2,-1,0`$ | |
|3| $`-3,-2,0,1`$ | $`-2,0,1,2`$ | |
|4| $`-2,-1,1,2`$ | $`-2,-1,2`$ | |
|5| $`-1,0,2,3`$ | $`-1,0,2,3`$ | |

Each cap is an induced path with ports $`p,p+3`$, and no two caps share a cell or an edge. The long path has no edge to any new cap. The old cap has 22 cells, the new cap 14, and each period of the long path has 8.

For $`n=30,31,32,33`$, the arms have common port pairs for $`p=10,16,22`$. The old strip also has two separate paths with single ports 7 and 28. The new strip joins those two ports. For $`n=34,35`$ the common pairs include $`p=28`$ as well. The single ports are 7 and 33, or 7 and 34, and the new strip joins them. Checking the displayed masks gives the loss in the first table. These six verifications extend to every $`n\ge30`$. Once seven columns from either end, the staircase formula gives the ordinary masks above. Right-boundary trims affect only the final two columns, and the final short staircase lies within the last seven. Increasing $`n`$ by six fixes the left end and translates the right end by six, increasing the band index by two there. Every ordinary cap has horizontal span at most seven, and the sole component running through arbitrarily many periods is the new top path. Thus one ordinary port pair is added, the terminal connections persist and the new and old strip counts both increase by 22. Closing the two former single-port paths while retaining all other pairings and the same graph in rows $`i\ge6`$ turns $`A`$ into one induced cycle. The remaining cases $`17\le n\lt 30`$ follow by direct substitution. The verifier checks every degree and global connection through $`n=101`$. [Verifier](verify_square_symmetric_centres.py)

For $`7\le k\le n-8`$, the band adjacent to $`(k,k)`$ is the ordinary pair of diagonals $`j-i=1,2`$. Remove $`(k-1,k),(k-1,k+1)`$ from $`C`$. The remaining path has endpoints $`(k,k+1),(k-2,k)`$. Its only neighbour of $`(k,k)`$ is the first endpoint. Join it to its reflected image through $`(k,k)`$. The two open half-boards have no edge between them. For odd $`n`$ and $`k=N/2`$ the half-turn exchanges the same two half-boards and supplies the alternative centrally symmetric construction. The length is $`2|C|-3=B_n-4-2a_{n\bmod6}`$. This proves Theorem 1.

## Remainder and multiplicity

Let $`H_n`$ be the largest length invariant under the board half-turn on an odd square. For odd $`n\ge3447`$, its deficit is at most 33, so the clean box above contains both endpoints. The four runs in the eight-row upper bound incur no endpoint penalty and charge none of the eight central vacant edges. Dropping the two penalties of 13 from the doubled-energy bound and then counting these eight edges gives $`3H_n\le2n^2-4n+65`$. Since the half-turn reverses the path and fixes the board centre, $`H_n`$ is odd. Therefore

```math
-4-2a_{n\bmod6}\le H_n-B_n\le16,\qquad H_n-B_n\in2\mathbb Z.
```

The four-corner calibration gives the following tighter numerical intervals. In each interval only even integers occur.

| $`n\bmod6`$ | Sufficient $`n`$ | Possible range of $`H_n-B_n`$ |
|---:|---:|---:|
| 1 | 541 | $`[-8,0]`$ |
| 3 | 589 | $`[-10,0]`$ |
| 5 | 445 | $`[-6,2]`$ |

To prove the upper bounds let $`Q=3H_n-2n^2+4n`$ and $`\Delta=42-Q`$. An upper-bound violation forces $`Q\ge23,21,27`$ and hence $`\Delta\le19,21,15`$ in the displayed order. The eight-row calibration gives $`2U+S\le2\Delta`$, where $`U`$ counts all uncharged vacant edges and $`S`$ sums the middle reduced costs. Its anchor proof applies to any path with this lower bound on $`Q`$. It excludes at most $`3\Delta+6`$ blocks on each side. The displayed thresholds equal $`24\Delta_{\max}+85`$, ensuring one usable block on every side. The marked projections exclude at most $`10\Delta+10`$ column positions in the middle array. Since $`n-20\gt 2(10\Delta+10)`$, some complete good column and its half-turn image are both good. The common bulk phase is consequently half-turn-invariant. After reflecting the coordinate system if needed, its vacant class is $`j-i=0\pmod3`$. [Anchor estimate and four-corner triples](grid-snakes-square-explicit-phase.md)

The core has at most $`U\le\Delta`$ vacant edges. The clean-ring proof now gives a radius at most $`10\Delta+13`$, with both endpoints inside. Indeed $`(n-1)/2\ge10\Delta+23`$ at the stated thresholds. Thus all side and corner deficits are zero and at least eight central vacant edges remain uncharged. Start the corner calculation at phase zero. Taking the zero-deficit entry in each of the four corners and minimizing over the 16 possible side parity choices gives total charges $`132,140,132`$ in the same order. Hence $`Q\le(192-C)/2-1-8`$, or $`Q\le21,17,21`$, contradicting each proposed violation. [Four-corner tables](verify_square_phase_table.py) · [Numerical check](verify_square_symmetric_centres.py)

The fixed-deficit regular-language proof can impose the specified half-turn. Comparing existence for the 34 possible deficits from 0 to 33 makes $`H_n-B_n`$ effectively eventually periodic on odd side lengths. The paired equal-length boundary switches apply to any bounded deficit, hence there are $`\exp(\Theta(n))`$ noncongruent half-turn snakes at $`H_n`$ and at each specified length of Theorem 1 on odd squares. [Fixed-deficit symmetric counts](https://github.com/puzi12138/math-research/blob/ce43ee5776d304ff586371c10337e9c270654bd0/proofs/grid-snakes-square-counts.md) · [Independent boundary switches](grid-snakes-extremal-entropy.md)

## Independent diagonal-reflection corner certificate

An $`8\times8`$ corner fixed by a main-diagonal reflection has identical outer masks $`U`$ across its two inner seams. Its last interior row and last interior column share a mask $`M`$. For the vacancy template parallel to the axis and vacant on it, both side labels equal 2 modulo 3. In the certified two-sided price array take the minimum over labels 2 and 5 and over the three side deficits separately, with incoming slope $`-1`$ and outgoing slope $`+1`$. These minima relax the price at every possible pair of anchor labels and endpoint budgets. [Certified side prices](square_phase_dual.xz) · [Price extraction](verify_square_mirror_prices.py)

Scan $`x+y=0,\ldots,15`$ in $`[0,8]^2`$ with $`(8,8)`$ omitted. Each layer mask equals its coordinate reversal. Upon adding a layer, settle each occupied interior cell on the preceding layer using its four now-known neighbours. Reject degree above two and every completed occupied unit square. Count every internal vacant edge at its south or east end, both exposed outer sides and the seam from $`y=7`$ to $`y=8`$. Keep the least energy at each pair of successive masks, partial $`U,M`$, total degree deficit and number of selected diagonal cells. The future checks depend only on those data. At the last layer $`M`$ and $`U`$ determine the total price $`2E_C+F(U,M)+G(M,U)`$.

There are 28,884 terminal states. For zero selected axis cells the minima at deficits 0 and 2 are 58 and 44. For one selected axis cell the minima are 40 and 26. Deficit 1 is impossible in both cases. The checker uses neither exclusion of disconnected corner components nor cost-based pruning. Run `python verify_square_mirror_prices.py`, compile `verify_square_mirror_corner.cs` with `csc /optimize+` or `mcs -optimize+`, then run the executable with `mirror_corner_prices.bin` as its argument. [Independent layer enumeration](verify_square_mirror_corner.cs) · [Two-sided price verification](verify_square_phase_profiles.py)
