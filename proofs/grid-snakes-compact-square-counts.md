# Recurrence onsets for square-grid snake counts

**English** · [简体中文](grid-snakes-compact-square-counts.zh-CN.md) · [Eight-row and arithmetic verifier](verify_compact_counts.py)

Let $`T_n`$ be the maximum size of an induced path in the $`n\times n`$ grid. For a fixed integer $`d\ge0`$, let $`M_d(n),F_d(n),S_d(n)`$ count placements with exactly $`T_n-d`$ cells, their shapes up to translation, rotation and reflection, and the shapes with a nonidentity symmetry, respectively. On $`n=6m+r`$ write $`Ea(m)=a(m+1)`$. Define

```math
Q(t)=t^2-28t-16,\qquad R(t)=t^4-57t^3-188t^2-164t+16,\qquad V(t)=(t-4)R(t).
```

If $`f,h`$ have roots $`\alpha_i,\beta_j`$, put $`P(f)(t)=\prod_{i\le j}(t-\alpha_i\alpha_j)`$ and $`C(f,h)(t)=\prod_{i,j}(t-\alpha_i\beta_j)`$. The two monic integer polynomials

```math
Z=VQ^2,\qquad D_2=P(V)\,C(V,Q)^2P(Q)^3
```

have degrees $`9`$ and $`44`$. Their root products have algebraic-integer coefficients invariant under Galois conjugation. All constant terms are nonzero. [Single-sector spectrum](grid-snakes-sector-spectrum.md) · [Integer factors](grid-snakes-square-recurrence.md)

**Theorem.** For every $`d\ge0`$, $`r\in\{0,\ldots,5\}`$ and $`6m+r\ge4136+882d`$, the following polynomials in the forward shift annihilate the indicated counts. Put $`g=57+12d`$ and $`j=31+6d`$.

|Count on $`6m+r`$|Annihilator|Order bound|
|---|---|---:|
|Placements $`M_d`$|$`D_2(E)^g`$|$`2508+528d`$|
|Symmetric shapes $`S_d`$|$`Z(E)^j`$|$`279+54d`$|
|All shapes $`F_d`$|$`D_2(E)^gZ(E)^j`$|$`2787+582d`$|

For the full sequence use the sixth power of the unit side-length shift in place of $`E`$. The same proof establishes $`T_{n+6}-T_n=8n+16`$ for every $`n\ge4136`$. For $`n\ge4136+882d`$, existence of a deficit-$`d`$ placement fixed by a specified board symmetry agrees at sides $`n`$ and $`n+6`$. These are sufficient onsets and orders.

The exact corrections on the six progressions are $`(39,35,33,39,38,36)`$ for every $`n\ge555`$. Subtracting each from 42 gives the constants below. [Exact square corrections](grid-snakes-square-residuals.md)

Write

```math
\delta_{r,d}=c_r+3d,\qquad(c_0,\ldots,c_5)=(3,7,9,3,4,6).
```

On residue $`r`$, the onset $`1490+294\delta_{r,d}`$ and exponents $`g=4\delta_{r,d}+21,\ j=2\delta_{r,d}+13`$ suffice. The corresponding onset also applies to the six-step length formula, with $`d=0`$, and to symmetry support at deficit $`d`$. [Four-corner construction and upper bounds](grid-snakes-square-explicit-phase.md) · [Residue-four construction](grid-snakes-residue-four.md)

## Projecting the core discrepancies

For a placement of size $`L\ge T_n-d`$ write $`q_0=3L-2n^2+4n`$ and $`\Delta=42-q_0`$. Let $`u`$ count unpaid vacant-vacant edges in the clockwise three-step corner accounting, and let $`S`$ be the total reduced cost in the central runs after dropping the three guarded steps at either end. The reduced costs are nonnegative integers and $`2u+S\le2\Delta`$. The four-corner construction gives $`\Delta\le9+3d`$. The exact square corrections give $`\Delta\le\delta_{r,d}`$ at the stated residue-specific onsets. [Three-step accounting](grid-snakes-square-explicit-phase.md)

Treat each unpaid edge as one object and each of the two path endpoints as another, giving $`f=u+2`$ objects. Within the square of window centers at depth at least ten, mark the Chebyshev two-neighbourhood of each object's cells. For an endpoint its marked rectangle has dimensions at most five by five. For an edge it has dimensions at most five by six or six by five. Clipping to the center array preserves connectedness. For $`n-20\gt 6f`$ the array has a wholly unmarked row and a wholly unmarked column. Adjacent unmarked windows have the same diagonal template, and all wholly unmarked lines meet one component $`G`$.

Every row of any four-connected complementary component $`A`$ contains a marked center in $`A`$. Walk along that row towards the wholly unmarked column and take the last cell before first entering $`G`$. The column argument is the transpose. If $`A`$ receives the nonempty rectangles of $`a`$ objects, its row and column spans therefore sum to at most $`11a`$. Distinct components receive disjoint sets of objects. Reflect the board if necessary to make the vacancies of the main template satisfy $`j-i\equiv c\pmod3`$. Put

```math
N=n-1,\qquad p=|j-i|,\qquad q=N-|i+j-N|.
```

Both coordinates are 1-Lipschitz for grid distance. Each coordinate of $`A`$ is covered by an interval of at most $`11a-1`$ integer positions. Each cell of an object assigned to $`A`$ is within grid distance five of a center in $`A`$. A member of its own two-neighbourhood lies within grid distance four. The other end of an edge costs at most one extra step.

At depths seven through nine and at least twenty columns from either corner, each disagreement is within six grid steps of a disagreement at depth at least ten or an object. Consider the inward neighbour $`v`$ of the target cell. If $`v`$ and its two lateral and one inward neighbour match the template, and $`v`$ is occupied and is not an endpoint, its degree two fixes its outward neighbour. If $`v`$ is vacant and the outward neighbour also is vacant, their edge is unpaid, including the seam between depths seven and eight. Otherwise pass to a deeper discrepancy or an endpoint. Each pass increases depth by at least one and costs at most two grid steps, so at most three passes suffice. Within twenty columns of a corner both coordinates lie within forty of an end of the word. [Outward recovery and folded coordinates](grid-snakes-six-step.md)

Record $`p,q`$ of every depth-seven core discrepancy and each path endpoint, and the frame scan time of any endpoint in the outer seven rings. Away from the corner regions the latter time is $`x=p+y`$ for depth $`0\le y\le6`$. Extend each of the two intervals of $`A`$ above by eleven at either end. Together they cover the cell marks arising from $`A`$ and have total length at most $`2(11a-1+22)\le64a`$. An object whose rectangle misses the center array has at most two adjacent projections in either coordinate. A radius-six buffer then costs at most twenty-eight positions across the two coordinates. Apart from the corner intervals $`[0,40],[N-40,N]`$, all cell marks are thus covered by at most $`2f`$ intervals of total length at most $`64f`$.

The stated side lengths guarantee uniqueness of the core template. The exceptional components have total area at most $`36f^2`$ since both spans of a component are at most $`6a`$. Distinct templates disagree in at least four cells per disjoint three-by-three tile, and $`4\lfloor(n-20)/3\rfloor^2\gt 72f^2`$. The diagonal perpendicular to the tracks meets each exceptional component in at most $`6a`$ cells. At least $`\lfloor2(n-20)/3\rfloor-6f\gt 1`$ occupied cells on that diagonal survive, ruling out path reversal by the perpendicular reflection. The neighbouring rectangle bound $`3T(n,n-1)\le2n^2-6n+88`$ and the lower bound $`3L\ge2n^2-4n+33-3d`$ force a full bounding square. Every remaining possible nonidentity symmetry exchanges the two sectors and preserves scan time. A noncollinear path has at most one such symmetry. [Symmetry and geometry](grid-snakes-six-step-onset.md)

## Exceptional side steps

Across the four central runs with the three-step corner guards removed, let $`b`$ count steps of positive reduced cost or positive local degree deficit. Then

```math
b\le S+2\le2\Delta-2u+2.
```

For the coefficient-seven potential the zero-cost, zero-deficit graph has $`7151`$ arcs. Its two cyclic strong components each have $`33`$ vertices and $`45`$ internal arcs. Its condensation has longest path of length $`13`$. The at most $`b+4`$ tight runs contribute at most $`13(b+4)`$ arcs external to cyclic components. With the removed steps included, at most $`14b+52`$ steps are external. Internal arcs occur in at most $`2(b+4)`$ contiguous runs since a tight walk visits each strong component at most once. Across four sides the external steps occupy at most $`2b+12`$ integer intervals. [Reconstruction and exact check](verify_compact_counts.py)

Reversing the three masks preserves feasibility and the local deficit. The total number of vacant-vacant seams in a periodic word is unchanged by reversal. An arc belongs to a cyclic tight component precisely when a zero-original-cost regular closed walk uses this arc. It follows that clockwise and folded scans recognise the same recurrent triples after reversing the requisite sides, independently of the chosen feasible potential. The verifier compares all ninety such triples under both potentials and reversal. The guards removed from the run lie within the corner intervals. [Earlier reversal and accounting argument](grid-snakes-six-step-sharper.md)

## Gaps with separate buffers

Protect every word position within forty of a cell mark or of the two corner intervals. Protect the two columns on either side of each exceptional three-mask step, together with its central column. Write $`\mathcal P`$ for this canonically determined subset of $`[0,N]`$. The preceding interval covers, enlarged by the same radii, cover $`\mathcal P`$ by at most $`k`$ integer intervals with total length at most $`w`$, where

```math
k=2f+2b+14,\qquad w=224f+22b+262.
```

The cell-mark intervals gain at most eighty positions apiece. The enlarged corners together have at most $`162`$ positions after clipping. The side intervals gain at most $`4(2b+12)`$ positions. A single covering interval may contain several separate pieces of $`\mathcal P`$.

Store the exact data of every maximal complementary interval shorter than thirty columns. For each other interval store its residue length modulo six, both sectors' actual end states and all external port pairings. Store cell labels, ordered references to their coordinate positions, the protected and short-interval data, and the order of all intervals, so that their lengths recover the coordinates. Every actual placement uniquely specifies such a description, and at fixed $`d`$ the number of descriptions is finite.

Give each variable interval any length $`\ell\ge30`$ in its prescribed residue and use the specified cut states and full pairings. The positions of all subsequent marks translate accordingly. The geometric tests use signed coordinate orders, residues and bounded differences. A neighbour moves a mark by at most one, and the depth-seven collar uses $`q=p+14`$. Every cell mark is more than forty columns away from the replaced interval. Thus the compressed tracks outside that interval keep their edges and their connections to all exposed ports. Inside the interval each actual triple is recurrent. The two-mask cut states retain the interface tests, and the two adjacent columns protecting a recorded exceptional triple preserve it explicitly. No new cell mark, endpoint or exceptional triple is introduced. Reading back the placement gives exactly the translated marks, protected components and gaps. Complementary intervals kept short retain their lengths. There is no extra equation relating different variable interval lengths. For a prescribed nonidentity symmetry, the free sector determines the reflected image in the other one. [Port matching and track contraction](grid-snakes-six-step.md) · [Canonical description](grid-snakes-square-recurrence.md)

Let $`n_{\min}`$ be the formal side length when every variable interval takes its minimum allowed length, between thirty and thirty-five. Merge touching or overlapping covering intervals. A maximal complementary interval of $`\mathcal P`$ extending outside their union must meet an entire nonempty gap between two covering components. Distinct maximal complementary intervals take distinct such gaps. Both endpoints $`0,N`$ are protected, so there are at most $`k-1`$ of these intervals. At their minimum lengths each costs at most thirty-five. The protected set and all other complementary intervals, shortened where appropriate, cost at most $`w`$. Consequently

```math
n_{\min}\le w+35(k-1)
=294f+92b+717
\le110u+184\Delta+1489
\le294\Delta+1489. \qquad (1)
```

If $`n`$ exceeds this last bound, at least one interval has six columns in excess of its minimum. Equality of full support at lengths sixteen and twenty-two propagates to all greater lengths. The given placement can therefore grow or shrink at that interval by six columns. For a six-column extension each side gains twenty-six occupied outer-ring cells, and counting the remaining template core gives total gain $`8n+16`$. Apply extension and shortening to maximizers at the two sizes to prove the length recurrence. Applying the same operations to specified-symmetry placements on both boards then proves equivalence at exact deficit. [Six-step support certificate](verify_square_six.py)

## Orders and backward propagation

Write $`m_{\min}=(n_{\min}-r)/6`$. If the variable gap lengths are $`\ell_i^0+6t_i`$, then $`m=m_{\min}+\sum_i t_i`$. The complete single-sector signature counts are annihilated by $`Z(E)`$ at every raw length at least thirty. Unrestricted sector choices have the same gap length, so one multiplies their counts termwise. Roots of multiplicities $`a,b`$ in two such factors require multiplicity at most $`a+b-1`$ for their product. This gives $`D_2`$ for the unrestricted gap. For a symmetry exchanging the sectors, the one-sector factor $`Z`$ suffices. Separate gaps contribute ordinary convolutions. [Exact multiplicities](grid-snakes-sector-spectrum.md)

For $`B=D_2`$ or $`Z`$, each gap series already satisfies its recurrence at $`t_i=0`$. It has denominator $`B^*(z)=z^{\deg B}B(1/z)`$ and numerator degree strictly less than $`\deg B`$. Using a common power $`h_0`$ at least the number of variable gaps in every description gives total numerator degree at most $`m_{\min}+h_0\deg B`$ for the contribution of any description. A finite $`h_0`$ exists at fixed $`d`$ since at most $`k-1`$ intervals extend outside the cover and all others lie in its $`w`$ positions. Sum over those descriptions realized on the stated tail with the prescribed deficit. Their offset $`L-B_n`$ stays fixed when lengths vary, and the length recurrence fixes $`T_n-B_n`$ on each residue along the tail. The resulting formal series agrees there with the actual counts. Its forward recurrence holds for $`m\gt \max m_{\min}`$, so (1) yields the stated onset.

To decrease the exponent, use a second canonical description, with a long-gap threshold exceeding thirty and every possible $`w`$ for the given $`d`$. Every variable gap must then meet the outside of the cover, so at most $`k-1`$ of them occur. This larger fixed threshold changes the finite prefix and the permissible offsets, and gives eventual exponent

```math
k-1=2f+2b+13\le4\Delta+21.
```

For a specified nonidentity symmetry each side's folded exceptional triples occur at the same times on its paired side. Two sides therefore record all exceptional times, using at most $`b+6`$ intervals. Keeping the full cell-mark cover gives eventual exponent

```math
2f+(b+6)+2-1\le2\Delta+13 .
```

On the full bounding square each symmetric shape has four placements. The fixed sets for different nonidentity symmetries are disjoint. Thus the same single-sector power applies to $`S_d`$, and $`F_d=(M_d+4S_d)/8`$ gives the product in the table. Finally put $`v=B(E)^h a`$ for the eventual smaller power $`h`$. The sequence $`v`$ eventually vanishes and already satisfies $`B(E)^{h_0}v=0`$ on the tail in (1). Since $`B(0)\ne0`$, this recurrence propagates zero backwards to that same onset. This proves the smaller orders with the earlier starting indices.

In particular the actual symmetric count on a supported residue has pole order at most $`2\delta_{r,d}+13`$ at $`\rho^{-1}`$, where $`\rho\in(60,61)`$ is the largest root of $`R`$, a simple factor of $`Z`$. The independently established lower bound from simultaneous two-window switches is $`1+2\lfloor(d-h_r)/16\rfloor`$, where $`h_r`$ is the eventual difference between the unrestricted and symmetric maxima on that residue and $`d\ge h_r,\ d\equiv h_r\pmod2`$. In particular $`h_1=4`$ and $`h_4=5`$. [Lower bound for actual pole orders](grid-snakes-recurrence-order.md)

The compact-count verifier requires Python, NumPy and SciPy. Run `python verify_compact_counts.py` to rebuild both graphs and check the numerical bounds. [Download the verifiers and their dependencies](grid-snakes-count-certificates.zip)
