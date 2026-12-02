# Real caps on cones over finite projective caps

**English** · [简体中文](projective-cones.zh-CN.md) · [Four-dimensional lattice caps](affine-caps.md) · [Research index](../../README.md)

A *real cap* is a set with at most two points on each real affine line. For a positive integer $`L`$, write $`B(L)=\{0,\ldots,L-1\}^4`$ and let $`F_4(L)`$ be the maximum size of a real cap in $`B(L)`$.

Let $`p`$ be an odd prime. A point $`v`$ of $`\mathrm{PG}(3,p)`$ specifies a one-dimensional subspace $`V_v\subset\mathbb F_p^4`$. Let $`D`$ be a *projective cap*, a set of such directions with at most two on each projective line. Fix an apex $`a\in\mathbb F_p^4`$. For each $`v\in D`$, let $`E_v`$ consist of the standard integer representatives in $`B(p)`$ of the field line $`a+V_v`$. The cone is $`C_p(a,D)=\bigcup_{v\in D}E_v`$. Denote the maximum size of a real cap in it by $`G_p(a,D)`$.

**Theorem.** Put $`q=\lfloor p^{1/4}\rfloor`$. There is an absolute constant $`C`$ such that every projective cap and every apex satisfy $`G_p(a,D)\le C p^2F_4(q)`$. For each fixed $`c_0>0`$ there are $`c(c_0)>0`$ and $`p_0(c_0)`$ such that, for every odd prime $`p\ge p_0(c_0)`$, every projective cap $`D`$ with $`|D|\ge c_0p^2`$, and every $`a`$,

**(1)**

```math
c(c_0)\,p^2F_4(q)\ \le\ G_p(a,D)\ \le\ C p^2F_4(q).
```

The field coordinates and the apex can both be prescribed. For example, with $`d`$ a nonsquare in $`\mathbb F_p^\times`$, the projective quadric $`X_0X_3=X_1^2-dX_2^2`$ is a cap of size $`p^2+1`$. In the chart $`X_0=1`$ it is the graph of $`Q(x,y)=x^2-dy^2`$. Along a line with nonzero horizontal direction $`(u,v)`$, the equation for an intersection has nonzero quadratic coefficient $`Q(u,v)`$, so there are at most two intersections. A vertical line meets the graph once. The unique point of the quadric at infinity is the vertical direction $`[0:0:0:1]`$. Thus including this point also leaves at most two points on each projective line.

## 1. A collinear triple belongs to one generator

Reduction modulo $`p`$ is injective on $`B(p)`$. For three collinear integer points all two-by-two minors of the matrix of their two difference vectors vanish. The minors still vanish modulo $`p`$, so three distinct collinear points in the box give three distinct collinear field points.

Let $`a_0\in B(p)`$ represent the apex. Take a field line avoiding $`a`$. Together with $`a`$ it spans an affine plane. Viewed from $`a`$, distinct points on that line determine distinct directions in the projective line of this plane. At most two of those directions can belong to $`D`$. A field line through $`a`$ has just one radial direction away from $`a`$. Thus every real collinear triple among the punctured cone points must lie in a single $`E_v`$.

If $`\alpha(S)`$ denotes the maximum size of a real cap in a finite set $`S`$, it follows that

**(2)**

```math
\alpha\bigl(C_p(a,D)\setminus\{a_0\}\bigr)
=\sum_{v\in D}\alpha\bigl(E_v\setminus\{a_0\}\bigr).
```

Indeed, the punctured sets are disjoint and any choice of real caps in them can be combined. Restoring the apex can increase the maximum by at most one.

## 2. Covering all the generators

For each direction $`v`$ consider the lattice of its integer normals

```math
\Gamma_v=\{y\in\mathbb Z^4:y\cdot u\equiv0\pmod p\ \ (\forall u\in V_v)\}.
```

Its index in $`\mathbb Z^4`$ is $`p`$, since dot product with any fixed nonzero $`u\in V_v`$ maps onto $`\mathbb F_p`$. For a full-rank lattice $`\mathcal L`$, let $`\lambda_i(\mathcal L)`$ be the smallest $`t`$ for which $`[-t,t]^4`$ contains $`i`$ linearly independent lattice vectors. Minkowski's second theorem for the cube gives the following bounds. [Balko, Cibulka and Valtr, Theorem 8](https://arxiv.org/pdf/1703.04767#page=6)

**(3)**

```math
\frac{\det\mathcal L}{4!}
\le \prod_{i=1}^4\lambda_i(\mathcal L)
\le \det\mathcal L.
```

Write $`\mu_i=\lambda_i(\Gamma_v)`$ in nondecreasing order. These are positive integers and $`\mu_1^4\le\prod_i\mu_i\le p`$, so $`\mu_1\le q`$. Choose independent $`y_i\in\Gamma_v`$ with $`\|y_i\|_\infty\le\mu_i`$. The map taking $`x`$ to the four coordinates $`y_i\cdot(x-a_0)/p`$ is an invertible real affine map. On $`E_v`$ its coordinates are integers of magnitude at most $`4\mu_i`$. Subdividing these coordinate intervals covers the image with $`N_v`$ integer translates of $`B(q)`$, where

**(4)**

```math
N_v\ll\prod_{i=1}^4\max\{1,\mu_i/q\}.
```

Each translate contains at most $`F_4(q)`$ points of the image of any real cap.

To sum (4), first observe that any projective plane contains at most $`p+2`$ points of $`D`$. Given a cap point in the plane, each of the $`p+1`$ lines through it contains at most one further cap point. The $`p+1`$ planes through a fixed projective line cover $`\mathrm{PG}(3,p)`$, so $`|D|\le(p+1)(p+2)`$. More precisely, for $`1\le T<p`$,

**(5)**

```math
\#\{v\in D:\mu_1(v)\le T\}\ll pT^4 .
```

There are $`O(T^4)`$ possible nonzero integer normals of supremum norm at most $`T`$. Each stays nonzero modulo $`p`$ and restricts the direction to a single projective plane.

For $`\mu_4\le q`$, (4) costs $`O(1)`$ boxes per direction. For $`\mu_4>q`$, bound the first three factors in (4) by $`\mu_i/\mu_1`$ and the last by $`\mu_4/q`$. By (3) the cost per direction is $`O(p/(q\mu_1^3))`$. The directions with $`T\le\mu_1<2T`$ and $`\mu_4>q`$ therefore cost $`O(p^2T/q)`$ boxes by (5). Sum over $`T=1,2,4,\ldots`$ up to $`q`$. Since $`\sum T\le2q`$, all the generators together cost $`O(p^2)`$ boxes. This proves the upper bound in (1) for every $`D`$ and $`a`$.

## 3. Placing a cap in each of many generators

Assume $`|D|\ge c_0p^2`$. By (5), for a sufficiently small $`\eta=\eta(c_0)>0`$ at least $`(c_0/2)p^2`$ directions have $`\mu_1\ge\eta p^{1/4}`$ when $`p`$ is large enough. For each of these directions (3) gives $`\mu_4\le p/\mu_1^3\le\eta^{-3}p^{1/4}`$.

The lifts of the direction itself form a second lattice

```math
\Lambda_v=\{x\in\mathbb Z^4:x\bmod p\in V_v\},
\qquad \det\Lambda_v=p^3 .
```

The determinant is the index of $`V_v`$ in the additive group $`\mathbb F_p^4`$. For any nonzero $`x\in\Lambda_v`$, at least one $`y_i\cdot x`$ is nonzero because the four $`y_i`$ are independent. It is a multiple of $`p`$ and has magnitude at most $`4\mu_4\|x\|_\infty`$. Thus $`\lambda_1(\Lambda_v)\ge p/(4\mu_4)\gg_{c_0}p^{3/4}`$. A second application of (3) gives

```math
\lambda_4(\Lambda_v)\le
\frac{p^3}{\lambda_1(\Lambda_v)^3}\ll_{c_0}p^{3/4}.
```

Choose a matrix $`U`$ whose columns are four independent vectors of $`\Lambda_v`$, each of supremum norm at most $`A p^{3/4}`$, where $`A`$ depends only on $`c_0`$. For the center $`b=((p-1)/2,\ldots,(p-1)/2)`$ of the box, round the coordinates of $`U^{-1}(b-a_0)`$ to the nearest integers to obtain $`k`$. Then $`x_0=a_0+Uk`$ lies in $`a_0+\Lambda_v`$ and $`\|x_0-b\|_\infty\le2A p^{3/4}`$.

Take $`m=\lfloor\kappa p^{1/4}\rfloor`$ with $`0<\kappa<1/(16A)`$ fixed. Each $`t\in B(m)`$ satisfies $`\|Ut\|_\infty\le4A(m-1)p^{3/4}`$. Hence, for all sufficiently large $`p`$, the whole set $`x_0+U B(m)`$ lies in $`B(p)`$ and reduces into $`a+V_v`$. The affine map is invertible, so this generator contains a real cap of size $`F_4(m)`$.

Removing the apex leaves at least $`F_4(m)-1`$ points in each of the chosen generators. Equation (2) combines all these caps. Covering $`B(q)`$ with at most $`\lceil q/m\rceil^4`$ integer translates of $`B(m)`$ gives $`F_4(m)\gg_{c_0}F_4(q)`$. Since $`F_4(m)\ge2`$ for $`m\ge2`$, removal costs at most half of any one cap. The lower bound in (1) follows.

## 4. The growth exponent and the tenth-root layer

Put $`\sigma=\limsup_{L\to\infty}\log F_4(L)/\log L`$. The $`L^3`$ lines parallel to a fixed coordinate axis give $`F_4(L)\le2L^3`$. For the lower bound, put $`K=\lfloor(L-1)/2\rfloor`$ and take a prime $`\ell\asymp K^{4/3}`$ with $`\ell\le K^{4/3}`$. The short-representative lemma of Sudakov and Tomon gives a nonzero representative in $`[-K,K]^4`$ of each direction of the quadric above, now over $`\mathbb F_\ell`$. Every three of these vectors are independent modulo $`\ell`$ by the projective cap property. A nonzero three-by-three minor modulo $`\ell`$ also gives independence over the reals. Translating into $`B(L)`$ gives $`\gg L^{8/3}`$ cap points. Thus $`8/3\le\sigma\le3`$. [Sudakov and Tomon, Lemma 4.1](https://arxiv.org/html/2207.13077#S4)

Fix $`c_0>0`$ and, for each sufficiently large prime $`p`$, choose any $`D_p`$ with $`|D_p|\ge c_0p^2`$ and any $`a_p`$ as in (1). Then

**(6)**

```math
\limsup_{\substack{p\to\infty\\p\ \mathrm{prime}}}
\frac{\log G_p(a_p,D_p)}{\log p}
=2+\frac{\sigma}{4}.
```

The upper inequality follows from (1) and $`\log q/\log p\to1/4`$. Conversely, for every sufficiently large integer $`L`$, Bertrand's postulate gives a prime $`L^4<p<2L^4`$. For that prime, $`q\ge L`$ and $`\log p=4\log L+O(1)`$. Apply the lower bound in (1) and monotonicity of $`F_4`$ along a sequence of $`L`$ attaining the limsup. This proves (6).

If $`\sigma>8/3`$, the unrestricted box exponent exceeds the cone exponent by $`\tfrac34(\sigma-8/3)`$. Unconditionally, (1) and $`F_4(q)\le2q^3`$ give $`G_p(a,D)=O(p^{11/4})`$ for **every** projective cap and every apex.

For a planar $`n`$-point real cap, count the distinct sums of exactly $`h=\lfloor n^{1/10}\rfloor`$ distinct points, and let $`M(n,h)`$ be the minimum of this count. Any finite real cap in dimension three or four admits a linear projection to the plane that preserves all its triples as noncollinear triples. For each triple the two difference vectors are independent, so the determinant of their projected images is a nonzero polynomial in the projection entries. One may avoid the zero sets of these finitely many polynomials simultaneously. A linear map can only decrease the number of distinct sums.

The same minimum is obtained for $`n`$ vectors in $`\mathbb R^3`$ with every triple linearly independent. Such a set is a real cap, so projection gives one inequality. Conversely, lift a planar cap by $`(x,y)\mapsto(x,y,1)`$. Every three lifted vectors are linearly independent, and the last coordinate of every $`h`$-point sum is $`h`$. The lift therefore preserves the number of distinct sums at this fixed size.

Suppose a construction supplies $`\gg L^\tau`$ points of a real cap in $`B(L)`$ at every sufficiently large side length, for some fixed $`\tau>0`$. Taking $`L\asymp n^{1/\tau}`$ sufficiently large supplies $`n`$ points. Each coordinate of an $`h`$-point sum has at most $`h(L-1)+1`$ possible values. The projection and this four-coordinate count give

```math
M(n,h)\ll n^{\,2/5+4/\tau}.
```

For comparison, the three-dimensional graph of $`Q`$ above gives $`\ell^2`$ real cap points in $`\{0,\ldots,\ell-1\}^3`$ using standard representatives modulo an odd prime $`\ell`$. Choose $`\ell\asymp\sqrt n`$ with $`\ell^2\ge n`$. The same projection and a three-coordinate count give $`M(n,h)\ll(h\ell)^3\ll n^{9/5}`$. To improve this exponent by the four-coordinate count requires $`2/5+4/\tau<9/5`$, equivalently $`\tau>20/7`$. The cone bound $`11/4<20/7`$ rules out such an improvement using only the four ambient ranges of the full box $`B(p)`$ for this family. [The tenth-root layer](tenth-root-layer.md)
