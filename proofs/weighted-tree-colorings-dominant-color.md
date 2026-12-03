# An absolute dominant-color threshold for weighted proper colorings of trees

**English** · [简体中文](weighted-tree-colorings-dominant-color.zh-CN.md) · [Overview](weighted-tree-colorings.md) · [Proof of the local defect estimates](weighted-tree-colorings-dominant-color-defects.md)

Let $`q\ge3`$ colors have positive weights. For a tree $`T`$, let $`Z_T`$ be the sum over its proper colorings of the products of the assigned vertex weights. Designate one color of weight $`X`$, let $`S`$ be the sum of the remaining weights, and put

```math
t=\sqrt{X/S},\qquad p_i=w_i/S\ \ (i\ne0),\qquad
\rho=1-\sum_{i\ne0}p_i^2.
```

Here the designated color is indexed by $`0`$. Thus $`\rho>0`$ is the probability that two independent draws from the remaining colors differ.

**Theorem.** If $`X/S\ge10^{20}`$, every nonpath tree $`T`$ with $`n`$ vertices and $`L`$ leaves satisfies

**(1)**

```math
\log\frac{Z_T}{Z_{P_n}}\ge\frac{L\rho}{800t^2}>0.
```

In particular, the path is the unique minimizing tree of every order, up to isomorphism. The threshold is independent of the number of colors, the number of distinct weights, their multiplicities, and the distribution of $`S`$. It is a sufficient constant for the weighted-coloring problem of Galvin, Marmorino, McMillon, Nir and Redlich. [Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)

Divide the weights by $`S`$. This preserves every ratio of partition functions of equal-order trees, and the normalized weights are $`w_0=t^2`$ and $`w_i=p_i`$ for $`i\ge1`$. Throughout, $`t\ge10^{10}`$. Write $`x=n\rho`$ and $`y=L\rho`$. We first obtain a quantitative bound for all trees with $`n\le28L`$. We then transfer this bound to arbitrary trees by replacing long paths between vertices of degree different from two.

## 1. Estimates for trees of order at most $`28L`$

Put $`b_i=\sqrt{w_i}`$, $`v=(\sqrt{p_i})_{i\ge1}`$, and use the symmetric matrix

```math
H_{ij}=\sqrt{w_iw_j}\,\mathbf1_{\{i\ne j\}},
\qquad
H=\begin{pmatrix}0&t v^{\mathsf T}\\t v&G\end{pmatrix},
\qquad G=vv^{\mathsf T}-\mathrm{diag}(p_i).
```

Let $`\lambda`$ be its Perron eigenvalue. We use

**(2)**

```math
t\le\lambda\le t+\rho,\qquad
Z_{P_n}/t^n\le(t+t^{-1})e^{x/t}.
```

Indeed, $`\|v\|=1`$, $`\|G\|\le\|G\|_{\mathrm F}=\sqrt{\rho}\le1`$, $`v^{\mathsf T}Gv=\rho`$, and $`\|Gv\|^2=\sum_i p_i(1-p_i)^2\le\rho`$. The Rayleigh quotient at $`(1,v)/\sqrt2`$ gives $`\lambda\ge t`$. Eliminating the lower block of a Perron vector yields $`\lambda^2=t^2\lambda v^{\mathsf T}(\lambda I-G)^{-1}v\le t^2(1+\rho/(\lambda-1))`$, by the geometric series and $`|v^{\mathsf T}G^jv|\le\rho`$ for $`j\ge1`$. Thus $`\lambda-t\le t\rho/[2(t-1)]\le\rho`$. The path identity $`Z_{P_n}=b^{\mathsf T}H^{n-1}b`$, where $`b=(b_i)_i`$, proves (2).

For a nonpath tree, let $`\mathcal V`$ be the set of vertices adjacent to leaves and let $`g=|\mathcal V|`$. Write $`k_v`$ for the number of leaf neighbors of $`v\in\mathcal V`$ and $`\ell_v=\deg v-k_v`$. Since these vertices all have degree at least two and $`\sum_v(\deg v-2)_+=L-2`$,

**(3)**

```math
\sum_{v\in\mathcal V}k_v=L,\qquad
\sum_{v\in\mathcal V}\ell_v\le 2g-2\le2L-2.
```

Split the remaining colors into two disjoint sets of masses $`\beta`$ and $`o=1-\beta`$ so that $`\beta\ge1/2`$ and $`a=o\beta^2\ge\rho/8`$. If one $`p_i\ge1/2`$, take it alone for the first set. Then $`\rho\le1-\beta^2\le2(1-\beta)`$ and $`\beta^2\ge1/4`$. Otherwise find a set of mass in $`[1/3,2/3]`$. A singleton of mass at least $`1/3`$ works, and if all masses are smaller, add colors until their mass first reaches $`1/3`$. Use the larger of that set and its complement for the first set. Now $`\beta\in[1/2,2/3]`$ and $`\beta^2(1-\beta)\ge1/8\ge\rho/8`$.

Assign the designated color to one bipartition class. Choose any subset of its vertices $`v\in\mathcal V`$ and move the designated color from each $`v`$ to its $`k_v`$ leaves. Different choices produce different independent sets of vertices in that color. On the complementary forest, assign the changed vertices colors from the set of mass $`o`$ and their nonleaf neighbors colors from the set of mass $`\beta`$. Every remaining edge then has differently colored endpoints. A shared nonleaf neighbor incurs its restriction only once. Summing over the subsets, applying this construction to both bipartition classes, and taking the geometric mean gives

```math
(Z_T/t^n)^2\ge
\prod_{v\in\mathcal V}\left(1+o\beta^{\ell_v}t^{2(k_v-1)}\right).
```

Apply Jensen's inequality to the increasing convex function $`u\mapsto\log(1+o e^u)`$ over the $`g`$ factors. Their exponents have average at least $`2\log\beta+2(L/g-1)\log t`$, by (3) and $`\log\beta\le0`$. Consequently the logarithm of the product is at least $`gF(L/g)`$, where $`F(r)=\log(1+a t^{2(r-1)})`$. This function is convex and

```math
F'(1)=\frac{2a\log t}{1+a}\ge a\ge F(1),
```

since $`a=\beta^2(1-\beta)\le4/27`$ and $`2\log2>1+4/27`$. Because $`L/g\ge1`$, the tangent inequality gives $`gF(L/g)\ge LF(1)`$. Using $`a\ge\rho/8`$ and $`\log(1+u)\ge u/(1+u)`$ yields

**(4)**

```math
Z_T/t^n\ge(1+\rho/8)^{L/2}\ge e^{y/18}.
```

Assume for the rest of this section that $`n\le28L`$. If $`y\ge72\log t`$, then $`x\le28y`$, $`28/t\le1/72`$ and $`\log(t+t^{-1})\le2\log t\le y/36`$. Equations (2) and (4) give $`\log(Z_T/Z_{P_n})\ge(1/18-1/72-1/36)y=y/72`$.

It remains to consider

**(5)**

```math
y\lt 72\log t,\qquad x\le U=2016\log t.
```

At $`t_*=10^{10}`$ we have $`U<47000`$. Since $`\log(t)/t`$ decreases for $`t\ge t_*`$, throughout (5) we have $`x/t<4.7\cdot10^{-6}`$, $`e^{2x/t}<2`$ and $`Z_{P_n}/t^n<2t`$. If the two bipartition sizes differ by at least two, assigning the designated color to the larger class gives $`Z_T/t^n\ge t^2`$. In that case $`\log(Z_T/Z_{P_n})\ge\log(t/2)\ge y/(384t^2)`$ by (5).

Suppose now that the two class sizes differ by at most one. This balance, positivity of the remaining colors, $`t\ge4`$ and $`x/t\le1/4`$ suffice for the following local estimates.

**(6)**

```math
\begin{aligned}
\frac{Z_T-Z_{P_n}}{t^n}
&\ge \frac{(L-2)\rho}{2}-E_{\rm e},
& E_{\rm e}&=\frac{x(1+x)(1+6x e^{2x/t})}{t^2}
&& (n\ \text{even}),\\ \frac{Z_T-Z_{P_n}}{t^n}
&\ge \frac{(L-2)\rho}{4t}-E_{\rm o},
& E_{\rm o}&=\frac{12x^2(1+x)^2e^{2x/t}}{t^3}
&& (n\ \text{odd}).
\end{aligned}
```

In even order the first term comes from one defect and from pairs of incident edges with balanced components after deletion. In odd order the first term comes from comparing single defects, paired defects at degree-two vertices in the smaller bipartition class, and three-edge stars centered in the larger class. A defect is an edge both of whose endpoints avoid the designated color. The estimates for the remaining path terms and the combinatorial proofs of (6) are given in Sections 3–5 of the companion proof, equations (7)–(12). [Local path and tree estimates](weighted-tree-colorings-dominant-color-defects.md)

Since $`L\ge3`$ and $`n\le28L`$, we have $`n/(L-2)\le84`$. Therefore

**(7)**

```math
\frac{E_{\rm e}}{(L-2)\rho/2}
\le\frac{168(1+U)(1+12U)}{t^2},
\qquad
\frac{E_{\rm o}}{(L-2)\rho/(4t)}
\le\frac{8064U(1+U)^2}{t^2}.
```

At $`t=t_*`$, substituting $`47000`$ for $`U`$ puts the right sides below $`5\cdot10^{-8}`$ and $`0.009`$, respectively. They decrease thereafter because $`(\log t)^j/t^2`$ decreases for $`0\le j\le3`$ on this range. In particular, each is less than $`1/8`$. By (6) the normalized surplus is at least $`(L-2)\rho/4`$ in even order and $`(L-2)\rho/(8t)`$ in odd order. In either case it is at least $`(L-2)\rho/(32t)`$. Divide by $`Z_{P_n}/t^n<2t`$ and use $`L-2\ge L/3`$. This gives $`Z_T/Z_{P_n}\ge1+y/(192t^2)`$. By (5) the added term is less than one, so $`\log(1+u)\ge u/2`$ applies. Together with the large-$`y`$ and unbalanced cases, this proves

**(8)**

```math
\log(Z_T/Z_{P_n})\ge y/(384t^2)
\qquad\text{for every nonpath with }n\le28L.
```

## 2. A relative entry estimate for long path segments

Put $`K=H/\lambda`$ and $`\eta=\sqrt{\rho}/t`$. The largest eigenvalue of $`K`$ is $`1`$. Write $`\zeta`$ for the smallest. The rank-one representation $`H=bb^{\mathsf T}-\mathrm{diag}(w_i)`$ is negative definite on $`b^\perp`$, so $`\zeta<0`$. Also $`H^2`$ is entrywise positive for $`q\ge3`$, which gives $`-1<\zeta`$. Interlacing with $`G`$, whose spectral norm is at most $`\sqrt{\rho}`$, puts every eigenvalue of $`K`$ between these two extreme ones in $`[-\eta,\eta]`$.

Fix an integer $`d>14`$. The number $`\zeta^d`$ lies between $`\zeta^{13}`$ and $`\zeta^{14}`$. Choose $`\theta_d\in[0,1]`$ with

```math
\theta_d\zeta^{13}+(1-\theta_d)\zeta^{14}=\zeta^d,
\qquad Q_d=\theta_d K^{13}+(1-\theta_d)K^{14}.
```

On the $`1`$ and $`\zeta`$ eigenspaces the operators $`K^d`$ and $`Q_d`$ agree. At every other eigenvalue $`h`$ the absolute scalar difference is at most $`2h^2\eta^{11}`$. Thus $`K^d-Q_d=K E K`$ for a symmetric matrix $`E`$ of norm at most $`2\eta^{11}`$, by spectral decomposition. The $`i`$th standard basis vector $`e_i`$ satisfies $`\|Ke_i\|^2=w_i\sum_{j\ne i}w_j/\lambda^2\le5w_i/4`$ for $`t\ge2`$. It follows that

**(9)**

```math
|(K^d-Q_d)_{ij}|\le(5/2)b_i b_j(\sqrt{\rho}/t)^{11}.
```

To compare this with the entry itself, consider length-three walks. When $`i=j=0`$, summing over their two internal colors gives $`(H^3)_{00}/b_0^2=\rho`$. If precisely one endpoint is $`0`$, choosing the internal vertex farther from it to be $`0`$ gives a lower bound $`t^2`$ for $`(H^3)_{ij}/(b_i b_j)`$. When both endpoints are other colors, choosing the first internal vertex to be $`0`$ gives a lower bound $`t^2(1-p_j)`$. Here $`1-p_j\ge\rho/2`$ since $`\rho\le1-p_j^2`$. Thus $`H^3\ge(\rho/2)bb^{\mathsf T}`$ entrywise.

The Perron equation for $`H`$ gives $`\sum_i w_i/(\lambda+w_i)=1`$ and the Perron vector $`u_i=b_i/(\lambda+w_i)`$. Since $`b\ge\lambda u`$ and $`K`$ is nonnegative, $`K^{d-3}b\ge\lambda u`$ for every $`d\ge3`$. Multiplying the length-three bound on the left by $`K^{d-3}`$ and including its normalization gives

**(10)**

```math
(K^d)_{ij}\ge
\frac{\rho b_i b_j}{2\lambda^2(\lambda+t^2)}
\ge\frac{\rho b_i b_j}{9t^4}.
```

For the second inequality use $`\lambda\le t+1`$, $`t\ge2`$. Dividing (9) by (10) bounds the relative error by $`(45/2)\rho^{9/2}/t^7\le23\rho/t^7`$. In particular,

**(11)**

```math
(1-\varepsilon)K^d\le Q_d\le(1+\varepsilon)K^d
\quad\text{entrywise},\qquad \varepsilon=23\rho/t^7.
```

The factor $`\rho`$ in this relative error permits comparison with (8) even arbitrarily close to the two-color boundary.

## 3. Returning to trees of arbitrary order

Suppress the vertices of degree two in $`T`$. Each edge of the resulting tree corresponds to a path segment of positive length $`d_j`$. There are at most $`2L-3`$ segments, because the number of vertices of degree at least three is at most $`L-2`$. For an assignment of colors to the retained vertices, multiply $`(K^{d_j})_{i(u),i(v)}`$ over segments with endpoints $`u,v`$, and also multiply

```math
\prod_v w_{i(v)}^{\,1-\deg(v)/2}.
```

The sum over these assignments is exactly $`Z_T/\lambda^{n-1}`$. In each matrix product, every edge supplies a square root of its endpoint weights. A degree-two internal vertex therefore receives its full weight, and the displayed factor adjusts the exponent at each retained vertex to one. Represent $`P_n`$ in the same way by partitioning it into consecutive segments with the same list of lengths, in any fixed order.

Replace each $`K^{d_j}`$ with $`d_j>14`$ by $`Q_{d_j}`$ in both expressions. Multilinearity now gives a common probability distribution over choices of shortened lengths. For each long segment independently choose $`13`$ with probability $`\theta_{d_j}`$ and $`14`$ otherwise. Each choice produces a new tree and a path of the same order $`n'`$, since it uses the same replacement lengths on both sides. The corresponding two terms are $`Z_{T'}/\lambda^{n'-1}`$ and $`Z_{P_{n'}}/\lambda^{n'-1}`$. All segment lengths stay positive, so $`T'`$ retains its branching degrees and $`L`$ leaves, and $`n'\le1+14(2L-3)\le28L`$. By (8), each tree term is at least $`\exp(y/(384t^2))`$ times its path term. Averaging preserves this inequality.

All factors in the two sums are nonnegative. Reversing the replacements by (11) costs at most

```math
(2L-3)\log\frac{1+\varepsilon}{1-\varepsilon}
\le6L\varepsilon=\frac{138y}{t^7}
```

in the original log ratio. Here $`\log((1+u)/(1-u))\le3u`$ for $`0\le u\le1/2`$ and $`\varepsilon<1/2`$. The original tree therefore satisfies

```math
\log\frac{Z_T}{Z_{P_n}}
\ge y\left(\frac1{384t^2}-\frac{138}{t^7}\right)
\ge \frac{y}{800t^2}.
```

This proves (1). At the boundary with just two positive colors, $`\rho=0`$ and the normalized partition function of a tree with bipartition sizes $`a,b`$ equals $`t^{2a}+t^{2b}`$. Trees with the same two part sizes then tie.
