# The tenth-root layer and four-dimensional lattice caps

**English** · [简体中文](tenth-root-layer.zh-CN.md) · [Earlier fixed-layer bounds](sixth-root-layer.md)

For an $`n`$-point set $`P\subset\mathbb R^2`$ with no three collinear points, let $`\Sigma_j(P)`$ be the set of sums of exactly $`j`$ distinct points of $`P`$. Let $`M(n,j)`$ be the minimum of $`|\Sigma_j(P)|`$ over these sets. For an integer $`L\ge1`$, let $`C_4(L)`$ be the maximum size of a set of integer points in $`\{0,\ldots,L-1\}^4`$ with no three collinear.

**Theorem.** Put $`h=\lfloor n^{1/10}\rfloor`$. There are absolute constants $`c,C>0`$ such that, for all sufficiently large $`n`$,

```math
c n^{26/15}\le M(n,h)\le C n^{9/5}.
```

Moreover, the following assertions are equivalent.

1. There is a constant $`K>0`$ such that $`M(n,\lfloor n^{1/10}\rfloor)\le K n^{26/15}`$ for every sufficiently large $`n`$.
2. There is a constant $`c_0>0`$ such that $`C_4(L)\ge c_0L^3`$ for every sufficiently large $`L`$.

The upper bound $`C_4(L)=O(L^3)`$ follows by partitioning the box into axis-parallel lines. The source below gives $`C_4(L)=\Omega(L^{12/5})`$ from a strictly convex surface. [Ghosal–Goenka–Keevash, Section 5.3](https://link.springer.com/article/10.1007/s00454-026-00853-7)

## 1. Repeated sums

Put

```math
G(a,m)=\min\{a^2m^2,\ a^3m^{3/2},\ a^4m^{4/3},\ a^8m\}.
```

We first show that $`|tX|\ge bG(t,m)`$ for an absolute $`b>0`$, whenever $`t\ge2`$, $`E\subset\mathbb R^2`$ has $`m\ge3`$ points with no three collinear, $`p_0\in E`$, and $`X=E-p_0`$. The sumset $`tX`$ allows repeated summands.

If $`|tX|>t^8m`$, this follows directly. Otherwise the Nguyen–Vu long-range inverse theorem with growth exponent $`8`$ gives a proper symmetric generalized arithmetic progression containing $`X`$, with rank $`r=O(1)`$ and size $`W\le C_8t^{-r}|tX|`$. Discard coordinates of length one. Since $`X`$ spans the plane, $`r\ge2`$. Denote the remaining coordinate lengths by $`W_i`$. [Nguyen–Vu, Theorem 3.2](https://arxiv.org/html/1004.3967#S3)

Each line parallel to a coordinate axis in the parameter box maps to a line containing at most two points of $`X`$. Properness makes the parameter map injective. Hence

```math
m\le {2W\over W_i}\quad(1\le i\le r),
\qquad W\ge(m/2)^{r/(r-1)}.
```

For ranks $`2,3,4`$ this gives the first three terms of $`G(t,m)`$. For ranks $`5,6,7`$ it gives

```math
t^5m^{5/4},\qquad t^6m^{6/5},\qquad t^7m^{7/6}.
```

Each dominates the smaller of $`t^4m^{4/3}`$ and $`t^8m`$ by weighted geometric means. For $`r\ge8`$ use $`W\ge m`$. Since $`r`$ is bounded, the constants are uniform. This proves the claim.

## 2. Different summands

For $`n\ge4h`$, we prove $`|\Sigma_h(P)|\ge cG(h,n)`$ by strong induction on $`h`$. If $`h<200`$, fix $`h-1`$ points and vary one unused point. There are at least $`3n/4`$ different sums, while $`G(h,n)\le200^8n`$.

For $`h\ge200`$, take $`P_0\subset P`$ of size $`n_0=\lfloor n/2\rfloor`$, set $`s=\lfloor h/2\rfloor`$, and start with $`S=\Sigma_s(P_0)`$. The induction hypothesis gives

```math
|S|\ge cG(s,n_0)\ge c\,3^{-9}G(h,n).
```

Write $`d_S(x)=|(S+x)\setminus S|`$. While fewer than $`s`$ pairs have been chosen, choose two unused points $`a,b`$ outside $`P_0`$ with $`d_S(a-b)>(40/h)|S|`$, replace $`S`$ by $`(S+a)\cup(S+b)`$, and remove both points from the unused pool. After $`\ell`$ steps every sum in $`S`$ uses $`s`$ points of $`P_0`$ and one from each chosen pair. At least $`n/4\ge h`$ unused points remain, so adding a fixed choice of $`h-s-\ell`$ of them embeds a translate of $`S`$ in $`\Sigma_h(P)`$.

If all $`s`$ steps occur, the growth factor is at least $`(1+40/h)^s\ge e^{100/9}>3^9`$, closing the induction. Otherwise let $`E`$ be the unused pool, choose $`p_0\in E`$ and set $`X=E-p_0`$ and $`t=\lfloor h/100\rfloor`$. Then $`|E|\ge n/4`$, $`t\ge h/200`$, and $`t(40/h)\le2/5`$. The triangle inequality for symmetric differences gives $`d_S(x+y)\le d_S(x)+d_S(y)`$, hence

```math
|S\cap(S+y)|\ge(3/5)|S|\qquad(y\in tX).
```

Counting ordered pairs by their difference yields $`|S|\ge(3/5)|tX|`$. Section 1 and the fixed ratios $`t/h\ge1/200`$, $`|E|/n\ge1/4`$ close the induction with one absolute $`c>0`$. Every actual subset sum uses distinct points.

When $`h=\lfloor n^{1/10}\rfloor`$, the four terms in $`G(h,n)`$ are, up to absolute factors,

```math
n^{11/5},\qquad n^{9/5},\qquad n^{26/15},\qquad n^{9/5},
```

giving the stated lower bound. The three-dimensional modular construction in the earlier note gives $`M(n,h)=O(h^3n^{3/2})=O(n^{9/5})`$. [Earlier construction](sixth-root-layer.md#3-upper-bound-from-a-three-dimensional-integer-grid)

## 3. Equivalence with four-dimensional caps

Assume assertion 2 and choose $`L=\lceil(n/c_0)^{1/3}\rceil`$. Select $`n`$ points from the cap and use a generic real linear projection to the plane. Avoiding finitely many rank-deficient projections ensures that no triple becomes collinear. Projection cannot increase the number of sums, and each coordinate of an $`h`$-point sum has at most $`hL+1`$ possible integer values. Thus

```math
M(n,h)\le(hL+1)^4=O(n^{26/15}).
```

Conversely, assume assertion 1, with its fixed constant $`K`$. Choose a minimizing set $`P`$ and use the same seed as in Section 2. The proved lower bound gives $`|S_0|\ge c_1n^{26/15}`$ for a fixed $`c_1>0`$. Replace the threshold $`40/h`$ by $`D/h`$, choosing a sufficiently large constant $`D=D(K,c_1)`$. For all sufficiently large $`n`$, $`s\ge h/3`$ and $`h\ge D`$, so $`(1+D/h)^s\ge e^{D/6}`$. Choose $`D`$ such that $`c_1e^{D/6}>K`$. The process must stop before completing $`s`$ pairs, since every intermediate set embeds, after a fixed padding, in $`\Sigma_h(P)`$.

At that stopping point $`|S|\le Kn^{26/15}`$ and the unused pool $`E`$ has $`m\ge n/4`$ points. Set $`X=E-p_0`$ and $`t=\lfloor h/(2D)\rfloor`$. The same difference count gives

```math
|tX|\le2|S|\le2K n^{26/15},
\qquad t\asymp_K n^{1/10}.
```

For sufficiently large $`n`$ this is smaller than $`t^8m`$. Apply the inverse theorem again. The fiber estimates exclude ranks $`2,3,5,6,7`$, since their respective lower-bound exponents are $`11/5,9/5,7/4,9/5,28/15`$. Ranks at least $`8`$ give $`|tX|\gg_K t^8m\gg_K n^{9/5}`$. Hence the rank is $`4`$ and the containing proper progression satisfies

```math
W\ll_K t^{-4}|tX|\ll_K n^{4/3},
\qquad W_i\le2W/m\ll_K n^{1/3}.
```

The unique parameter vectors of the $`m\ge n/4`$ points of $`X`$ form a four-dimensional integer cap. Indeed, three collinear parameter points would have collinear images under the progression's linear map, while properness keeps the images distinct. Their coordinate box has side $`O_K(n^{1/3})`$. For every sufficiently large $`L`$, choose $`n=\lfloor(L/B)^3\rfloor`$ with a sufficiently large constant $`B=B(K)`$. The parameter box fits in the $`L`$-box and gives $`C_4(L)\gg_K L^3`$, proving assertion 2.
