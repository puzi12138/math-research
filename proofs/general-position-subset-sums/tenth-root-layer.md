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

The upper bound $`C_4(L)=O(L^3)`$ follows by partitioning the box into axis-parallel lines. The source below gives $`C_4(L)=\Omega(L^{12/5})`$ from a strictly convex surface. [Ghosal–Goenka–Keevash, Section 5.3](https://link.springer.com/article/10.1007/s00454-026-00853-7) The coloring construction gives a lower bound of order $`L^{8/3}`$ at every sufficiently large side length. [Coloring proof](grid-capacity.md)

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

## 4. Equivalence of the growth exponents

Write $`h_n=\lfloor n^{1/10}\rfloor`$, $`M_n=M(n,h_n)`$, and $`e=26/15`$. Here $`M_n`$ is the minimum number of distinct sums of exactly $`h_n`$ different points of $`P`$, over all planar $`n`$-point sets $`P`$ with no three collinear. As in Section 3, $`C_4(L)`$ is the largest size of a subset of $`\{0,\ldots,L-1\}^4`$ with no three points on a real affine line.

**Theorem.** The following limits, taken over all positive integer scales, are equivalent.

```math
\lim_{n\to\infty}\frac{\log M_n}{\log n}=\frac{26}{15}
\quad\Longleftrightarrow\quad
\lim_{L\to\infty}\frac{\log C_4(L)}{\log L}=3.
```

**From a lattice cap to a fixed layer.** Suppose the limit on the right equals $`3`$. Fix $`\varepsilon>0`$ and take $`L=\lceil n^{1/3+\varepsilon}\rceil`$. Choose $`\delta>0`$ so that $`(1/3+\varepsilon)(3-\delta)>1`$. For all sufficiently large $`n`$, the box contains a cap of size $`C_4(L)\ge L^{3-\delta}\ge n`$. Select $`n`$ of its points and project linearly to the plane. For each triple, its two independent difference vectors have independent images for some projection. Their projected determinant is therefore a nonzero polynomial in the projection coefficients. A single choice outside the finitely many zero sets preserves every triple.

Each coordinate of an $`h_n`$-point sum before projection takes at most $`h_n(L-1)+1`$ integer values. Projection can only decrease the number of distinct sums. Thus

```math
M_n\le \bigl(h_n(L-1)+1\bigr)^4
    \ll_\varepsilon n^{26/15+4\varepsilon}.
```

Letting $`\varepsilon`$ decrease to zero and using $`M_n\gg n^{26/15}`$ from Section 2 gives the limit on the left.

**From a fixed layer to a lattice cap.** Suppose $`M_n=n^{e+o(1)}`$ and choose a minimizing set $`P`$ for each sufficiently large $`n`$. Put $`h=h_n`$, $`s=\lfloor h/2\rfloor`$, and choose $`P_0\subset P`$ of size $`\lfloor n/2\rfloor`$. The bound of Section 2 applied to $`S_0=\Sigma_s(P_0)`$ gives $`|S_0|\ge a n^e`$ for an absolute $`a>0`$, since $`s`$ and $`|P_0|`$ are within constant factors of $`h`$ and $`n`$.

Start with $`S=S_0`$ and put $`D=100\log n`$, using the natural logarithm. Choose unused pairs $`a',b'`$ outside $`P_0`$ whenever $`d_S(a'-b')>(D/h)|S|`$, where $`d_S(x)=|(S+x)\setminus S|`$. Replace $`S`$ by $`(S+a')\cup(S+b')`$ and remove both candidates. After $`\ell\le s`$ steps, each sum uses $`s`$ seed points and one point from each pair. At least $`n/4\ge h`$ points remain available, so a fixed choice of $`h-s-\ell`$ of them translates $`S`$ into $`\Sigma_h(P)`$. In particular, $`|S|\le M_n`$ at every step.

Since $`D/h\to0`$ and $`s\ge h/3`$, completing $`s`$ steps would multiply the seed size by at least

```math
(1+D/h)^s\ge \exp(D/6)=n^{100/6}.
```

Here $`\log(1+D/h)\ge D/(2h)`$ for large $`n`$. This would give $`|S|\ge a n^{e+100/6}>M_n`$. The process therefore stops early. Let $`E`$ be the unused pool, $`m=|E|\ge n/4`$, and $`X=E-p_0`$ for any $`p_0\in E`$. Put $`t=\lfloor h/(2D)\rfloor=n^{1/10+o(1)}`$, which is at least two for large $`n`$. At stopping, $`d_S(x)\le(D/h)|S|`$ for every $`x\in X`$. By subadditivity of $`d_S`$, each $`y\in tX`$ has $`|S\cap(S+y)|\ge |S|/2`$. Summing over these differences counts at most $`|S|^2`$ ordered pairs. Hence

```math
|tX|\le 2|S|\le 2M_n=n^{e+o(1)},
\qquad t^8m=n^{9/5+o(1)}.
```

Thus $`|tX|\le t^8m`$ for all sufficiently large $`n`$. The long-range inverse theorem applies with exponent eight because $`0\in X\subset\mathbb R^2`$ and the additive group is torsion-free. It puts $`X`$ in a proper generalized arithmetic progression of bounded rank $`r`$ and size $`W\ll t^{-r}|tX|`$. After deleting coordinates of length one, $`r\ge2`$ because $`X`$ spans the plane. Each parameter fiber parallel to the $`i`$th coordinate maps to a line containing at most two points of $`X`$. With coordinate lengths $`W_i`$, this gives $`m\le 2W/W_i`$ and $`W\ge(m/2)^{r/(r-1)}`$. [Nguyen–Vu, Theorem 3.2](https://arxiv.org/html/1004.3967#S3)

For $`2\le r\le7`$, we consequently have $`|tX|\gg t^r m^{r/(r-1)}`$. For $`r\ge8`$, we have $`|tX|\gg t^8m`$ since $`W\ge m`$. In order of ranks $`2,3,4,5,6,7,\ge8`$, these give lower bounds of the form $`n^{\alpha+o(1)}`$ with

```math
\alpha=\frac{11}{5},\quad\frac95,\quad\frac{26}{15},\quad
       \frac74,\quad\frac95,\quad\frac{28}{15},\quad\frac95,
```

respectively. For each rank other than four the exponent exceeds $`e`$ by at least $`1/60`$. Thus $`r=4`$, even with the subpower error in $`|tX|`$. It follows that

```math
W\ll t^{-4}|tX|\le n^{4/3+o(1)},\qquad
\max_i W_i\le 2W/m\le n^{1/3+o(1)}.
```

The $`m`$ parameter points above $`X`$ form a four-dimensional integer cap. Three collinear parameters would have collinear images under the real affine parameter map, and properness makes those images distinct. Translate the parameters so that each coordinate starts at zero. Given $`0<\varepsilon<1`$, take $`n=\lfloor L^{3-\varepsilon}\rfloor`$ for each sufficiently large $`L`$. The longest side is at most $`n^{1/3+o(1)}\le L`$, since $`(3-\varepsilon)/3<1`$. We obtain $`C_4(L)\ge n/4\gg L^{3-\varepsilon}`$. The axis-parallel fiber bound $`C_4(L)\le 2L^3`$ now gives the limit on the right.

**Complementary layers and three-dimensional vectors.** Taking a complement sends a sum $`z`$ to $`\sum_{p\in P}p-z`$, so the same theorem holds for $`j=n-h_n`$. It also holds for $`n`$ vectors in $`\mathbb R^3`$ of which any three are linearly independent. Their endpoints have no affinely collinear triple, and a generic linear projection to the plane preserves this property while only decreasing the number of sums. Conversely, lifting a planar point $`p`$ to $`(p,1)`$ gives linear independence of every triple, and the last coordinate of each $`j`$-point sum is $`j`$. These operations give equality of the two minima for each fixed size.

## 5. How many points can a modular quadratic graph retain?

For an odd prime $`p`$, let $`[z]_p`$ denote the representative of $`z\in\mathbb F_p`$ in $`\{0,\ldots,p-1\}`$. For any homogeneous ternary quadratic form $`Q`$ over $`\mathbb F_p`$, form the integer point set

```math
\Gamma_Q=
\{([x_1]_p,[x_2]_p,[x_3]_p,[Q(x)]_p):x\in\mathbb F_p^3\}.
```

**Proposition.** Every subset $`A\subset\Gamma_Q`$ with no three points on a real affine line satisfies $`|A|\ll p^{11/4}`$, with an absolute implied constant. This also covers degenerate $`Q`$. Thus the fraction of the $`p^3`$ graph points that can be retained is $`O(p^{-1/4})`$.

**Lemma.** Let $`p`$ be prime and let $`\ell`$ be a full affine line in $`\mathbb F_p^d`$, where $`d\ge1`$ is fixed. Among its standard integer representatives, every subset with no three real collinear points has size $`O_d(p^{1-1/d})`$.

**Proof.** Write the line as $`a+tv`$, with $`v\ne0`$ and $`t\in\mathbb F_p`$. Set $`k=\lfloor(p-1)^{1/d}\rfloor`$. Dividing each interval $`[0,p)`$ into $`k`$ equal half-open intervals gives $`k^d<p`$ boxes. Two of the $`p`$ representatives lie in the same box. Their parameter difference is some $`s\ne0`$, and their integer difference $`u\ne0`$ satisfies $`u\equiv sv\pmod p`$ coordinatewise and $`|u_i|<p/k`$ for every $`i`$.

Traverse the parameters by repeatedly adding $`s`$. They form one cycle of length $`p`$. Each step adds $`u`$ in integer coordinates except where a coordinate must be adjusted by $`p`$ to return to the standard interval. For $`u_i\ne0`$ the $`i`$th coordinate visits every residue. Exactly $`u_i`$ starting residues cross the upper boundary when $`u_i>0`$, and exactly $`-u_i`$ cross the lower boundary when $`u_i<0`$. A coordinate with $`u_i=0`$ never crosses a boundary.

Delete every edge of the cycle that crosses a boundary in any coordinate. The number $`B`$ of deleted edges satisfies $`1\le B\le\sum_i|u_i|`$. Indeed, an unbroken integer cycle would have total displacement $`pu\ne0`$. The remaining vertices form $`B`$ paths, including isolated vertices, each with constant integer step $`u`$. A real cap meets each path in at most two points. Its size on the full line is therefore at most $`2B<2dp/k\ll_d p^{1-1/d}`$.

**Proof of the proposition.** We first find $`v\ne0`$ with $`Q(v)=0`$. Write $`B_Q(x,y)=Q(x+y)-Q(x)-Q(y)`$. If $`Q`$ is degenerate, take a nonzero vector in the radical of $`B_Q`$ and use $`2Q(v)=B_Q(v,v)=0`$. Otherwise diagonalize over $`\mathbb F_p`$, obtaining $`aX^2+bY^2+cZ^2`$ with $`abc\ne0`$. Both sets $`\{aX^2:X\in\mathbb F_p\}`$ and $`\{-c-bY^2:Y\in\mathbb F_p\}`$ have size $`(p+1)/2`$, so they meet. Taking $`Z=1`$ gives a nonzero zero of the form, hence an isotropic direction $`v`$ in the original coordinates.

Partition $`\mathbb F_p^3`$ into its $`p^2`$ affine lines parallel to $`v`$. On each such line,

```math
Q(x+tv)=Q(x)+tB_Q(x,v)+t^2Q(v)=Q(x)+tB_Q(x,v).
```

The graph above each base line is a full affine line in $`\mathbb F_p^4`$. Their standard representatives partition $`\Gamma_Q`$. The lemma in dimension four gives $`O(p^{3/4})`$ retained points on each line, hence $`|A|\ll p^2p^{3/4}=p^{11/4}`$.

For unrestricted real caps in four-dimensional integer boxes, a coloring gives $`(2^{4/3}-o(1))L^{8/3}\le C_4(L)`$, and coordinate lines give $`C_4(L)\le2L^3`$. The exact growth remains open, and the unconditional tenth-root bounds are $`n^{26/15}\ll M_n\ll n^{9/5}`$. [Four-dimensional lattice caps](grid-capacity.md)
