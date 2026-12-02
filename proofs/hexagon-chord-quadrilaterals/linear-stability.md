# Two-sided linear stability of the affine-regular hexagon

**English** · [简体中文](linear-stability.zh-CN.md) · [Strict local maximum](local-maximum.md)

For a convex hexagon $`P`$ with six extreme vertices, let $`q_{\mathrm{ch}}(P)`$ be the least area of a containing convex polygon with at most four sides, each parallel to a side or diagonal of $`P`$. The ratio $`q_{\mathrm{ch}}(P)/|P|`$ is affine invariant. At an affine image $`H`$ of a regular hexagon its value is $`4/3`$.

Label the vertices cyclically. Near $`H`$, the lines of three alternating edges enclose a triangle $`T`$. Fix $`T`$ by affine normalization. At each of its counterclockwise vertices $`V_i`$, let $`x_i,y_i`$ be the fractions cut off along the edges to $`V_{i+1},V_{i-1}`$, respectively. These six coordinates $`z=(x_i,y_i)_{i=1}^3`$ determine the six vertices of $`P_z`$. At $`H`$ they give $`z_0=(1/3,\ldots,1/3)`$.

**Theorem.** There are positive constants $`c,C,\varepsilon`$ such that, for $`\delta=\|z-z_0\|_\infty\le\varepsilon`$,

```math
c\delta\ \le\ \frac43-\frac{q_{\mathrm{ch}}(P_z)}{|P_z|}\ \le\ C\delta .
```

## Two diagonal supports

Take all three lines of one alternating triple and choose one of the other three. The three choices give three enclosing quadrilaterals. Reversing the roles of the two triples gives three more. For each candidate let $`f_j(z)`$ be its area divided by $`|P_z|`$, minus $`4/3`$. These functions are smooth and vanish at $`z_0`$. Their six differentials at $`z_0`$ sum to zero. Their common kernel is the line of increments $`(\alpha_i,\beta_i)=(h,-h)`$ with the same $`h`$ at all three vertices. Indeed, the area differences in units of $`|T|`$ in the companion proof vanish at $`z_0`$, so dividing by $`S=|P_z|/|T|`$ scales all six differentials by the same positive factor. [Six-candidate calculation and the value at the regular hexagon](local-maximum.md)

Use an affine coordinate system in which the vertices of $`H`$, in counterclockwise order, are

```math
(1,0),\quad (1/2,1),\quad (-1/2,1),\quad (-1,0),\quad (-1/2,-1),\quad (1/2,-1).
```

Call them $`A,B,C,D,E,F`$. Define $`P_t`$ by multiplying $`A,C,E`$ by $`1+t`$ and $`B,D,F`$ by $`1-t`$. The six vertices remain extreme for small $`|t|`$. Take $`T`$ from the lines $`AB,CD,EF`$. On the line $`A+s(B-A)`$ of the moving hexagon, substitution in the equations of $`EF`$ and $`CD`$ gives their respective intersection parameters

```math
s_L=-\frac{(1+t)(1-3t)}{1+3t^2},\qquad s_R=\frac{2(1+t)}{1+3t^2}.
```

The two end fractions on this side are $`-s_L/(s_R-s_L)`$ and $`(s_R-1)/(s_R-s_L)`$. The order-three symmetry gives the same fractions on the other two sides. Thus, for every $`i`$,

```math
x_i(t)=\frac{1-3t}{3(1-t)},\qquad y_i(t)=\frac{1+3t}{3(1+t)},\qquad
(x_i'(0),y_i'(0))=(-2/3,2/3).
```

The path therefore has a nonzero tangent spanning the common kernel in the normalized coordinates. Affine invariance lets us compute its area ratios directly on $`P_t`$.

For the seventh candidate use the inward half-planes of $`BC,CD,EF`$ and the supporting line through $`A`$ parallel to the diagonal $`BF`$. At $`H`$ their intersection is given by

```math
x\le1,\qquad -1\le y\le1,\qquad x\ge-1+y/2.
```

Here $`A`$ uniquely supports the fourth line, with a horizontal gap of at least $`1/2`$ from every other vertex. For all sufficiently small six-parameter perturbations, the other vertices stay strictly on its inner side as the direction of $`BF`$ varies. The outward normals still positively span the plane. Each consecutive pair of boundary lines still intersects transversely, and its intersection stays strictly inside both nonincident half-planes. These open conditions give a bounded quadrilateral with four active sides. Its vertices depend smoothly on $`z`$ by the two-line intersection formula, and so does its area ratio. A cyclic shift of the labels by one vertex gives an eighth candidate with the same properties.

On $`P_t`$, the fourth line is $`x=1+t`$. Set $`u=1-t^2`$ and $`g=(1-3t)/(2(1+t))`$. The lines $`BC,CD,EF`$ have equations $`y=u-2tx`$, $`x=t-1+gy`$ and $`y=-u+2tx`$, respectively. Intersecting the four lines gives the following positions and velocities of the corners of the seventh candidate $`Q_t`$ in counterclockwise order.

| Corner | Position at zero | Velocity at zero |
| --- | --- | --- |
| Fourth line with $`EF`$ | $`(1,-1)`$ | $`(1,2)`$ |
| Fourth line with $`BC`$ | $`(1,1)`$ | $`(1,-2)`$ |
| $`BC`$ with $`CD`$ | $`(-1/2,1)`$ | $`(-1/2,1)`$ |
| $`CD`$ with $`EF`$ | $`(-3/2,-1)`$ | $`(3/2,-3)`$ |

Write these corners as $`R_j`$, with cyclic indices. The derivative of twice the shoelace area is $`\sum_j\det(R'_j,R_{j+1}-R_{j-1})`$. At zero the four terms are $`-3,-1,7/2,3/2`$, with sum $`1`$. Hence $`|Q_t|=4+t/2+O(t^2)`$. The triangles from the origin to successive vertices of $`P_t`$ all scale in area by $`1-t^2`$, giving $`|P_t|=3(1-t^2)`$. The seventh area ratio has derivative $`1/6`$ at zero. The linear symmetry sending each reference vertex to the next interchanges the alternating radial factors, taking $`P_t`$ to $`P_{-t}`$ with shifted labels. The eighth ratio consequently has derivative $`-1/6`$ on the same path.

## A uniform decrease in every direction

Let $`f_7,f_8`$ be the two new area ratios minus $`4/3`$. They too vanish at $`z_0`$. In each direction outside the common kernel of the first six differentials, their zero sum forces one of those six to be strictly negative. On either ray of the kernel, one of the two new differentials is strictly negative. Thus the continuous function $`w\mapsto\min_{1\le j\le8}df_j(z_0)[w]`$ has a strictly negative maximum $`-d`$ on the compact unit sphere of the coordinate norm.

Shrink the coordinate ball so that each differential differs from its value at $`z_0`$ by at most $`d/2`$ in operator norm. For each unit $`w`$, choose one index realizing the minimum at the center. Integrating that single candidate along $`z_0+s w`$, from $`s=0`$ to $`s=\delta`$, gives $`f_j(z_0+\delta w)\le-d\delta/2`$. Minimizing the area over all admissible polygons proves the left-hand inequality with $`c=d/2`$.

## The reverse bound for the minimum area

Choose the origin in the interior of $`H`$. A disk about it of radius $`a\gt0`$ is contained in every nearby $`P_z`$, since the six edge lines and their inner sides vary continuously. For each pair of vertices take both unit normals to its chord as separate labels $`j`$. Write $`n_j(z)`$ for a labeled normal and $`X_k(z)`$ for a vertex. Define

```math
h_j(z)=\max_k n_j(z)\cdot X_k(z),\qquad b_j(z)=n_j(z)/h_j(z).
```

All reference chords have positive length. The normals are smooth locally, the support numbers are maxima of six smooth functions, and $`h_j(z)\ge a`$. On a small ball the finitely many maps $`b_j`$ therefore have a common Lipschitz constant $`K`$ from the coordinate norm to the Euclidean norm.

Move each side of any admissible polygon inward until it supports $`P_z`$. This can only decrease its area. Among the finitely many sets of at most four labels with bounded intersection, choose a minimizer $`I`$. Its polygon is

```math
Q_z=\bigcap_{j\in I}\{x:b_j(z)\cdot x\le1\}.
```

The seventh candidate gives a uniform area bound $`|Q_z|\le M`$. For nonzero $`x\in Q_z`$, the triangle formed by $`x`$ and a diameter of the common disk perpendicular to $`x`$ has area $`a\|x\|_2`$ and lies in $`Q_z`$. All these minimizing polygons thus lie in the disk of radius $`B=M/a`$.

For a Euclidean unit vector $`\theta`$ put $`s_z(\theta)=\max_{j\in I} b_j(z)\cdot\theta`$. This is the reciprocal of the radial length of $`Q_z`$, so $`s_z(\theta)\ge1/B`$. At $`z_0`$ use the **same labels** and write $`s_0(\theta)=\max_{j\in I} b_j(z_0)\cdot\theta`$. Uniformly in the labels and in $`\theta`$,

```math
s_0(\theta)\ge s_z(\theta)-K\delta\ge(1-BK\delta)s_z(\theta).
```

Choose the ball small enough that $`1-BK\delta\gt0`$. Its positivity bounds the intersection $`Q_0`$ of the reference half-planes, and the radial comparison gives $`Q_0\subseteq (1-BK\delta)^{-1}Q_z`$. This reference polygon contains $`H`$ and has at most four sides in admissible directions, even if some labels coincide there. Taking areas yields

```math
q_{\mathrm{ch}}(P_z)=|Q_z|\ge(1-BK\delta)^2q_{\mathrm{ch}}(H).
```

In the fixed triangle the vertices depend affinely on the six fractions, so the shoelace formula gives $`|P_z|=|H|+O(\delta)`$. Dividing by this positive area and using $`q_{\mathrm{ch}}(H)=4|H|/3`$ proves the right-hand inequality.
