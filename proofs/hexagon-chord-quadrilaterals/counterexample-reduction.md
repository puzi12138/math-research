# A five-dimensional reduction for a possible hexagon counterexample

**English** · [简体中文](counterexample-reduction.zh-CN.md) · [Local maximum at the affine-regular hexagon](local-maximum.md) · [Topics](../../README.md)

Let $`P`$ be a convex hexagon with exactly six extreme points. A chord joins two of its vertices. Write $`q_{\mathrm{ch}}(P)`$ for the least area of a convex polygon containing $`P`$ with at most four sides, each parallel to a chord of $`P`$. The ratio $`R(P)=q_{\mathrm{ch}}(P)/|P|`$ is affine invariant. Vígh’s chord conjecture predicts $`R(P)\lt\kappa=3/\sqrt5`$ for every such hexagon. [Vígh, Definition 2.1 and Conjecture 2.2](https://arxiv.org/html/2610.08168v1#S2)

**Theorem.** If a hexagon satisfies $`R(P)\ge\kappa`$, then a hexagon maximizing $`R`$ among all six-vertex hexagons exists. One such maximizer has at least one of the following properties.

1. Two distinct unoriented chords are parallel.
2. Two optimal circumscribed quadrilateral candidates have the same area at the maximizer, and their rational area functions are distinct on a neighborhood of it.

Fix three ordered vertices by an affine normalization. Existence of a counterexample then reduces to a finite union of proper algebraic sets in six real coordinates. Their dimensions are at most five. The equations for parallel chords have degree at most two, and the equations for tied areas have degree at most eighteen. The theorem includes a possible equality $`R(P)=\kappa`$. The strict inequality on these sets remains open.

## Attainment and the degenerating boundary

Translate each side of a containing polygon inward to support $`P`$. There are at most fifteen chord directions, with two oriented supports for each. The minimum is therefore attained among the bounded intersections of three or four of these supporting half-planes. An optimal polygon has four effective sides. Indeed, a containing triangle has a vertex outside $`P`$. Intersecting it with the inward half-plane of an edge of $`P`$ that strictly separates this vertex cuts off positive area and leaves at most four sides.

For a sequence of hexagons, send a largest-area vertex triangle of each to the triangle with vertices $`(0,0),(1,0),(0,1)`$. The area of the triangle formed by any vertex and two reference vertices is at most $`1/2`$. In particular all vertices lie in $`[-1,1]^2`$. The reference triangle stays inside every hexagon, so the limiting area is positive. This also bounds $`R`$ uniformly, since the square uses two chord directions. After taking a subsequence the six labeled vertices converge and their convex hulls converge to a polygon $`K`$.

We claim that a sequence with $`R(P)\ge\kappa`$ cannot converge in these coordinates to a polygon with at most five extreme points. Suppose first that $`K`$ has at most four extreme points, or that it is a pentagon other than an affine image of a regular pentagon. In the first case use $`K`$ itself. In the second case the pentagon theorem gives a containing chord quadrilateral of area strictly below $`\kappa|K|`$. [Hong, Ismailescu, Kwak and Park, in Vígh’s Theorem 3.1 and Corollary 3.2](https://arxiv.org/html/2610.08168v1#S3)

In either case choose such a polygon for $`K`$ with its sides moved to support. For each chord supplying a side direction choose converging vertices of the hexagons at the two distinct limiting endpoints. Both the oriented unit normals and the corresponding support values converge. To see area convergence, use an interior point of $`K`$ as origin. For support inequalities $`n_j\cdot X\le h_j`$, the reciprocal radial length in a unit direction $`u`$ is

```math
\frac1{\rho(u)}=\max_j \frac{n_j\cdot u}{h_j}.
```

The limiting support values are positive, and the maximum has a positive minimum on the unit circle because the limiting intersection is bounded. The reciprocal radial lengths, and hence the radial lengths, converge uniformly. The resulting candidate areas converge to their strictly subcritical limit.

If $`K`$ is affine-regular with five vertices, Schubr’s Theorem 1.1 gives the strict bound for all sufficiently close genuine hexagons. In detail, put the origin at the center of a disk of radius $`a\gt0`$ contained in $`K`$. At Hausdorff distance $`\delta\lt a`$ the support functions differ by at most $`\delta`$, giving

```math
(1-\delta/a)K\subseteq P\subseteq(1+\delta/a)K.
```

Thus Schubr’s distance to the family of affine-regular pentagons tends to zero. His estimate for chord quadrilaterals bounds $`\kappa-R(P)`$ below by a positive constant times this distance, which is positive for a genuine hexagon. This excludes the last possible boundary limit. [Schubr, Theorem 1.1, p. 2](https://research.luminaryoddities.org/strict-local-maximum-kuperberg-quadrilateral-ratio-chord-quadrilaterals-hexagons/v/1/files/Kuperberg_Quadrilateral_Ratio_Chord_Quadrilaterals.pdf#page=2)

At a genuine hexagon $`R`$ is continuous. Transporting an optimal candidate as above gives upper semicontinuity. For the reverse bound, nearby optimal polygons contain a common disk of radius $`a\gt0`$ and have bounded area. A point at distance $`L`$ from the disk center spans a triangle of area $`aL`$ with its perpendicular diameter, so all these polygons are uniformly bounded. Take a convergent subsequence with fixed chord labels. Every positive-length side of the limiting polygon retains an allowed direction, since the limiting chord endpoints are distinct. Its area is at least the optimal area at the limit, giving lower semicontinuity.

Let $`r=\sup R`$. If $`r\gt\kappa`$, take a maximizing sequence with ratios at least $`\kappa`$. Boundary exclusion and continuity give a maximizer. If $`r=\kappa`$, the assumed counterexample already attains the supremum.

## Marking an optimal quadrilateral

Consider all pairs $`(P,Q)`$ with $`R(P)=r`$ and $`Q`$ optimal. Keep cyclic vertex labels and normalize **a largest vertex triangle of $`Q`$** to the same reference triangle, allowing every choice in case of ties. All vertices of $`Q`$ and $`P`$ lie in a fixed bounded set, and $`|P|=|Q|/r\ge1/(2r)`$. The set of marked pairs is compact. In a convergent subsequence the positive-area limit of $`P`$ still has six extreme points by the boundary argument. That argument applies in any bounded normalization with positive limiting area. Continuity of the optimum and the limiting side directions give an optimal limit $`Q`$. The triangle-cutting argument ensures its four vertices remain extreme, and the selected triangle remains largest. Consequently we can choose a marked pair maximizing the second quantity

```math
\Phi(P)=\sum_{i=1}^6\|P_i\|_2^2 .
```

Suppose at this pair no two distinct chords are parallel. For any oriented source chord, its supporting vertex is locally fixed. A support containing two vertices is the line of their common edge, and that edge itself must be the source chord. Its two endpoints keep supporting there. For an optimal quadrilateral, the four consecutive line intersections are nondegenerate, with the other inequalities strict at each corner. Its side labels and contact vertices therefore give a rational area function on a neighborhood.

Only labels already optimal at $`P`$ can give minima sufficiently near $`P`$. Otherwise a sequence of new minimizers would have a subsequence with the same labels. The disk and area bounds above give a limit, which is optimal at $`P`$ and has four effective sides. Those labels were thus already optimal. If property 2 also fails, all the finitely many active area functions agree identically on a common neighborhood. The chosen labels of $`Q`$ consequently remain optimal throughout that neighborhood.

## A two-sided deformation with the same optimum

For each side of $`Q`$ fix its supporting line, the line of its source chord, and one vertex of $`P`$ at which it supports. This places the two source endpoints on one fixed line and the contact on a parallel fixed line. If the support contains a whole edge, the two contacts are already the two source endpoints. All other support inequalities are strict. Preserving the stated incidences in a sufficiently small motion therefore keeps the same $`Q`$ optimal and $`P`$ strictly convex with six vertices.

If some vertex is constrained in at most one direction, move just that vertex both ways along its permitted line, choosing any line if it is unconstrained. The polygon area is affine in the motion parameter by the signed polygon area formula. Henceforth suppose each vertex is constrained in at least two distinct directions. The four sides supply at most twelve vertex-direction incidences and the six vertices require at least twelve. Equality forces each vertex to have exactly two distinct directions and every side to have three distinct vertices as its two source endpoints and its contact. The four source directions are distinct. Parallel sides of $`Q`$ would have to use the same source chord and repeat a direction at its endpoints.

The four contacts are distinct as well. If two sides touch the same vertex, they form a corner of $`Q`$ there. Replace their inward wedge by the wedge of the two incident edges of $`P`$ at that point, keeping the other two supporting lines. The new wedge is contained in the old one. A strict inclusion saves positive area near the corner, where the other two inequalities are strict. Equality of the wedges puts the two sides of $`Q`$ on edges of $`P`$, forcing each source chord to be that same edge and contradicting the three distinct vertices per side.

If a source chord is a diagonal, translate just its line parallel to itself. Each of its endpoints moves on its other fixed, nonparallel constraint line, hence affinely in the translation parameter. Every other vertex stays fixed. These endpoints are nonadjacent, so no term of the signed polygon area formula contains two moving vertices. This again gives a nonconstant, two-sided affine motion of the vertices with $`Q`$ fixed and $`|P|`$ affine.

It remains to rule out four source chords that are all edges of $`P`$. Each contact then occurs once as a source endpoint, while each of the two vertices with no contact occurs twice. Thus each of these two vertices joins two selected edges. Let $`n_0,\ldots,n_3`$ be the outward normals of the selected edges in cyclic order. The normals of $`Q`$ are $`-n_j`$, since a contact is distinct from its source endpoints. Boundedness of $`Q`$ gives consecutive angular gaps less than $`\pi`$. No two selected normals are antipodal.

Let $`I_i=(n_i,n_{i+1})`$ be the open counterclockwise gaps, with indices modulo four. Each $`-n_j`$ lies in $`I_{j+1}`$ or $`I_{j+2}`$. Put $`b_j=1`$ in the first case and $`b_j=0`$ in the second. The two complementary two-step turns sum to $`2\pi`$, so $`b_{j+2}=1-b_j`$. The count $`c_i`$ of opposite normals in $`I_i`$ is $`b_{i-1}+1-b_{i-2}`$.

| $`(b_0,b_1)`$ | $`(c_0,c_1,c_2,c_3)`$ |
| --- | --- |
| $`(0,0)`$ | $`(1,0,1,2)`$ |
| $`(0,1)`$ | $`(0,1,2,1)`$ |
| $`(1,0)`$ | $`(2,1,0,1)`$ |
| $`(1,1)`$ | $`(1,2,1,0)`$ |

Exactly one gap is empty. Yet the two vertices with no contact give two different gaps between incident selected edges. Within either gap that vertex is the unique support point, so no $`-n_j`$ can lie in it. This contradiction rules out the last case.

In each possible case we have a nonconstant two-sided motion with $`Q`$ fixed and optimal, and $`|P|`$ affine. Maximality of $`r=|Q|/|P|`$ makes $`|P|`$ minimal at an interior parameter. It must be constant on the segment. Both ends are still maximizing pairs in the same normalization of $`Q`$. But $`\Phi`$ is strictly convex along any nonconstant affine motion of the labeled vertices, and cannot have its maximum at the midpoint. This proves the alternative in the theorem.

## Degrees of the defining equations

Normalize three ordered vertices of $`P`$ to the reference triangle. The other three vertices have six coordinates. For two chord directions $`d,e`$, parallelism is $`\det(d,e)=0`$, of degree at most two. Distinct chords have independent directions at a generic configuration, so this equation is proper whenever it has solutions.

For a support parallel to $`d`$ through vertex $`P_k`$, the line equation is $`\det(d,X)=\det(d,P_k)`$. Its coefficients on $`X`$ have degree at most one and its right-hand side degree at most two. Each consecutive line intersection therefore has coordinate numerators of degree at most three and a determinant denominator of degree at most two. Use the product of the four determinants as the common denominator in the signed area formula. Each summand uses two intersections, so its numerator has degree at most $`3+3+2+2=10`$. The denominator has degree at most eight. Equating two such areas and clearing denominators gives degree at most $`10+8=18`$.

The nonidentity condition ensures a nonzero polynomial after normalization. Indeed, undoing the affine normalization scales both areas by the same determinant factor. There are finitely many choices of source chords, contact vertices and cyclic orders. Each resulting nonzero polynomial has real zero set of dimension at most five in this six-dimensional chart.
