# A sufficiently dominant color makes the path the unique minimizing tree

**English** · [简体中文](weighted-tree-colorings-dominant-color-defects.zh-CN.md) · [Overview](weighted-tree-colorings.md)

Sections 3–5 give the short-tree estimates used in the absolute threshold theorem. [Threshold independent of the palette size](weighted-tree-colorings-dominant-color.md)

Give $`q\ge3`$ colors positive real weights $`w_1,\ldots,w_q`$. For a tree $`T`$ on $`n`$ vertices, write $`Z_T(w)`$ for the sum of $`\prod_{v\in V(T)}w_{\sigma(v)}`$ over all proper colorings $`\sigma`$. Let $`P_n`$ denote the path on $`n`$ vertices. Galvin, Marmorino, McMillon, Nir and Redlich ask whether $`P_n`$ minimizes this sum for every choice of weights. [Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)

**Theorem.** For every integer $`s\ge2`$ there is an effective $`R(s)`$ with the following property. Suppose the color weights take at most $`s`$ distinct values. Let $`X`$ be the weight of one color and $`S`$ the sum of all other color weights. If $`X/S\ge R(s)`$, then for every $`n`$ and every $`n`$-vertex tree $`T`$,

```math
Z_T(w)\ge Z_{P_n}(w),
```

with equality exactly when $`T`$ is a path. The same threshold applies to all multiplicities of the weight values and all distributions of the remaining weight $`S`$. In particular, at fixed $`q`$ one may take $`s=q`$. Section 6 gives a numerical formula for $`R(s)`$.

The proof first bounds the order of a smallest possible failure in terms of its leaves and the probability that two independent draws from the remaining colors differ. It then compares specified sets of edges on which both endpoints avoid the dominant color. The strict gain for a nonpath is proportional to that same probability, even as it tends to zero.

## 1. Shortening paths between vertices of degree different from two

Dividing every weight by $`S`$ divides both partition functions by $`S^n`$. Henceforth the distinguished color has weight $`t^2=X/S`$, with $`t\ge2`$, and the remaining weights $`p_i`$ sum to one. Put

```math
\rho=1-\sum_i p_i^2,\qquad z=n\rho.
```

There are at least two positive $`p_i`$, so $`\rho>0`$. Fix the weights. If strict comparison fails, take a nonpath $`T`$ of smallest order $`n`$ with $`Z_T\le Z_{P_n}`$. Let $`L`$ be its leaf count. Then $`L\ge3`$.

Let $`a_1,\ldots,a_r`$ be the distinct values of all the normalized weights, with multiplicities $`m_g`$, so $`2\le r\le s`$. Conditional coloring sums with a prescribed endpoint color are constant within each weight class. The transfer for a path on these classes is

```math
B_{gh}=(m_h-\mathbf1_{g=h})a_h,\qquad
\det(yI-B)=y^r-\sum_{j=1}^r c_j y^{r-j},
\qquad
c_j=\sum_{|J|=j}\left(\sum_{g\in J}m_g-1\right)\prod_{g\in J}a_g .
```

Indeed, $`B=\mathbf1(m_g a_g)_g^{\mathsf T}-\mathrm{diag}(a_g)`$, so its determinant follows by a rank-one expansion. All $`c_j`$ are nonnegative, $`c_2>0`$, and $`c_1>0`$ when $`r=2`$ since $`q\ge3`$.

A segment is a maximal path whose internal vertices have degree two. Fix all branches attached to its endpoints and vary its edge length $`\ell`$. The tree has partition function $`\sum_g m_ga_gF_g(B^\ell G)_g`$, where $`F,G`$ count the exterior branches conditional on the corresponding endpoint color and exclude that endpoint's weight. At length zero the endpoints are identified and the formula counts the resulting vertex weight once. The comparison path has the same dependence on $`\ell`$, with its other $`n-1-\ell`$ edges held fixed. Thus the difference $`\Delta_\ell`$ between the tree and its equal-order path satisfies

```math
\Delta_\ell=\sum_{j=1}^r c_j\Delta_{\ell-j}\qquad(\ell\ge r)
```

by Cayley–Hamilton. Every shorter difference is nonnegative by minimality, including zero for a path. For $`r\ge3`$, the $`j=2`$ term has $`\ell-2\ge1`$ and retains the branching degrees, so it is positive. For $`r=2`$, the $`j=1`$ term does the same. This contradicts the choice of $`T`$ and gives $`\ell\le s-1`$ on every segment.

The identity $`\sum_v(\deg v-2)_+=L-2`$, with $`x_+=\max(x,0)`$, bounds the number of branching vertices by $`L-2`$. Suppressing vertices of degree two leaves at most $`2L-3`$ edges. Thus, with $`D=2s`$,

**(1)**

```math
n\le 1+(s-1)(2L-3)\le DL.
```

## 2. Leaves, the path transfer, and bipartition sizes

Split the remaining colors into two disjoint sets of masses $`b\ge1/3`$ and $`o\ge\rho/3`$. If the largest $`p_i`$ is at least $`1/3`$, take it alone in the first set. Then $`1-b\ge\rho/2`$, since $`\rho\le1-b^2`$. Otherwise add colors to the first set until its mass reaches $`1/3`$. Its mass is then below $`2/3`$.

Let $`A_0,B_0`$ be the bipartition classes of $`T`$. For a vertex $`v`$ adjacent to $`k_v\ge1`$ leaves put $`\ell_v=\deg v-k_v`$. Begin with the distinguished color on $`A_0`$. At any chosen subset of the vertices $`v\in A_0`$ with $`k_v\ge1`$, remove the distinguished color from $`v`$ and assign it to the $`k_v`$ adjacent leaves. The resulting independent sets are distinct. The only edges with neither endpoint in such an independent set join a changed $`v`$ to a nonleaf neighbor. Assign each changed $`v`$ a remaining color from the set of mass $`o`$, and each of its nonleaf neighbors a color from the set of mass $`b`$. Shared neighbors contribute a single factor $`b`$, at least the product obtained by counting that neighbor once for each incident changed vertex. All other vertices outside the independent set can take any of the remaining colors. Summing over choices gives

```math
Z_T\ge t^{2|A_0|}Q_A,\qquad
Q_A=\prod_{\substack{v\in A_0\\ k_v\ge1}}
\left(1+o b^{\ell_v}t^{2(k_v-1)}\right).
```

Starting with $`B_0`$ gives $`Z_T\ge t^{2|B_0|}Q_B`$ with the analogous product, hence $`Z_T/t^n\ge\sqrt{Q_AQ_B}`$. Each leaf is counted once by its neighbor. Also $`\sum_v\ell_v\le2(n-1)\le2DL`$, where the sum runs over all vertices adjacent to leaves. At least $`L/2`$ leaves therefore have neighbors satisfying $`\ell_v\le4Dk_v`$. Put $`a=3^{-(4D+1)}`$ and $`\alpha=a/8`$. For each such neighbor and for $`t^2\ge3^{4D+1}`$,

```math
1+o b^{\ell_v}t^{2(k_v-1)}
\ \ge\ 1+\rho a\,(t^2/3^{4D})^{k_v-1}
\ \ge\ (1+\rho a)^{k_v}.
```

The last inequality uses $`(1+x)^k-1\le(2^k-1)x\le3^{k-1}x`$ for $`0\le x\le1`$. Taking logarithms and using $`\log(1+x)\ge x/2`$ on this interval gives

**(2)**

```math
Z_T/t^n\ge \exp(\alpha L\rho).
```

For the path use the symmetric transfer matrix $`H`$ with entries $`\sqrt{w_iw_j}`$ for $`i\ne j`$ and zeros on the diagonal, using the normalized weights. With $`v_i=\sqrt{p_i}`$ and $`K=vv^{\mathsf T}-\mathrm{diag}(p_i)`$ it has the form

```math
H=\begin{pmatrix}0&t v^{\mathsf T}\\ t v&K\end{pmatrix}.
```

Here $`\|v\|=1`$ and $`\|K\|\le1`$, since $`K`$ is symmetric and similar to a nonnegative matrix with row sums at most one. Also $`v^{\mathsf T}Kv=\rho`$ and $`\|Kv\|^2=\sum_i p_i(1-p_i)^2\le\rho`$. The Rayleigh quotient of $`(1,v)/\sqrt2`$ shows that the Perron eigenvalue $`\lambda`$ of $`H`$ is at least $`t`$. Eliminating the lower block of its eigenvector and expanding $`(\lambda I-K)^{-1}`$ gives

```math
\lambda^2=t^2\lambda v^{\mathsf T}(\lambda I-K)^{-1}v
\le t^2\left(1+\frac{\rho}{\lambda-1}\right).
```

Indeed, $`|v^{\mathsf T}K^jv|\le\|Kv\|^2\|K\|^{j-2}\le\rho`$ for $`j\ge2`$. Dividing by $`\lambda+t`$ after subtracting $`t^2`$ gives $`0\le\lambda-t\le t\rho/[2(t-1)]\le\rho`$. The vector $`y=(t,v)`$ satisfies $`Z_{P_n}=y^{\mathsf T}H^{n-1}y`$ and $`\|H\|=\lambda`$, so

**(3)**

```math
Z_{P_n}/t^n\le(t+t^{-1})\exp(n\rho/t).
```

Apply (1)–(3) to the supposed failure. If $`t\ge2D/\alpha`$, then

**(4)**

```math
(\alpha-D/t)L\rho\le\log(t+t^{-1})\le2\log t,
\qquad z\le J\log t,\qquad J=4D/\alpha.
```

Assume also $`t\ge\max\{4,16J^2\}`$. Since $`\log t\le\sqrt t`$, we have $`z/t\le1/4`$ and $`e^{2z/t}<2`$. Bound (3) gives $`Z_{P_n}/t^n<2t`$. Putting the distinguished color on the entire larger bipartition class gives $`Z_T/t^n\ge t^{\,\lvert |A_0|-|B_0|\rvert}`$. Consequently the two class sizes are equal at even order and differ by one at odd order.

## 3. Independent sets and defects on a path

The vertices of the distinguished color form an independent set $`I`$. Call an edge a *defect* if both its endpoints are outside $`I`$. The contribution of $`I`$ to $`Z_T/t^n`$ is $`t^{2|I|-n}`$ times the probability that independent samples from $`(p_i)`$ properly color the induced forest $`T-I`$. A nonempty defect set determines at most one independent set. Each defect fixes both endpoints outside $`I`$, and membership alternates along the remaining edges. With no defects the possibilities are the two bipartition classes.

Let $`f_j=\sum_i p_i(1-p_i)^j`$, the probability that all edges of a $`j`$-edge star are proper. We use

**(5)**

```math
f_1=\rho,\qquad \rho^2\le f_2\le\rho,\qquad f_2\ge\rho/2,\qquad f_3\ge\rho/4.
```

Jensen's inequality with probabilities $`p_i`$ gives $`f_2\ge\rho^2`$. For every integer $`j\ge2`$,

```math
f_j=\sum_{i\lt k}p_i p_k\bigl[(1-p_i)^{j-1}+(1-p_k)^{j-1}\bigr]
\ge 2^{1-j}\rho.
```

Indeed the two bases sum to at least one, and convexity bounds the sum of their $`(j-1)`$st powers from below by $`2(1/2)^{j-1}`$. This gives both remaining lower bounds in (5).

On $`P_n`$ let $`d`$ be the defect count and $`e`$ the number of endpoints in $`I`$. Counting incidences of the $`n-1-d`$ other edges with $`I`$ gives

**(6)**

```math
2|I|-n=e-1-d.
```

Write a nonempty defect set as $`j`$ maximal runs of consecutive edges. For fixed ordered positive run lengths, there are at most $`\binom nj`$ placements, by recording their ordered starting positions. The runs have disjoint vertex sets, so their probabilities multiply. Each run has probability at most $`\rho`$, and one with at least three edges has probability at most $`\rho^2`$ by its two disjoint end edges.

**Even order.** If $`n=2m`$, the normalized contribution from all path configurations with at least two defects is at most

**(7)**

```math
E_{\rm e}=\frac{z+z^2+6z^2(1+z)e^{2z/t}}{t^2}.
```

For two defects (6) forces $`e=1`$ and the factor is $`t^{-2}`$. There are at most $`n`$ touching pairs and $`n^2`$ disjoint pairs, with probabilities $`f_2\le\rho`$ and $`\rho^2`$. For $`d\ge3`$ the factor is at most $`t^{1-d}`$. One run contributes at most $`tn\rho^2\sum_{d\ge3}t^{-d}\le2n\rho^2/t^2`$. For two runs at least one has length at least two. The length factors sum to at most $`2/[t(t-1)^2]\le8/t^3`$, giving a total of at most $`4z^2/t^2`$ after multiplying by $`t\binom n2\rho^2`$. Three or more runs contribute at most

```math
t\sum_{j\ge3}\frac{(z/(t-1))^j}{j!}
\le\frac{4z^3}{3t^2}e^{2z/t}.
```

These estimates imply (7).

**Odd order.** If $`n=2m+1`$, the normalized path contribution from at least three defects is at most

**(8)**

```math
E_{\rm o}=\frac{12z^2(1+z)^2 e^{2z/t}}{t^3}.
```

When $`d=3`$, equation (6) forces $`e=1`$ and the factor is $`t^{-3}`$. For $`d\ge4`$ use $`t^{1-d}`$. For $`j=1,2,3`$, the sum over lengths after factoring out $`t^{-3}`$ is at most

```math
\binom{2}{j-1}+
\sum_{h\ge0}\binom{h+3}{j-1}2^{-h},
```

which gives $`3,10,15`$, respectively. With the placement counts and run probabilities this is at most $`t^{-3}(8z^2+5z^3/2)`$. For $`j\ge4`$ the bound is $`t\sum_{j\ge4}(z/(t-1))^j/j!\le(2/3)t^{-3}z^4e^{2z/t}`$. This proves (8).

## 4. Even order and pairs of zero-imbalance edges

By Section 2 the bipartition classes $`A,B`$ both have size $`m`$. For each edge $`e=ab`$ with $`a\in A,b\in B`$, let $`h_e`$ be the number of $`A`$ vertices minus the number of $`B`$ vertices in the component containing $`a`$ after deleting $`e`$. The opposite component has imbalance $`-h_e`$. At every $`v`$ the components away from $`v`$ partition $`T-v`$, giving

```math
\sum_{e\ni v}h_e=1,\qquad \sum_e h_e=m.
```

For a single defect $`e`$, select $`B`$ in the $`a`$ component and $`A`$ in the $`b`$ component. Then $`|I|=m-h_e`$ and the normalized contribution is $`\rho t^{-2h_e}`$. On the path each component used to define $`h_e`$ is an alternating interval ending in $`A`$. Thus the $`h_e`$ are $`0`$ or $`1`$, with exactly $`m`$ ones. Both trees have normalized zero-defect contribution $`2`$. Put $`W=\sum_e(-h_e)_+`$. The line $`\ell(h)=1-(1-t^{-2})h`$ agrees with $`t^{-2h}`$ at integers $`0,1`$. For other integers $`t^{-2h}\ge\ell(h)`$ by convexity. If $`h=-j<0`$, then $`t^{2j}-1\ge j(t^2-1)`$ gives

```math
t^{-2h}-\ell(h)\ge j(t^2+t^{-2}-2).
```

The sums of the linear terms on $`T`$ and $`P_n`$ agree. The difference between their single-defect contributions, in that order, is at least $`\rho W(t^2+t^{-2}-2)`$.

At a vertex $`v`$ let $`k_v`$ count incident edges with $`h_e=0`$, and let $`W_v=\sum_{e\ni v}(-h_e)_+`$. At most $`W_v`$ incident edges have a negative $`h_e`$, and at most $`1+W_v`$ have a positive $`h_e`$. Thus $`k_v\ge\deg v-1-2W_v`$, and

```math
\sum_v\binom{k_v}{2}\ge
\sum_v\bigl((\deg v-2)_+-2W_v\bigr)
=L-2-4W.
```

Each pair counted at $`v`$ gives an additional configuration with exactly those two defects. In the component of $`v`$ take $`I`$ to be the class opposite $`v`$. Reverse that assignment on the two outer components. Each outer component has imbalance zero, hence $`|I|=m`$. The defects meet at $`v`$ and contribute $`f_2`$. Distinct pairs give distinct defect sets. By (5) their sum is at least $`(\rho/2)(L-2-4W)_+`$. Since $`t^2+t^{-2}-2\ge2`$ for $`t\ge2`$, this gain together with the single-defect surplus is at least $`\rho(L-2)/2`$. After accounting for the entire path by (7),

**(9)**

```math
\frac{Z_T-Z_{P_n}}{t^n}\ge \frac{(L-2)\rho}{2}-E_{\rm e}.
```

## 5. Odd order and three-edge stars

Take $`|A|=m+1`$ and $`|B|=m`$. Define $`h_e`$ from the $`A`$ endpoint as above. The other component now has imbalance $`1-h_e`$. At each $`b\in B`$, and then summing over $`B`$, we have

```math
\sum_{e\ni b}h_e=2,\qquad \sum_e(h_e-1)=0,\qquad
W=\sum_e(1-h_e)_+=\sum_e(h_e-1)_+.
```

The zero-defect contribution is $`t+t^{-1}`$ for both trees. One defect $`e`$ gives normalized weight $`\rho t^{1-2h_e}`$ by reversing the assignment on its $`A`$-end component. On the odd path both leaves belong to $`A`$, so each such component is an alternating interval with its two ends in $`A`$ and $`h_e=1`$. Applying $`t^{2j}-1\ge j(t^2-1)`$ and $`t^{-2j}-1\ge j(t^{-2}-1)`$ for integers $`j\ge1`$ to the two signs of $`h_e-1`$ gives a tree surplus at one defect of at least

**(10)**

```math
\frac{\rho}{t}W(t^2+t^{-2}-2).
```

Call $`b\in B`$ regular if it has degree two and both incident $`h_e`$ are one. Write $`u`$ for the number of other vertices in $`B`$ and $`Q=m-u`$. Every irregular vertex is incident to an edge with $`h_e\ne1`$, and each such edge meets just one vertex of $`B`$. Integrality gives $`u\le2W`$. The degree sum in $`B`$ equals $`2m`$, so the irregular vertices have total degree $`2u`$.

Take distinct regular $`b,b'`$. At each take its edge pointing towards the other on their connecting path. Delete those two edges, take $`I=B`$ in the middle, and take $`I=A`$ in the outer components. Both outer components have imbalance $`1-h_e=0`$, so $`|I|=m`$. The defects meet exactly when $`b,b'`$ share an $`A`$ neighbor. With $`d'_a`$ the number of regular neighbors of $`a\in A`$, the number of meeting pairs is

```math
H_A=\sum_{a\in A}\binom{d'_a}{2}\ge\sum_{a\in A}(d'_a-1)
=m-1-2u.
```

Instead take the edge at each regular vertex that points away from the other. Select $`A`$ in the middle and $`B`$ in both outer components. Each outer component has imbalance one, so $`|I|=m-1`$, and the two defects are disjoint. Taking both edges at a single regular $`b`$ also gives $`|I|=m-1`$, this time with meeting defects. All of these pairs of edges are distinct. On a path these constructions exhaust the possibilities. Indeed, for distinct $`B`$ vertices, choosing one edge towards and the other away leaves the two forced unselected endpoints in opposite bipartition classes in the middle component. The middle assignment must alternate, which rules out that choice. The path has $`m-1`$ meeting pairs of the first kind.

Writing $`P_2,T_2`$ for the total normalized contributions with exactly two defects gives

```math
\begin{aligned}
P_2={}&t^{-1}\left[\binom m2\rho^2+(m-1)(f_2-\rho^2)\right]
       +t^{-3}\left[\binom m2\rho^2+m f_2\right],\\ T_2\ge{}&t^{-1}\left[\binom Q2\rho^2+H_A(f_2-\rho^2)\right]
       +t^{-3}\left[\binom Q2\rho^2+Q f_2\right].
\end{aligned}
```

Since $`\binom m2-\binom Q2\le um`$ and $`0\le f_2-\rho^2\le\rho`$,

**(11)**

```math
P_2-T_2\le \frac{\rho}{t}u(2+m\rho)
                 +\frac{\rho}{t^3}u(1+m\rho).
```

Now choose three edges at one $`a\in A`$ with regular $`B`$ endpoints. Delete them, select $`B`$ in the component of $`a`$, and select $`A`$ in the three outer components. The three imbalance-zero outer components keep $`|I|=m`$. Each choice gives its own three-defect set with normalized contribution $`f_3/t`$. For $`b\in B`$ the identity $`\deg b-2=\sum_{e\ni b}(1-h_e)`$ yields $`\sum_{b\in B}(\deg b-2)_+\le W`$. The total number of incidences removed from the $`A`$ degrees when they are replaced by $`d'_a`$ equals $`2u`$. Hence

```math
\sum_{a\in A}\binom{d'_a}{3}
\ge\sum_{a\in A}(d'_a-2)_+
\ge L-2-W-2u\ge L-2-5W .
```

Use (5), (10), (11), $`u\le2W`$ and the nonnegative star count. Together the configurations counted on $`T`$ exceed the path contribution through two defects by at least

```math
\frac{\rho}{t}\left[\frac{L-2}{4}+W K_0\right],
\quad
K_0=t^2+t^{-2}-2-2(2+m\rho)-2t^{-2}(1+m\rho)-5/4 .
```

Under the assumptions of (4) and $`z/t\le1/4`$, we have $`m\rho\le t/4`$. At $`t\ge4`$ this makes $`K_0>0`$, for instance by the lower bound $`t^2-6-5/4-t/2-(1+t/2)/t^2`$. Accounting for the remaining path terms by (8) gives

**(12)**

```math
\frac{Z_T-Z_{P_n}}{t^n}\ge \frac{(L-2)\rho}{4t}-E_{\rm o}.
```

## 6. An effective threshold independent of the remaining weights

The following constants depend only on $`s`$.

```math
\begin{gathered}
D=2s,\qquad \alpha=3^{-(4D+1)}/8,\qquad J=4D/\alpha,\\ T_s=\max\left\{
4,\ 3^{(4D+1)/2},\ 2D/\alpha,\ 16J^2,\ \bigl[1+2400D(1+J)^3\bigr]^2
\right\},\qquad R(s)=T_s^2.
\end{gathered}
```

Suppose $`t\ge T_s`$. All the size and balance estimates apply. We have $`n/(L-2)\le3D`$, $`z\le J\sqrt t`$ and $`e^{2z/t}<2`$. At even order (7) therefore gives

```math
\frac{E_{\rm e}}{(L-2)\rho/2}
\le \frac{6D(1+z)(1+12z)}{t^2}
\le \frac{6D(1+J)(1+12J)}{t}\le\frac12.
```

At odd order (8) gives

```math
\frac{E_{\rm o}}{(L-2)\rho/(4t)}
\le\frac{288D\,z(1+z)^2}{t^2}
\le\frac{288DJ(1+J)^2}{\sqrt t}\le\frac12.
```

Because $`L\ge3`$ and $`\rho>0`$, (9) and (12) both yield $`Z_T>Z_{P_n}`$. This rules out a smallest failure and proves the theorem at all orders.

The formula for $`R(s)`$ gives a sufficient threshold. The proof allows $`\rho`$ to approach zero at any rate with $`t,n`$ or the multiplicities. At the two-color boundary $`\rho=0`$ every proper coloring alternates between the bipartition classes. The resulting formula $`t^{2|A|}+t^{2|B|}`$ explains the possibility of equality for nonpaths at that boundary.
