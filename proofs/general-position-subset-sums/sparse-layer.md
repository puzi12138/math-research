# Fixed-size subset sums of planar points with no three collinear

**English** · [简体中文](sparse-layer.zh-CN.md) · [Companion proof](proof.md)

For an $`n`$-point set $`P\subset\mathbb R^2`$ with no three collinear points, define

```math
\Sigma_j(P)=\left\{\sum_{p\in I}p:I\subseteq P,\ |I|=j\right\},
\qquad M(n,j)=\min_P|\Sigma_j(P)|.
```
Each distinct sum is counted once. The minimum ranges over all such $`P`$.

**Theorem.** For $`n\ge3`$, $`1\le j<n`$, and $`h=\min\{j,n-j\}`$, there are absolute constants $`c,C>0`$ such that

**(1)**

```math
c\min\{h^2n^2,h^4n\}\le M(n,j)\le C h^2n^2.
```
Consequently $`M(n,\lfloor\sqrt n\rfloor)=\Theta(n^3)`$, and $`M(n,j)=\Theta(h^2n^2)`$ uniformly for $`\sqrt n\le h\le n/2`$. In the square-root layer, $`h=\lfloor\sqrt n\rfloor\ge\sqrt n/2`$ for all sufficiently large $`n`$, so both terms of the lower bound are $`\Omega(n^3)`$. The same fixed-layer minima hold for the lifts $`(p,1)`$ and for arbitrary sets of $`n`$ real three-dimensional vectors whose every three distinct elements are linearly independent.

## 1. Growth of an ordinary iterated sumset

Write $`tX`$ for the sums of $`t`$ elements of $`X`$, with repetitions allowed.

**Lemma.** Let $`E\subset\mathbb R^2`$ have $`m\ge3`$ points with no three collinear. If $`p_0\in E`$ and $`X=E-p_0`$, then for every integer $`t\ge2`$,

**(2)**

```math
|tX|\ge b\min\{t^2m^2,t^4m\}
```
for an absolute constant $`b>0`$.

**Proof.** If $`|tX|>t^4m`$, take $`b\le1`$. Otherwise apply the long-range inverse theorem in the torsion-free additive group $`\mathbb R^2`$, with growth exponent $`4`$ and $`0\in X`$. It gives a proper symmetric generalized arithmetic progression

```math
Q=\left\{\sum_{i=1}^r z_i g_i:z_i\in\mathbb Z,\ |z_i|\le L_i\right\}
\supseteq X,\qquad |Q|\le C_4t^{-r}|tX|.
```
Properness means that the parameter map on the integer box is injective. Round the $`L_i`$ down to integers and discard zero-length coordinates. The size bound still holds with the resulting rank $`r`$. [Nguyen–Vu, *Optimal inverse Littlewood–Offord theorems*, Theorem 3.2](https://arxiv.org/html/1004.3967#S3)

Let $`W_i=2L_i+1`$ and $`W=|Q|=\prod_i W_i`$. Since $`X`$ spans $`\mathbb R^2`$, the effective rank $`r`$ is at least two. Fixing all coordinates except $`i`$ gives a fiber whose image lies on a line, so at most two points of $`X`$ belong to its image. Thus $`m\le2W/W_i`$ for each $`i`$ and multiplication gives

```math
W\ge(m/2)^{r/(r-1)}.
```
For $`r=2`$ this gives $`W\ge m^2/4`$, for $`r=3`$ it gives $`W\ge(m/2)^{3/2}`$, and for $`r\ge4`$ it suffices to use $`W\ge m`$. Since $`|tX|\ge C_4^{-1}t^rW`$, the respective lower bounds, up to absolute constants, are $`t^2m^2`$, $`t^3m^{3/2}`$, and $`t^4m`$. The middle quantity is the geometric mean of the other two. This proves (2). $`\square`$

## 2. Translation counting

For a finite nonempty set $`S`$ of vectors, define $`d_S(x)=|(S+x)\setminus S|=\tfrac12|(S+x)\triangle S|`$. Then

**(3)**

```math
|(S+a)\cup(S+b)|=|S|+d_S(a-b),
\qquad d_S(x+y)\le d_S(x)+d_S(y).
```
The first identity follows by translating by $`-b`$. The second follows from the triangle inequality for symmetric difference and translation invariance.

If $`d_S(x)\le\eta|S|`$ for every $`x\in X`$ and $`t\eta<1`$, then each $`y\in tX`$ satisfies $`|S\cap(S+y)|\ge(1-t\eta)|S|`$. Counting ordered pairs in $`S^2`$ by their difference gives

**(4)**

```math
|S|^2=\sum_{y\in S-S}|S\cap(S+y)|\ge |tX|(1-t\eta)|S|,
\qquad |S|\ge(1-t\eta)|tX|.
```
The positive intersections ensure $`tX\subseteq S-S`$. Repetitions in $`tX`$ are allowed because (4) uses its elements as translation vectors.

## 3. Lower bound for a fixed layer

Let $`F(h,n)=\min\{h^2n^2,h^4n\}`$. We first prove $`|\Sigma_h(P)|\ge cF(h,n)`$ for $`1\le h\le n/4`$, by strong induction on $`h`$ simultaneously for all $`n`$. For $`h<200`$, fix $`h-1`$ points and vary the final point. This gives $`n-h+1\ge3n/4`$ different sums, while $`F(h,n)\le200^4n`$.

For $`h\ge200`$, take $`B\subseteq P`$ of size $`n_0=\lfloor n/2\rfloor`$, set $`s=\lfloor h/2\rfloor`$, and start with $`S=\Sigma_s(B)`$. Since $`n_0\ge4s`$, $`s\ge h/3`$, and $`n_0\ge n/3`$, the induction hypothesis gives

**(5)**

```math
|S|\ge cF(s,n_0)\ge(c/243)F(h,n).
```
Set $`\eta=40/h`$. Start with the unused points $`P\setminus B`$. While fewer than $`s`$ pairs have been chosen, look for two distinct unused points $`a,b`$ such that $`d_S(a-b)>\eta|S|`$. If such a pair exists, replace $`S`$ by $`(S+a)\cup(S+b)`$ and remove both points from the unused pool. Otherwise stop. After $`\ell`$ steps each value in $`S`$ is a sum of exactly $`s`$ points of $`B`$ and one point from each of the $`\ell`$ disjoint pairs. At least $`n-n_0-2\ell\ge n/2-h\ge n/4`$ unused points remain. Since $`0\le h-s-\ell\le h\le n/4`$, we can fix $`h-s-\ell`$ of the unused points and add their sum to every element of $`S`$. This embeds a translate of $`S`$ in $`\Sigma_h(P)`$.

If all $`s`$ steps are completed, (3) gives a growth factor of at least $`(1+40/h)^s`$. From $`s\ge h/3`$ and $`\log(1+40/h)\ge (40/h)/(1+40/h)\ge100/(3h)`$, this factor is at least $`e^{100/9}>243`$. Equation (5) then gives the required bound with the same $`c`$.

If the process stops early, let $`E`$ be the remaining unused pool, let $`m=|E|\ge n/4`$, and take $`p_0\in E`$ and $`X=E-p_0`$. The stopping condition gives $`d_S(x)\le\eta|S|`$ for all $`x\in X`$. Put $`t=\lfloor h/100\rfloor`$. Then $`t\ge2`$, $`t\ge h/200`$, and $`t\eta\le2/5`$. Equations (2) and (4) imply

```math
|S|\ge\tfrac35 |tX|
\ge\tfrac{3b}{5}\min\{t^2m^2,t^4m\}
\ge c_*F(h,n),\qquad
c_*=\frac{3b}{5}\min\left\{\frac{1}{200^2\,4^2},\frac{1}{200^4\,4}\right\}.
```
Thus $`c\le\min\{3/(4\cdot200^4),c_*\}`$ works in the base cases and in both induction branches.

For $`n/4<h\le n/2`$, choose a subset of size $`n_0=\lfloor n/2\rfloor`$ and take its layer of size $`s_0=\lfloor n_0/4\rfloor`$. For all sufficiently large $`n`$, the bound just proved gives $`\Omega(n^4)`$ sums there, since $`s_0`$ is proportional to $`n`$. Fix $`h-s_0`$ points outside the subset to translate that layer into $`\Sigma_h(P)`$. This proves the required lower bound because $`F(h,n)\le n^4`$. The finitely many smaller $`n`$ are covered by decreasing $`c`$, since every layer is nonempty.

Finally, if $`T=\sum_{p\in P}p`$, complementation gives $`\Sigma_{n-j}(P)=T-\Sigma_j(P)`$. The two layers have equal cardinality, so the lower bound holds for every $`1\le j<n`$.

## 4. Modular parabola

For every $`n\ge3`$, choose a prime $`n<p<2n`$ by Bertrand's postulate. For $`0\le x<n`$, let $`r_x\in\{0,\ldots,p-1\}`$ be the integer representative of $`x^2\bmod p`$. Take Erdős's modular parabola $`P_n=\{(x,r_x):0\le x<n\}`$. For three distinct points the determinant with rows $`(1,x,r_x)`$ is a Vandermonde determinant modulo $`p`$. The three differences of distinct $`x`$-coordinates are nonzero modulo $`p`$, so the integer determinant is nonzero. [Roth, *On a Problem of Heilbronn* (1951), bibliographic record](https://api.crossref.org/works/10.1112/jlms/s1-26.3.198) · [Companion proof, §4](proof.md#4-fixed-size-layers-and-a-matching-construction)

The two coordinates of an $`h`$-point sum are integers in $`[0,h(n-1)]`$ and $`[0,h(p-1)]`$, respectively. Therefore

```math
|\Sigma_h(P_n)|\le (h(n-1)+1)(h(p-1)+1)\le2h^2n^2.
```
By complementation the same bound holds for $`\Sigma_j(P_n)`$ with $`h=\min\{j,n-j\}`$. This proves the upper bound in (1) with a single point set for all layers at each $`n`$.

## 5. Equality of the planar and three-dimensional minima

For the lift $`A_P=\{(p,1):p\in P\}`$, the affine determinant test for three points gives linear independence of the corresponding three vectors. For each $`j`$, $`\Sigma_j(A_P)=\Sigma_j(P)\times\{j\}`$. Thus every planar layer cardinality is attained by a lifted set.

Conversely, let $`A\subset\mathbb R^3`$ have $`n\ge3`$ vectors with every three distinct elements linearly independent. The endpoints of each triple $`a,b,c`$ are affinely noncollinear, so $`\mathrm{span}(b-a,c-a)`$ is a two-dimensional subspace. Choose a line through the origin contained in none of these finitely many subspaces. A linear projection $`\pi`$ to $`\mathbb R^2`$ with this line as its kernel keeps the two differences in each triple linearly independent. In particular, $`\pi A`$ consists of $`n`$ distinct points with no three collinear. By linearity, $`\pi(\Sigma_j(A))=\Sigma_j(\pi A)`$, so $`|\Sigma_j(A)|\ge M(n,j)`$. The lift gives the reverse inequality for the minimum. The three minima therefore agree for every fixed $`0\le j\le n`$. Distinct layers of the lifted set have different third coordinates. Layers of a general three-dimensional set can share sums.

## 6. Related bounds

The companion proof gives $`\Omega((1+h)^4)`$ for a fixed layer. Sort the points by a linear functional with distinct values and apply that bound to the $`h`$-layer of each of the $`\lfloor n/(2h)\rfloor`$ consecutive full blocks of $`2h`$ points. The projections of sums from distinct blocks lie in disjoint intervals, giving $`\Omega(nh^3)`$ in total. In the square-root layer these two estimates are $`\Omega(n^2)`$ and $`\Omega(n^{5/2})`$, respectively. [Companion proof, §4](proof.md#4-fixed-size-layers-and-a-matching-construction)

Stanchescu's results for planar lattice sets with no three collinear concern two-term sums and differences. Wang's restricted-sumset bound uses the diameter of a normalized integer set. The displayed bound in Wang's theorem is at most $`2j(n-j)-n+2`$. Szemerédi and Vu's restricted-sumset structure theorem takes an integer set $`A\subseteq[1,N]`$ and assumes $`j^d|A|\ge C_dN`$ for a fixed positive integer $`d`$, while allowing the resulting progression to have rank one. The square-root-layer estimate above applies to arbitrary real planar point sets with no three collinear. [Stanchescu, *Planar sets containing no three collinear points and non-averaging sets of integers*](https://api.crossref.org/works/10.1016/S0012-365X%2801%2900441-1) · [Author’s lecture notes, Theorem 6, p. 15](https://www.fields.utoronto.ca/programs/scientific/07-08/harmonic_analysis/combinatorics/Stanchescu.pdf#page=15) · [Wang, preprint](https://arxiv.org/abs/2610.25073) · [Szemerédi–Vu, Theorem 7.1](https://arxiv.org/pdf/math/0507539#page=31)
