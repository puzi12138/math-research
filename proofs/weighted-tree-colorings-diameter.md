# Path minimality for trees of diameter at most four and even-order trees of diameter five

**English** · [简体中文](weighted-tree-colorings-diameter.zh-CN.md) · [Overview](weighted-tree-colorings.md)

Give each of $`q\ge3`$ colors a positive real weight $`w_i`$. Different colors may have the same weight. For a tree $`T`$ on $`n`$ vertices, let $`Z_T`$ be the sum over proper colorings of the product of the vertex weights. Write $`P_n`$ for the path on $`n`$ vertices. Diameter counts edges in a longest path.

**Theorem.** If $`T`$ has diameter at most four, or has diameter five and even order, then $`Z_T\ge Z_{P_n}`$. At unequal color weights equality holds exactly when $`T`$ is a path. For a common weight $`c`$, every tree has value $`q(q-1)^{n-1}c^n`$. Both the order and the vertex degrees are unrestricted within the stated classes.

A directed central-edge estimate proves the comparison for every odd-order tree of diameter five. The last section explains why the symmetric estimate alone falls short at odd order. The general tree question remains open. [Odd-order proof](weighted-tree-colorings-diameter-five-all.md) · [Diameter-six theorem](weighted-tree-colorings-diameter-six.md) · [Galvin et al., Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)

## 1. A center for diameter at most four

A middle vertex of a diameter is within distance $`\lceil\mathrm{diam}(T)/2\rceil`$ of every vertex. Thus diameter at most four is equivalent to the existence of a vertex of eccentricity at most two. The single-vertex case is immediate. Choose a vertex $`o`$ within distance two of every vertex. Write $`r=\deg(o)\ge1`$. Each of its $`r`$ neighbors has $`k_j\ge0`$ leaf children, with $`K=\sum_jk_j`$ and $`n=1+r+K`$.

Divide all weights by the Perron eigenvalue of $`A_{ij}=w_j{\bf1}_{i\ne j}`$, and use $`w_i,A`$ for the rescaled quantities. This multiplies the partition function of each $`n`$-vertex tree by $`\lambda^{-n}`$, where $`\lambda`$ is the original Perron eigenvalue. The rescaled matrix has Perron eigenvalue one throughout Sections 1–3. Write $`\int f=\sum_iw_if_i`$, $`W=\int1`$, $`M_j=A^j{\bf1}`$, and $`N_j=\int M_j=Z_{P_{j+1}}`$. In particular $`N_0=W`$. The matrix is self-adjoint for $`\langle f,h\rangle=\int fh`$. Its symmetric conjugate is congruent to $`{\bf1}{\bf1}^{\mathsf T}-I`$, and $`A^2`$ is entrywise positive. All other eigenvalues are therefore $`-t`$ with $`0\lt t\lt 1`$. The Perron vector $`p_i=1/(1+w_i)`$ has $`\int p=1`$ by the secular equation. Hence

**(1)**

```math
 N_j=C+(-1)^j B_j,\qquad B_j=\sum_t c_t t^j,\qquad
 C=\frac{(\int p)^2}{\int p^2}\gt 1.
```

Here $`c_t\ge0`$ is the squared norm of the projection of $`{\bf1}`$ on the corresponding eigenspace. The bound on $`C`$ follows from $`0\lt p_i\lt 1`$. At unequal weights at least one $`c_t`$ is positive, since the row sums of $`A`$ are unequal. In particular $`N_1\lt C`$, $`N_j\le W`$, and $`N_j\le N_2`$ for $`j\ge2`$.

Put $`g=M_1`$, $`U=M_2=Ag`$ and $`V=A(g^2)`$, with powers taken coordinatewise. Conditional on the center color, a neighbor with $`k`$ leaf children contributes $`H_k=A(g^k)`$. Thus

```math
 Z_T=\int\prod_{j=1}^r H_{k_j}.
```

For each color $`i`$, $`\log H_s(i)`$ is convex in real $`s\ge0`$ by Hölder's inequality. If $`k_j\ge k_h+2`$, transferring one leaf from $`j`$ to $`h`$ gives a product at most as large in every coordinate. At unequal weights choose two colors with different weights and a third color $`i`$ as the center color. The corresponding row includes two distinct positive values of $`g`$, so its logarithmic convexity is strict. The integral decreases strictly. Repeated transfers lower $`\sum_j k_j^2`$ and reach the profile whose entries differ by at most one. It suffices to compare this balanced tree with the path of the original order.

## 2. Sparse and dense profiles

If $`K\le r`$, the balanced tree has arms of lengths one and two. Here is the path comparison for any spider. For colors with $`w_i\gt w_j`$, induction gives $`M_a(i)\lt M_a(j)`$ for $`a\ge1`$ and $`w_iM_a(i)\gt w_jM_a(j)`$ for $`a\ge0`$. Indeed,

```math
 (Af)_j-(Af)_i=w_if_i-w_jf_j,\qquad
 w_i(Af)_i-w_j(Af)_j=(w_i-w_j)\sum_{h\ne i,j}w_hf_h+w_iw_j(f_j-f_i).
```

Join two arms of lengths $`a,b`$ into one arm of length $`a+b`$ by detaching the second arm from the center and reattaching it to the tip of the first arm. If a third arm remains, its message and those of the other remaining arms form a product, strictly decreasing across different weights, denoted by $`F`$. By self-adjointness, at unequal weights the old value minus the new value is

```math
 \frac12\sum_{i,j}w_i(A^a)_{ij}(F_i-F_j)(M_b(i)-M_b(j))\gt 0 .
```

All off-diagonal entries of $`A^a`$ are positive, which gives strictness. Repeating gives a path. If the balanced tree already is a path, any distinct original profile decreased strictly during balancing. This argument also covers $`r=1,2`$.

For $`K\ge2r`$ there is a stronger comparison. Give color $`i`$ probability $`\rho_i=w_i/W`$, put $`\ell=1/W\in(0,1)`$, and set $`Y_i=1-\rho_i`$. Then $`g_i=Y_i/\ell`$ and the secular equation gives $`\mathbb E[(Y-\ell)/(1+\ell-Y)]=0`$. For $`0\le y\le1`$,

```math
 y^3-\ell^3-\frac{3\ell^2(y-\ell)}{1+\ell-y}
 =\frac{(y-\ell)^2}{1+\ell-y}
   \big[-y^2+(1-\ell)y+2\ell-\ell^2\big].
```

The concave quadratic in brackets takes the positive values $`\ell(2-\ell)`$ and $`\ell(1-\ell)`$ at the endpoints. Hence $`\mathbb E[g^3]\gt 1`$ at unequal weights, and the power-mean inequality gives $`\mathbb E[g^s]\gt 1`$ for every real $`s\ge3`$. Logarithmic convexity at each center color and Jensen's inequality over that color now give

```math
 \frac{Z_T}{W}\ge\mathbb E[H_{K/r}^r]\ge(\mathbb E H_{K/r})^r
   =(\mathbb E[g^{1+K/r}])^r\gt 1 .
```

The equality uses self-adjointness. Since $`N_{r+K}\le W`$, this proves strict comparison, including $`K=2r`$. In the original scale the stronger bound is $`Z_T\gt (\sum_i w_i)\lambda^{n-1}`$, where $`\lambda`$ is the original Perron eigenvalue.

## 3. The intermediate profiles

Suppose $`r\lt K\lt 2r`$ and the weights are unequal. The balanced tree has $`x=2r-K`$ neighbors with one leaf child and $`y=K-r`$ neighbors with two. Both counts are positive. It has $`2x+3y`$ edges and value $`\int U^xV^y`$. The case $`x=0`$ belongs to the dense range above.

If $`x\ge2`$, Cauchy–Schwarz in each row of $`A`$ gives $`Vg\ge U^2`$. Set $`h=(x+2y)/(y+1)\ge2`$. Hölder's inequality gives

```math
 \int U^xV^y\ge\int U^{x+2y}g^{-y}
 \ge\frac{(\int U^h)^{y+1}}{N_1^y}.
```

Since $`\int pU=\int p`$, Hölder's inequality and interpolation on the finite measure $`\sum_iw_i\delta_i`$ yield

```math
 \|U\|_h\ge\frac{\|p\|_1}{\|p\|_{h/(h-1)}},\qquad
 \|p\|_{h/(h-1)}\le\|p\|_1^{1-2/h}\|p\|_2^{2/h}.
```

Thus $`\int U^h\ge C`$. Since $`y\ge1`$ and $`B_1\gt 0`$, (1) implies

```math
 \int U^xV^y\ge C(C/N_1)^y\ge C^2/N_1\gt C+B_1\ge N_{2x+3y}.
```

Indeed $`N_1=C-B_1\gt 0`$, so the strict inequality has positive difference $`B_1^2/N_1`$.

For $`x=1`$, use $`g_i=W-w_i`$ and $`U_i=N_1-w_ig_i`$ to get $`g^2=U+Wg-N_1`$. By self-adjointness,

```math
\begin{aligned}
 \int UV-N_2
 &=N_5+WN_4-N_1N_3-N_2
 \\[0pt] &=\sum_t c_t(1+t^3)\big[C(1+t)-t^2\big]+B_0B_4-B_1B_3\gt 0 .
\end{aligned}
```

Each nonzero linear summand is positive by (1), and the last difference equals
$`\tfrac12\sum_{s,t}c_sc_t(s-t)(s^3-t^3)\ge0`$. Finally Jensen's inequality under the probability weights $`w_iU_i/N_2`$ gives

```math
 \int UV^y\ge\frac{(\int UV)^y}{N_2^{y-1}}\gt N_2\ge N_{2+3y}.
```

This includes $`y=1`$. All possible balanced profiles have now been covered. The equal-weight formula follows by choosing a root color and then one of $`q-1`$ colors at each remaining vertex.

## 4. Even order and diameter five

Consider a diameter-five tree of even order with unequal color weights. Take its central edge. Write $`c`$ for the total number of exterior neighbors of the two endpoints and $`k`$ for their total number of children. These children are leaves. Each side has height two, so $`c,k\ge2`$, and $`S=c+k=n-2`$ is even. If $`k\ge c`$, the exterior layer sizes $`c,k`$ are nondecreasing. The two-sided distance-layer theorem gives the comparison, strictly for every nonpath. [Nondecreasing distance layers](weighted-tree-colorings-layer-widths.md)

Suppose $`k\lt c`$. Return to the original color weights and set $`A_{ij}=w_j{\bf1}_{i\ne j}`$, $`M_b=A^b{\bf1}`$ and $`L_b=\sum_i w_iM_b(i)`$. Given an endpoint color, an exterior neighbor with $`t`$ leaf children contributes $`H_t=A(M_1^t)`$, with pointwise powers. Its logarithm in each coordinate is convex as a function of $`t`$. Draw endpoint colors $`(I,J)`$ with law $`w_i A_{ij}/L_1`$. Averaging the two orientations and taking the geometric mean gives

```math
\frac{Z_T}{L_1}\ge \mathbb E\prod_{a=1}^{c}
   [H_{t_a}(I)H_{t_a}(J)]^{1/2},\qquad \sum_a t_a=k .
```

For each $`I,J`$, convexity permits reducing the right side by balancing the nonnegative integer exponents until they differ by at most one. This leaves $`c-k`$ factors with $`t=0`$ and $`k`$ with $`t=1`$, with $`H_0=M_1,H_1=M_2`$. Both positive exponents $`(c-k)/2`$ and $`k/2`$ are at least one because $`c-k`$ is even and $`k\ge2`$.

Order the color labels by nondecreasing weight, breaking ties arbitrarily. Write $`I_0=\min(I,J)`$ and $`J_0=\max(I,J)`$. Given $`I_0=i`$, $`J_0`$ has probabilities proportional to $`w_j`$ on $`j\gt i`$, so its conditional law is stochastically increasing in $`i`$. Any two coordinatewise nonincreasing functions of $`(I_0,J_0)`$ have nonnegative covariance. Indeed, their conditional covariance given $`I_0`$ is nonnegative by the one-variable covariance inequality, and their two conditional means are nonincreasing in $`I_0`$ by the stochastic ordering. This applies to the products $`M_b(I)M_b(J)`$, $`b=1,2`$, by the path-message monotonicity in Section 2. Applying association to their powers, then Jensen separately, yields

```math
\frac{Z_T}{L_1}\ge
\left(\frac{L_3}{L_1}\right)^{(c-k)/2}
\left(\frac{L_5}{L_1}\right)^{k/2}.
```

Here $`\mathbb E[M_b(I)M_b(J)]=L_{1+2b}/L_1`$ by reversibility. The balancing compares factors inside the lower bound for each fixed endpoint pair.

The function $`D(u)=\log(L_{1+u}/L_1)`$ on nonnegative even integers has a strictly concave extension at unequal weights. In the notation of (1), $`L_j=\lambda^{j+1}N_j`$ because Section 1 rescaled both the vertex weights and the transfer matrix. Thus $`D(u)=u\log\lambda+\log[(C-\sum_t c_t t^{1+u})/N_1]`$ on even integers. The expression inside the logarithm stays positive and is strictly concave for real $`u\ge0`$, since some $`c_t\gt 0`$. Its logarithm is strictly concave as well, and $`D(0)=0`$. Since $`S\gt 4`$, $`D(2)\gt 2D(S)/S`$ and $`D(4)\gt 4D(S)/S`$. Multiplying by the two exponents above gives a strict lower bound of $`D(S)`$ for the logarithm. The same-order path has $`1+S`$ edges, giving $`Z_T\gt L_{1+S}=Z_{P_n}`$. [Endpoint association for general odd lengths](weighted-tree-colorings-endpoint-association.md)

## 5. The odd-order boundary

Consider only the initial symmetric lower bound in this proof, or the same bound at any odd path with degree-two interior. At the two-color limit $`a,b\gt 0`$, the base has two equiprobable orientations, and the geometric mean of the entire tree's two alternating coloring weights is $`(ab)^{n/2}`$. Consequently the symmetric bound is $`2(ab)^{n/2}`$, while the path value for odd $`n`$ is $`(a+b)(ab)^{(n-1)/2}`$. Their ratio is $`2\sqrt{ab}/(a+b)\lt 1`$ for $`a\ne b`$. With bipartition sizes $`s,n-s`$, the tree itself has two-color value $`a^s b^{n-s}+a^{n-s}b^s`$. For odd $`n`$ this expression is minimized at $`|2s-n|=1`$, the imbalance of the path. The original finite sums, branch messages and their square roots are continuous on approaching this palette with positive third-color weight. The strict shortfall of this particular lower bound therefore persists for some admissible palettes. The directed proof retains information about these two orientations. [Directed estimate](weighted-tree-colorings-diameter-five-all.md)

[Nondecreasing distance layers](weighted-tree-colorings-layer-widths.md) · [Replacing vertices by marked paths](weighted-tree-colorings-marked-paths.md)
