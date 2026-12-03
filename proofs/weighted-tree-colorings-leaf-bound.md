# Leaf bounds and finite reductions for weighted tree colorings

**English** · [简体中文](weighted-tree-colorings-leaf-bound.zh-CN.md)

Fix $`q\ge 3`$ colors with positive weights $`w_1,\ldots,w_q`$. For a tree $`T`$, write

```math
Z_T(w)=\sum_{\sigma\ {\rm proper}}\prod_{v\in V(T)}w_{\sigma(v)}.
```

The statements below give an order-independent leaf bound for fixed unequal weights, a finite reduction for each fixed weight vector, and a neighborhood of the equal-weight point in which every nonpath is strictly larger than the path of the same order.

## 1. A leaf bound at fixed weights

Let

```math
A_{ij}=w_j{\bf 1}_{i\ne j},\qquad
\langle f,h\rangle_w=\sum_iw_if_ih_i.
```

The matrix $`A`$ is self-adjoint for this inner product. Let $`\lambda>0`$ be its Perron eigenvalue and choose a positive eigenvector $`p`$ with

```math
\sum_iw_ip_i^2=1.
```

Set

**(1)**

```math
P_{ij}=\frac{A_{ij}p_j}{\lambda p_i},\qquad
\pi_i=w_ip_i^2,\qquad
m=\sum_i\pi_i\log p_i,\qquad
g_i=\log p_i-m.
```

Then $`P`$ is a Markov matrix reversible for $`\pi`$, and $`\sum_i\pi_i g_i=0`$.

Generate a coloring process on a rooted tree by taking the root from $`\pi`$ and each child from the corresponding row of $`P`$, independently conditional on its parent. Every vertex has marginal law $`\pi`$. Direct multiplication of the transition probabilities gives

**(2)**

```math
\frac{Z_T(w)}{\lambda^{|T|-1}}
=e^{-2m}\,
 {\mathbb E}_T\exp\!\left(\sum_{v\in V(T)}
 (\deg_T(v)-2)g(X_v)\right).
```

Indeed, the probability of a proper coloring $`\sigma`$ in this process is

```math
\lambda^{-(|T|-1)}
\prod_{v\in V(T)}w_{\sigma(v)}
\prod_{v\in V(T)}p_{\sigma(v)}^{\,2-\deg_T(v)},
```

and the exponents $`2-\deg_T(v)`$ sum to $`2`$. Taking the reciprocal factor in (2) gives exponents $`\deg_T(v)-2`$ with sum $`-2`$.

Define

**(3)**

```math
c_g=\sum_i\pi_i\log\bigl((Pe^{-g})_i\bigr),\qquad
D_g=\log\left(\sum_i\pi_i(Pe^{-g})_i^2\right).
```

If $`L`$ is the number of leaves, condition on all nonleaf colors in (2). Integrating out the leaves and applying Jensen's inequality gives

**(4)**

```math
\frac{Z_T(w)}{\lambda^{|T|-1}}
\ge e^{-2m}e^{Lc_g}.
```

The nonleaf contribution has mean zero. Each leaf contributes the same mean $`c_g`$.

For the $`n`$-vertex path, only its two endpoints have nonzero coefficients in (2). With $`h=e^{-g}`$,

**(5)**

```math
{\mathbb E}_{P_n}e^{-g(X_1)-g(X_n)}
=\langle h,P^{\,n-1}h\rangle_\pi.
```

The symmetric matrix similar to $`A`$ is

```math
vv^{\mathsf T}-\mathrm{diag}(w),\qquad v_i=\sqrt{w_i}.
```

It is negative definite on $`v^\perp`$. Hence $`P`$ has one positive eigenvalue $`1`$, while all its other eigenvalues lie in $`[-1,0)`$. For $`n\ge2`$, $`\theta^{n-1}\le\theta^2`$ for every such eigenvalue. The spectral theorem therefore gives

**(6)**

```math
{\mathbb E}_{P_n}e^{-g(X_1)-g(X_n)}
\le \langle h,P^2h\rangle_\pi
=\sum_i\pi_i(Pe^{-g})_i^2=e^{D_g}.
```

When the weights are unequal, $`p_i`$ is proportional to $`(\lambda+w_i)^{-1}`$, so $`g`$ is nonconstant. Since $`q\ge3`$, some row of $`P`$ gives positive mass to two unequal values of $`g`$. Strict Jensen in that row and ordinary Jensen in the other rows give $`c_g>0`$.

Consequently, for every fixed unequal positive weight vector,

**(7)**

```math
L>\frac{D_g}{c_g}
\quad\Longrightarrow\quad
Z_T(w)>Z_{P_{|T|}}(w).
```

The threshold is independent of the order, arm lengths, and number of branching vertices. The cases with fewer than three vertices are paths.

## 2. Finite reduction for a fixed weight vector

Suppose the distinct weight values are $`a_1,\ldots,a_s`$, with multiplicities $`m_1,\ldots,m_s`$. Messages that are constant on each weight group are transferred by

**(8)**

```math
B_{ij}=m_ja_j-\delta_{ij}a_i
```

The characteristic polynomial is

**(9)**

```math
\det(zI-B)=z^s-\sum_{k=1}^s c_kz^{s-k},
\qquad
c_k=
\sum_{\substack{J\subseteq\{1,\ldots,s\}\\|J|=k}}
\left(\sum_{j\in J}m_j-1\right)\prod_{j\in J}a_j.
```

This follows by evaluating each principal minor as a rank-one determinant update. Every $`c_k`$ is nonnegative. If $`s\ge2`$, then $`c_2>0`$. When $`s=2`$, $`c_1>0`$ because $`q\ge3`$.

Suppress degree-two vertices of a nonpath tree and vary one resulting segment length $`\ell`$, allowing $`\ell=0`$ to contract the segment. The tree contribution and the path contribution are linear forms in $`B^\ell`$, with the same order shift. Therefore

**(10)**

```math
\Delta_\ell
=Z_{T_\ell}(w)-Z_{P_{|T_\ell|}}(w)
=\sum_{k=1}^s c_k\Delta_{\ell-k}
\qquad(\ell\ge s).
```

The endpoint factors remain in the tree term, and $`B^0`$ identifies the two endpoints and counts the merged vertex once.

Shortening or contracting a segment never increases the number of leaves. For $`s\ge3`$, the $`k=2`$ term in (10) retains a positive-length segment and a nonpath. For $`s=2`$, the $`k=1`$ term has this property because $`c_1>0`$. Thus strict inequalities on smaller nonpath instances propagate through the recurrence, even when another shortened instance is a path.

A tree with $`L`$ leaves has at most $`L-2`$ branching vertices and at most $`2L-3`$ maximal segments after suppression. Choose an integer

**(11)**

```math
L_0>\frac{D_g}{c_g},\qquad L_0\ge3.
```

At fixed unequal $`w`$, to establish $`Z_T(w)\ge Z_{P_{|T|}}(w)`$ for every tree it is enough to check the finite collection of nonpath skeletons with fewer than $`L_0`$ leaves and every segment length at most $`s-1`$. Their orders are at most

**(12)**

```math
1+(s-1)(2L_0-5).
```

The same finite list suffices for strictness on every nonpath once the reduced cases are strict. This is a finite criterion for each fixed weight vector. It does not by itself prove positivity for every reduced skeleton.

## 3. An order-independent neighborhood of equal weights

Scale the weights so that their average is $`1`$, and let the weights approach equality. Put

```math
\sigma^2=\sum_i\pi_i g_i^2,\qquad
\rho=-\frac1{q-1}.
```

The reversible symmetric form of $`P`$ converges to the matrix acting by $`\rho`$ on the mean-zero subspace. In particular, uniformly over mean-zero directions,

**(13)**

```math
\|Pg\|_\pi^2=(\rho^2+o(1))\sigma^2.
```

Writing $`u=Pe^{-g}-1`$, Taylor expansion with a uniform remainder gives

**(14)**

```math
c_g=\frac{1-\rho^2+o(1)}2\,\sigma^2,\qquad
D_g=(1+\rho^2+o(1))\,\sigma^2.
```

The error is uniform because $`\|g\|_\infty\to0`$, and the symmetric operator convergence is uniform on the finite-dimensional mean-zero subspace. Hence

**(15)**

```math
\frac{D_g}{c_g}\longrightarrow
\frac{2(1+\rho^2)}{1-\rho^2}
\le\frac{10}{3}<4.
```

There is therefore a neighborhood of the equal-weight point, excluding the point itself, in which every tree with at least four leaves is strictly larger than the path by (7). A three-leaf tree is a spider, and the [arm-merging identity](weighted-tree-colorings-three-colors.md#1-path-messages-and-merging-arms) gives strict path minimality for unequal weights. Thus, in this neighborhood, every nonpath tree satisfies

**(16)**

```math
Z_T(w)>Z_{P_{|T|}}(w).
```

At the equal-weight point itself, every tree has

```math
Z_T(w)=q(q-1)^{|T|-1}c^{|T|}
```

when all weights equal $`c>0`$.

## Scope

The leaf bound and the finite recurrence are rigorous structural reductions. A complete proof for arbitrary positive weights would still require positivity on the resulting finite reduced skeletons for every number of distinct weight values.
