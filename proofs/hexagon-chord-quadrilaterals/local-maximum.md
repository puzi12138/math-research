# The affine-regular hexagon is a strict local maximum

**English** · [简体中文](local-maximum.zh-CN.md) · [Hexagons with parallel sides](parallel-sides.md) · [Topics](../../README.md)

For a convex polygon $`P`$, let $`q_{\mathrm{ch}}(P)`$ be the least area of a convex polygon with at most four sides containing $`P`$, each side parallel to a side or diagonal of $`P`$. The ratio $`q_{\mathrm{ch}}(P)/|P|`$ is invariant under invertible affine maps. An affine-regular hexagon is an affine image of a regular hexagon. All hexagons below have exactly six extreme points.

**Theorem.** In the space of hexagons up to affine equivalence, the affine-regular hexagon is a strict local maximum of $`q_{\mathrm{ch}}(P)/|P|`$, of value $`4/3`$. Moreover, every hexagon with a nonidentity affine symmetry of order three satisfies

```math
\frac{q_{\mathrm{ch}}(P)}{|P|}\le\frac43,
```

with equality precisely for the affine-regular hexagons. The local statement allows independent perturbations of all six vertices.

Vígh observed this local maximum numerically. His conjecture for general polygons would give the strict bound $`q_{\mathrm{ch}}(P)/|P|\lt 3/\sqrt5`$ for every hexagon with six extreme points. That global hexagon problem remains open. Schubr’s local stability theorem concerns the affine-regular pentagon, and his Theorem 1.6 gives the sharp bound $`4/3`$ for hexagons with three pairs of parallel opposite sides. [Vígh, Definition 2.1, Conjecture 2.2 and numerical experiments](https://arxiv.org/html/2610.08168v1#S2) · [Schubr, Theorems 1.1 and 1.6](https://research.luminaryoddities.org/strict-local-maximum-kuperberg-quadrilateral-ratio-chord-quadrilaterals-hexagons/v/1)

## Two alternating triangles

Take the inward half-planes of every other side of $`P`$ in cyclic order. Whenever both alternating triples have bounded intersection, they give two triangles $`T,T'`$ with $`P=T\cap T'`$. The sides of the triangles alternate on the boundary of $`P`$. Thus each side of $`T'`$ cuts a corner from $`T`$, and each side of $`T`$ cuts a corner from $`T'`$.

Label the vertices of $`T`$ counterclockwise as $`V_i`$, with indices modulo three. At $`V_i`$ let $`x_i,y_i`$ be the fractions cut off along $`V_iV_{i+1},V_iV_{i-1}`$, measured from $`V_i`$. Set

```math
p_i=1-x_i-y_{i+1},\qquad
D_i=\frac{x_i}{y_i}+\frac{y_{i+1}}{x_{i+1}}-1,\qquad
v_i=x_i y_i.
```

In units of $`|T|`$, the corner removed at $`V_i`$ has area $`v_i`$. To find the corner of $`T'`$ outside the side $`V_iV_{i+1}`$, send $`V_i,V_{i+1},V_{i-1}`$ to $`(0,0),(1,0),(0,1)`$. At height $`Y`$, the two cutting lines incident to the retained part of the base have horizontal coordinates

```math
x_i-\frac{x_i}{y_i}Y,\qquad
1-y_{i+1}+\left(\frac{y_{i+1}}{x_{i+1}}-1\right)Y .
```

The retained base has length $`p_i\gt0`$. The distance from the first line to the second, measured with sign in the horizontal direction, is $`p_i+D_iY`$. Their intersection is the vertex of $`T'`$ below this base, so $`D_i\gt0`$ and the height of the outer corner is $`p_i/D_i`$. Its area relative to $`T`$ is $`u_i=p_i^2/D_i`$. Summing the three disjoint corners on each side of the intersection gives the six-parameter identities

```math
S=\frac{|P|}{|T|}=1-\sum_i v_i,\qquad
\frac{|T'|}{|T|}=S+\sum_i u_i .
```

## The order-three family

An affine map of order three fixes the average of any orbit. After taking this fixed point as origin and averaging an inner product over the group, a nonidentity symmetry of order three becomes a rotation through $`120^\circ`$ or its inverse. It shifts the six sides by two or four places. Each alternating triple of outward normals now consists of three equally spaced directions, so both triangles are bounded.

Choose the smaller triangle as $`T`$. Symmetry gives $`x_i=x,\ y_i=y`$ at every vertex. Write $`s=x+y\lt1`$, $`t=xy`$ and $`D=x/y+y/x-1`$. From $`|T'|\ge |T|`$ and the area identities,

```math
(1-s)^2\ge tD=s^2-3t,\qquad
4\sqrt t\le 2s\le 1+3t.
```

Hence $`(1-\sqrt t)(1-3\sqrt t)\ge0`$. Since $`\sqrt t\le s/2\lt1/2`$, we have $`t\le1/9`$. Keep the three sides of $`T`$ and any one cutting line. The resulting chord quadrilateral has area ratio

```math
\frac{1-t}{1-3t}\le\frac43.
```

Equality requires $`t=1/9`$, whence $`s=2/3`$ and $`x=y=1/3`$. Trisecting the sides of an equilateral triangle and cutting off its three tips gives a regular hexagon. Applying an affine map gives the equality shape for any $`T`$. The exact minimum at this shape is verified below.

## Six candidates for an arbitrary perturbation

At a regular hexagon both triangles are bounded and all six edge segments have positive length. These are open conditions. Fix the labels and map $`T`$ to a reference triangle. The six fractions $`z=(x_i,y_i)_{i=1}^3`$ give local coordinates near $`z_*=(1/3,\ldots,1/3)`$. Indeed, the six division points determine the six vertices, and intersections of the supporting lines recover the labeled triangle and the fractions continuously. Forgetting the finite choice of labels preserves strict local maximality.

From $`T`$, keep the cutting line at the third corner and fill back the corners $`i,j`$. From $`T'`$, fill back any two of its three outer corners in the same way. All six quadrilaterals use supporting lines of original sides. Their areas in units of $`|T|`$, less $`4S/3`$, are the six functions

```math
F^v_{ij}=v_i+v_j-S/3,\qquad
F^u_{ij}=u_i+u_j-S/3
\qquad (1\le i\lt j\le3).
```

At $`z_*`$ we have $`p_i=1/3,\ D_i=1,\ u_i=v_i=1/9,\ S=2/3`$. All six functions vanish there and are smooth nearby. It suffices to make one of them strictly negative.

**First variations.** For a displacement $`w=(\alpha_i,\beta_i)_{i=1}^3`$, let a prime denote the derivative at $`z_*`$ in direction $`w`$. We have $`p'_i=-\alpha_i-\beta_{i+1}`$ and $`D'_i=3(\alpha_i-\beta_i-\alpha_{i+1}+\beta_{i+1})`$. Thus

```math
v'_i=\frac{\alpha_i+\beta_i}{3},\qquad
u'_i=-\alpha_i+\frac{\beta_i}{3}+\frac{\alpha_{i+1}}3-\beta_{i+1}.
```

In particular $`\sum_i u'_i=-2\sum_i v'_i`$ and $`S'=-\sum_i v'_i`$. Each corner occurs in two pairs, so the six derivatives $`F'`$ sum to zero. If all six vanish, the three equations of type $`v`$ imply $`v'_i=S'/6`$ for every $`i`$. Summing gives $`S'=-S'/2`$, whence $`S'=v'_i=0`$ and $`\beta_i=-\alpha_i`$. The three equations of type $`u`$ then give $`u'_i=0`$. The derivative formula reduces to $`u'_i=4(\alpha_{i+1}-\alpha_i)/3`$. Thus the common kernel is exactly the line $`\alpha_i=h,\ \beta_i=-h`$ for all $`i`$.

Use the complementary hyperplane

```math
W=\left\{w:\sum_i(\alpha_i-\beta_i)=0\right\}.
```

In every unit direction in $`W`$ the six derivatives sum to zero and at least one is nonzero. Their minimum is strictly negative. By continuity on the compact unit sphere of $`W`$, there is $`c\gt0`$ such that, for each $`w\in W`$, one candidate satisfies $`dF(z_*)[w]\le-c\|w\|`$.

**The kernel direction.** In the order-three family put $`x_i=m+h,\ y_i=m-h`$. Choose $`m`$ so the two alternating triangles have equal area. The equality $`2s=1+3t`$ derived above becomes $`4m=1+3(m^2-h^2)`$. Its solution through $`z_*`$ gives the curve

```math
m(h)=\frac{2-\sqrt{1+9h^2}}{3},\qquad
z(h):\quad x_i=m(h)+h,\quad y_i=m(h)-h .
```

For small $`h`$ these fractions give a hexagon. Each of the six corners has relative area $`t=m(h)^2-h^2`$ by symmetry and equality of the triangle areas. Every candidate therefore has the same signed difference on this curve,

```math
F(z(h))=3t-\frac13=4m(h)-\frac43
=-\frac43\left(\sqrt{1+9h^2}-1\right).
```

**Combining the directions.** For any $`z`$ sufficiently close to $`z_*`$, take $`h=\sum_i(x_i-y_i)/6`$ and $`w=z-z(h)`$. Then $`w\in W`$. For $`w\ne0`$, fix a candidate with $`dF(z_*)[w]\le-c\|w\|`$. Shrink the neighborhood so that, for each of the six functions, its derivative differs from its value at $`z_*`$ by at most $`c/2`$ in operator norm all along the segment from $`z(h)`$ to $`z`$. This is possible by continuity, since both endpoints tend to $`z_*`$. Integrating the derivative of the chosen candidate along this segment gives

```math
\min_F F(z)\le
-\frac43\left(\sqrt{1+9h^2}-1\right)-\frac c2\|w\| .
```

The same estimate for $`w=0`$ follows from the curve formula. The right-hand side is strictly negative unless $`h=0`$ and $`w=0`$. Every nearby shape other than $`z_*`$ therefore admits a chord quadrilateral of area strictly below $`4|P|/3`$.

## The value at the regular hexagon

Take a regular hexagon of circumradius one. Its area is $`3\sqrt3/2`$. The three edge directions and the three additional diagonal directions give twelve possible outward unit normals, at increments of $`\pi/6`$. The corresponding support distances from the center alternate between $`\sqrt3/2`$ (at an edge) and $`1`$ (at a vertex).

Move the sides of a containing chord quadrilateral inward until they support the hexagon. Discard any redundant side and let $`m\le4`$ be the number left. Between consecutive outward normals the angle is $`\theta=k\pi/6`$ with $`1\le k\le5`$, since the polygon is bounded. If the distances of the two lines from the center are $`a,b`$, the area between their two perpendicular feet, the center and their intersection is

```math
G(a,b,\theta)=\frac{2ab-(a^2+b^2)\cos\theta}{2\sin\theta}.
```

Indeed, the distances along the lines from the respective feet to their intersection are $`(b-a\cos\theta)/\sin\theta`$ and $`(a-b\cos\theta)/\sin\theta`$. The feet are points of the hexagon, so the resulting pieces cover the containing polygon with disjoint interiors. For odd $`k`$ the distances $`a,b`$ are different. For even $`k`$ they agree and $`G=a^2\tan(\theta/2)`$. Substitution gives the least possible $`G/\sqrt3`$ for $`k=1,2,3,4,5`$, respectively,

```math
\frac18,\qquad \frac14,\qquad \frac12,\qquad \frac34,\qquad \frac{15}{8}.
```

Each is at least $`(k-1)/4`$. Summing around the polygon gives $`\sum k=12`$ and area at least $`\sqrt3(12-m)/4\ge2\sqrt3`$. Conversely, with two opposite vertices at $`(\pm1,0)`$, the axis-parallel bounding rectangle has area $`2\sqrt3`$ and both its directions are chord directions. This proves $`q_{\mathrm{ch}}(P)/|P|=4/3`$ and completes both equality claims.

Two further candidates give a two-sided linear estimate for the local deficit in the area ratio. [Local linear stability](linear-stability.md)
