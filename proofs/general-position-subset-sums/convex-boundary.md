# Caps on and near convex boundaries in a four-dimensional lattice box

**English** · [简体中文](convex-boundary.zh-CN.md) · [Unrestricted caps](affine-caps.md) · [Research index](../../README.md)

Put $`B_4(L)=\{0,\ldots,L-1\}^4`$ for each integer $`L\ge2`$. A *cap* is a set containing at most two points on every real affine line. A convex body $`K\subset\mathbb R^4`$ is a compact convex set with nonempty interior. Write $`U_W(K)`$ for the set of points at Euclidean distance at most $`W`$ from its boundary. This neighborhood includes points on both sides of the boundary.

**Theorem.** The maximum over all convex bodies $`K`$ and all caps $`S\subseteq B_4(L)\cap\partial K`$ satisfies

**(1)**

```math
\max_{K,S}|S|\asymp L^{12/5}.
```

The body may have flat faces, and selected points may lie in their relative interiors. For every convex body $`K`$, every cap $`S\subseteq B_4(L)`$ and every real $`0\le W\le L`$,

**(2)**

```math
|S\cap U_W(K)|\ll L^{21/8}(1+W)^{3/8}.
```

The constants are absolute, and $`K`$ may vary with $`L`$. In particular, a neighborhood of width $`W=o(L^{1/9})`$ contains $`o(L^{8/3})`$ cap points. In the unrestricted box the maximum $`F_4(L)`$ satisfies $`L^{8/3}\ll F_4(L)\le 2L^3`$. The upper bound counts the $`L^3`$ lines parallel to one coordinate axis. The order of growth between these bounds remains open. [Constructions and earlier sources for the lower bound](grid-capacity.md)

For (1), a facet with a long primitive normal has a sparse lattice in its affine span. A bound in terms of the facet's relative volume counts all the cap points it contains. For (2), a short integer vector almost parallel to a supporting hyperplane gives many translates of the cap. Each translated point can occur at most twice.

## 1. A cap in a lattice polytope

Let $`P`$ be an $`r`$-dimensional lattice polytope, $`r\ge2`$. Measure its volume $`V`$ in units of the covolume of the lattice in its affine span. Then every cap $`T`$ of lattice points in $`P`$ satisfies

**(3)**

```math
|T|\ll_r V^{1-1/r}.
```

A translation and a lattice basis identify the affine lattice with $`\mathbb Z^r`$. Any full-dimensional lattice polytope $`Q`$ in these coordinates has at most $`(r+1)r!\operatorname{vol}(Q)`$ lattice points. Indeed, triangulate $`Q`$ and insert each remaining lattice point by subdividing the simplices incident to the face containing it in its relative interior. Every point becomes a vertex. Each full-dimensional simplex has volume at least $`1/r!`$ and has $`r+1`$ vertices.

The lattice polytope $`P+P-P`$ has volume $`O_r(V)`$. To see this, map a maximum-volume simplex in $`P`$ affinely to the standard simplex. Replacing any one vertex by a point of $`P`$ shows that the corresponding barycentric coordinate has absolute value at most one. The image of $`P`$ lies in $`[-1,1]^r`$, so the image of $`P+P-P`$ lies in $`[-3,3]^r`$. The inverse affine map multiplies volumes by $`r!`$ times the volume of the chosen simplex, at most $`r!V`$.

Set $`t=(2/V)^{1/r}`$. The set $`tP`$ has volume two. Its pieces, translated by lattice vectors into the unit fundamental cube, must overlap. Hence $`t(P-P)`$ contains a nonzero $`v\in\mathbb Z^r`$. With $`J=\lfloor1/t\rfloor`$, convexity and $`0\in P-P`$ give

```math
T+\{0,v,\ldots,Jv\}\subseteq P+(P-P).
```

For a given sum, all contributing points of $`T`$ lie on the same line parallel to $`v`$, and each determines the summand $`jv`$ uniquely. Its multiplicity is at most two. The right side contains $`O_r(V)`$ lattice points, while $`J+1\ge (V/2)^{1/r}`$. This proves (3).

## 2. Counting points on facets

Take a nonempty cap $`S\subseteq B_4(L)\cap\partial K`$ and put $`P=\operatorname{conv}(S)`$. At each point of $`S`$, a hyperplane supporting $`K`$ also supports $`P`$. If $`P`$ has affine dimension $`1\le r\le3`$, some $`r`$ coordinate functions give an injective projection on its affine span. Its inverse on the image is affine, so the projected points still form a cap. Counting points along one coordinate direction gives $`|S|\le2L^{r-1}`$. In dimension zero there is just one point.

Suppose $`P`$ has dimension four. For a facet $`F`$ let $`A_F`$ be its three-dimensional Euclidean volume and $`u_F`$ its outward primitive integer normal. The lattice perpendicular to $`u_F`$ has covolume $`\|u_F\|_2`$. Indeed, choose an integer vector $`z`$ with $`u_F\cdot z=1`$. Adjoining $`z`$ to a basis of the perpendicular lattice gives a basis of $`\mathbb Z^4`$. The height over the three-dimensional base is $`1/\|u_F\|_2`$, and the four-dimensional volume is one. Thus the relative volume of $`F`$ is $`V_F=A_F/\|u_F\|_2`$. It is at least $`1/6`$ since $`F`$ contains a lattice tetrahedron. This facet area estimate also appears in Andrews's proof for strictly convex bodies. [G. E. Andrews, Lemma 4 (1961)](https://sites.math.rutgers.edu/~zeilberg/akherim/andrews1961.pdf#page=4)

Write $`m`$ for the number of facets. Their outward primitive normals are distinct. A ball of radius $`s\ge1`$ in four dimensions contains $`O(s^4)`$ integer vectors, so the $`j`$-th shortest normal has length $`\gg j^{1/4}`$. Also, $`\sum_F A_F\le8L^3`$. In each of the four orthogonal projections onto a coordinate hyperplane, the sum of the projected facet volumes equals twice the volume of the projection of $`P`$. Almost every line through that projection perpendicular to the hyperplane has two boundary endpoints. Each projected volume of $`P`$ is at most $`L^3`$, and summing over projections weights each $`A_F`$ by the $`\ell^1`$ norm of its unit normal, at least one. We obtain

```math
\begin{aligned}
m^{5/4}&\ll\sum_F\|u_F\|_2\le6\sum_F A_F\ll L^3,\\
\sum_F\|u_F\|_2^{-2}&\ll m^{1/2}.
\end{aligned}
```

All the selected points lie on facets. Applying (3) in each facet and then Hölder's inequality gives

```math
\begin{aligned}
|S|&\ll\sum_F V_F^{2/3}\\
&\le\Big(\sum_F A_F\Big)^{2/3}
     \Big(\sum_F\|u_F\|_2^{-2}\Big)^{1/3}\\
&\ll L^2m^{1/6}\ll L^{12/5}.
\end{aligned}
```

For the matching example, take $`R=\lfloor(L-1)/2\rfloor`$ and let $`P_R`$ be the convex hull of the lattice points in the Euclidean ball of radius $`R`$ about the origin. Bárány and Larman's Theorem 1 gives $`\gg R^{12/5}`$ vertices in dimension four for large $`R`$. Those vertices form a cap because the middle of three collinear points cannot be an extreme point. Translate $`P_R`$ by $`(R,R,R,R)`$ and take the translated polytope as $`K`$. All its vertices belong to $`B_4(L)\cap\partial K`$. Adjusting the constant for bounded $`L`$ proves (1). The strictly convex case and its place in the unrestricted no-three-in-line problem are discussed by Ghosal, Goenka and Keevash. [I. Bárány and D. G. Larman, Theorem 1 (1998)](https://www.renyi.hu/~barany/cikkek/73.pdf#page=1) · [A. Ghosal, R. Goenka and P. Keevash, introduction and §5.3](https://link.springer.com/article/10.1007/s00454-026-00853-7)

## 3. A cap in a slab

Let $`T\subseteq\mathbb Z^4`$ be a cap in a translated coordinate cube of side $`R\ge1`$. If its points are all at distance at most $`w\ge0`$ from one affine hyperplane, then

**(4)**

```math
|T|\ll R^{9/4}(1+w)^{3/4}.
```

When $`1+w\ge R`$, counting along coordinate lines gives $`O(R^3)`$. Otherwise, let $`n`$ be a unit normal and put $`q=\lfloor(R/(1+w))^{1/4}\rfloor\ge1`$. The $`(q+1)^4`$ values of $`n\cdot x`$ for $`x\in\{0,\ldots,q\}^4`$ lie in an interval of length $`O(q)`$. Take a closest consecutive pair in sorted order. The corresponding grid points have difference $`v`$ with

```math
0<\|v\|_\infty\le q,\qquad |n\cdot v|\ll q^{-3}.
```

Put $`J=\lfloor R/q\rfloor`$. The set $`T+\{0,v,\ldots,Jv\}`$ lies in a cube of side $`O(R)`$. Each point has distance $`O(1+w)`$ from the hyperplane, since $`J|n\cdot v|\ll R/q^4\ll1+w`$. Choose a coordinate $`i`$ with $`|n_i|\ge1/2`$. Fixing the other three integer coordinates leaves $`O(1+w)`$ possibilities in coordinate $`i`$. Thus the translated set has $`O(R^3(1+w))`$ points. Each sum has multiplicity at most two, as in (3), and $`J+1\ge R/q\ge R^{3/4}(1+w)^{1/4}`$. Division gives (4).

## 4. Averaging the deviation from supporting hyperplanes

For each selected point $`x\in S\cap U_W(K)`$ choose a boundary point $`y`$ at distance at most $`W`$ and an outward unit normal at $`y`$. Group the points by the index and sign of a largest-magnitude coordinate of this normal, breaking ties arbitrarily. In each of the at most eight groups, permuting and reflecting coordinates makes the last coordinate of every chosen normal at most $`-1/2`$. Each supporting hyperplane is then the graph of an affine function of three variables of slope norm at most $`\sqrt3`$, with $`K`$ above the graph. The maximum of the affine functions in a nonempty group is a convex $`\sqrt3`$-Lipschitz function $`f`$ on $`\mathbb R^3`$. Every chosen contact point $`y`$ lies on its graph. Consequently every selected point $`x=(X,h)`$ of the group satisfies $`|h-f(X)|\le(1+\sqrt3)W`$.

Choose $`\max(1,W)\le r\le L`$. Cover the projected box by cubes $`a+[-r,r]^3`$ with centers in a cubic array of mesh $`r`$. Use $`1+\lceil L/r\rceil`$ centers along each axis, so the number $`M`$ of centers satisfies $`M\asymp(L/r)^3`$. For each center take a supporting affine function $`\ell_a`$ with $`\ell_a(a)=f(a)`$. The function $`f-\ell_a`$ is nonnegative and convex. Throughout the cube it is bounded by its largest value at a corner, hence by

```math
\begin{aligned}
E_a&=\sum_{\varepsilon\in\{-1,1\}^3}(f-\ell_a)(a+r\varepsilon)\\
   &=\sum_{\varepsilon\in\{-1,1\}^3} f(a+r\varepsilon)-8f(a).
\end{aligned}
```

Pair opposite signs $`\varepsilon,-\varepsilon`$. On each grid line in that diagonal direction, summing the second differences over consecutive centers cancels the interior increments. Only the two end increments remain, of total absolute value $`O(r)`$ by the Lipschitz bound. There are $`O((L/r)^2)`$ such lines in each direction, since the first center on each line has a coordinate on the boundary of the array. Therefore

```math
\sum_a E_a\ll L^2/r,\qquad
\frac{1}{M}\sum_a E_a\ll r^2/L.
```

Over one cube the Lipschitz bound and $`W\le r`$ put the selected points in a four-dimensional cube of side $`O(r)`$. Their distance to the graph of $`\ell_a`$ is at most $`(1+\sqrt3)W+E_a`$. Sum (4) over these cubes and the at most eight groups. Concavity of $`s^{3/4}`$ and the mean bound on $`E_a`$ give

```math
\begin{aligned}
|S\cap U_W(K)|&\ll M r^{9/4}(1+W+r^2/L)^{3/4}\\
&\ll L^3\left(\frac{1+W}{r}+\frac{r}{L}\right)^{3/4}.
\end{aligned}
```

Taking $`r=\min\{L,\sqrt{L(1+W)}\}`$ proves (2).

## 5. Depth and successive boundary layers

Let $`S\subseteq B_4(L)`$ be any cap of size $`N\ge C_0L^{21/8}`$, with $`C_0`$ a sufficiently large absolute constant. By the lower-dimensional estimate in Section 2, $`K=\operatorname{conv}(S)`$ has nonempty interior. There is an absolute $`c>0`$ such that at least half the points of $`S`$ have distance from $`\partial K`$ greater than

**(5)**

```math
W=c\,\frac{N^{8/3}}{L^7}.
```

Indeed, $`N\le2L^3`$ ensures $`W\le L`$ when $`c`$ is small enough. Then choose $`C_0`$ large enough to ensure $`W\ge1`$. By (2), the number within distance $`W`$ is at most $`C L^{21/8}(2W)^{3/8}=C(2c)^{3/8}N`$, which is at most $`N/2`$ for sufficiently small $`c`$.

For each fixed $`\eta>0`$ and all sufficiently large $`L`$, a cap of size at least $`\eta L^{8/3}`$ therefore has at least half its points at depth greater than $`c\eta^{8/3}L^{1/9}`$. If the size is at least $`\eta L^3`$, the depth is greater than $`c\eta^{8/3}L`$ for at least half the points.

For a cap of any size, repeatedly remove **all** remaining points on the boundary of their current convex hull. When the hull has dimension at most three, remove the remaining points in one step. By (1) and the lower-dimensional estimate, each step removes at most $`O(L^{12/5})`$ points. Thus removing the whole cap takes $`\gg N/L^{12/5}`$ steps. Sizes $`N\gg L^{8/3}`$ and $`N\gg L^3`$ require $`\gg L^{4/15}`$ and $`\gg L^{3/5}`$ layers, respectively.
