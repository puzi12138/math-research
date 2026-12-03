# A path comparison from the sizes of the two bipartition classes

**English** · [简体中文](weighted-tree-colorings-bipartition.zh-CN.md) · [Overview](weighted-tree-colorings.md)

Let a tree $`T`$ have bipartition classes $`\mathcal A,\mathcal B`$ of sizes $`a\ge b`$. Give each of $`q\ge3`$ colors a positive weight $`w_i`$. The partition function $`Z_T(w)`$ sums the products of the vertex weights over all proper colorings. The weights may have arbitrary multiplicities.

**Theorem.** If $`4a\ge5b+2`$, then $`Z_T(w)\ge Z_{P_{a+b}}(w)`$, strictly for every nonpath whenever the weights are unequal. The conclusion also holds for $`b=1`$. The conditions apply at both parities, with unrestricted diameter, degrees and number of branching vertices.

For the quantitative bound divide the weights by the Perron eigenvalue of the transfer $`A_{ij}=w_j{\bf1}_{i\ne j}`$. Use these normalized weights until the end of the proof. Put $`M_k=A^k{\bf1}`$ and $`N_k=\sum_iw_iM_k(i)`$, with $`M_0={\bf1}`$. Thus $`N_4`$ is the partition function of the five-vertex path. If $`b\ge2`$ and $`a\ge2b-1`$, then

**(1)**

```math
 Z_T\ \ge\ N_4
    \left(\frac{N_4}{N_1}\right)^{b-2}
    \left(\frac{N_4}{N_3}\right)^{a-2b+1}.
```

## A probability law on colorings of the tree

The template path has positions $`0,1,2,3,4`$. Draw a proper coloring of the entire path with probability proportional to its weight. The marginal at position $`j`$ and the joint marginal at successive positions $`j,j+1`$ are

```math
 \mu_j(i)=\frac{w_iM_j(i)M_{4-j}(i)}{N_4},\qquad
 \mu_{j,j+1}(i,k)=
 \frac{{\bf1}_{i\ne k}w_iw_k M_j(i)M_{3-j}(k)}{N_4}.
```

Choose $`l`$ leaves of $`\mathcal A`$ and map them to position 0, all other vertices of $`\mathcal A`$ to position 2, and every vertex of $`\mathcal B`$ to position 1. Denote the map by $`j(v)`$. The two types of tree edges have images $`0,1`$ and $`1,2`$. Their counts are $`l`$ and $`a+b-1-l`$. The marginals on these three positions include both further positions of the four-edge path.

Start any tree root with law $`\mu_{j(v)}`$. Given the parent color, draw each child independently from the conditional distribution of the corresponding template edge. Consistency of the marginals gives the prescribed vertex and edge laws throughout the tree. The probability of a proper coloring $`\sigma`$ is

```math
 Q(\sigma)=\frac{\prod_{uv\in E(T)}\mu_{j(u),j(v)}(\sigma_u,\sigma_v)}
 {\prod_{v\in V(T)}\mu_{j(v)}(\sigma_v)^{\deg(v)-1}},
```

where the arguments of a joint marginal are put in template order. Every proper coloring has positive probability. Write $`d_-(v),d_+(v)`$ for the numbers of neighbors mapped one position to the left and right of $`j(v)`$. Substituting the marginals and cancelling gives

**(2)**

```math
 \frac{\prod_v w_{\sigma_v}}{Q(\sigma)}=N_4
 \prod_v M_{j(v)}(\sigma_v)^{d_-(v)-1}
          M_{4-j(v)}(\sigma_v)^{d_+(v)-1}.
```

Set $`L_k=\sum_i\mu_k(i)\log M_k(i)`$. Reflection gives $`\mu_{4-k}=\mu_k`$. The expectation of the left side of (2) is $`Z_T`$. Taking expectations of the logarithm and applying Jensen gives

**(3)**

```math
 \log (Z_T/N_4)\ \ge\ (l-b)L_1+(l-a+b-1)L_2+(a-1-l)L_3.
```

A selected leaf contributes no power at position 0. All $`b`$ vertices at position 1 together supply $`l-b`$ copies of $`\log M_1`$ and $`a-1-l`$ copies of $`\log M_3`$. At position 2 the two path factors coincide, and the total power is $`a+b-1-l-2(a-l)=l-a+b-1`$.

## Comparing the three coefficients

Jensen's inequality applied to $`1/M_k`$ under $`\mu_k`$ gives

**(4)**

```math
 L_k\ \ge\ -\log\sum_i\frac{\mu_k(i)}{M_k(i)}
       =\log\frac{N_4}{N_{4-k}}.
```

In the weighted inner product $`\langle f,h\rangle_w=\sum_iw_if_ih_i`$, $`A`$ is self-adjoint. Its symmetric conjugate is congruent to $`{\bf1}{\bf1}^{\mathsf T}-I`$, and $`A^2`$ has positive entries. Its non-Perron eigenvalues therefore have the form $`-t`$ with $`0\lt t\lt 1`$. The spectral expansion gives $`N_j=C+(-1)^j B_j`$, where $`C\gt 0`$ and $`B_j=\sum_t c_t t^j`$ with $`c_t\ge0`$. If the weights are unequal, $`M_1(i)=\sum_hw_h-w_i`$ is nonconstant, so some $`c_t\gt 0`$ and the $`B_j`$ are positive and strictly decreasing. In particular $`N_4\gt C\gt N_1,N_3`$, and

```math
 N_1N_2=(C-B_1)(C+B_2)\lt C^2\lt N_4^2.
```

Thus (4) gives $`L_1\gt 0,\ L_3\gt 0,\ L_2+L_3\gt 0`$. Also $`N_e\lt N_4`$ whenever $`e\gt 4`$.

The sum of the degrees on $`\mathcal A`$ equals $`a+b-1`$. If this class contains $`l_{\mathcal A}`$ leaves, its degree sum is at least $`2a-l_{\mathcal A}`$. Hence $`l_{\mathcal A}\ge a-b+1`$. For $`a\ge2b-1`$, take $`l=a-b+1`$ in (3). The coefficient of $`L_2`$ vanishes, and the other two are $`a-2b+1`$ and $`b-2`$. Equations (3) and (4) give (1).

The extra control needed for the larger range comes from the common marginal $`\mu_1=\mu_3`$, with masses $`w_iM_1(i)M_3(i)/N_4`$. Jensen and $`\int M_1^2=N_2`$, where $`\int f=\sum_i w_i f_i`$, give

**(5)**

```math
 L_1-L_3\le\log\sum_i\mu_1(i)\frac{M_1(i)}{M_3(i)}
          =\log(N_2/N_4)\lt \tfrac13\log(N_4/N_1)\le L_3/3.
```

For the strict middle inequality each spectral parameter satisfies

```math
 \frac{t^2-t^4}{t+t^4}=\frac{t(1-t)}{1-t+t^2}\le\frac13,
```

because $`4t(1-t)\le1`$. Thus $`B_2-B_4\le(B_1+B_4)/3`$. Apply $`\log(1+x)\lt x`$ to $`x=(B_2-B_4)/N_4\gt 0`$, and $`-\log(1-y)\gt y`$ to $`y=(B_1+B_4)/N_4=1-N_1/N_4\in(0,1)`$.

Set $`D=a-b`$ and keep $`l=D+1`$. When $`D+1\lt b`$, (3) and (5) give

**(6)**

```math
 \log(Z_T/N_4)\ge (D-1)L_3-(b-D-1)(L_1-L_3)
       \gt \frac{4D-b-2}{3}\,L_3.
```

The right side is nonnegative when $`4a\ge5b+2`$. The case $`D+1\ge b`$ was covered by (1). When $`b\ge2`$ the theorem's condition implies $`a+b\ge5`$. At $`a+b\gt 5`$ the claimed strict comparison follows from $`Z_T\ge N_4\gt N_{a+b-1}`$.

There is also a direct use of (3) when at least $`b`$ vertices of the larger class are leaves and $`2a\ge3b`$. Taking $`l=\max(b,a-b+1)`$ either gives (1), or sets $`l=b`$ and leaves $`2b-a-1`$ copies of $`L_2`$, each paid for by a copy of $`L_3`$ since $`a-1-b\ge2b-a-1`$. This proves $`Z_T\ge N_4`$ through $`L_2+L_3\gt 0`$. For $`b\ge2`$, the stronger theorem covers this subfamily without the extra leaf hypothesis.

At $`a+b=5`$ the only relevant pair is $`a=3,b=2`$. The three vertices of $`\mathcal A`$ consist of two leaves and one degree-two vertex joining the vertices of $`\mathcal B`$. In a nonpath both leaves occur at the same vertex $`u\in\mathcal B`$; the other vertex $`v\in\mathcal B`$ is a leaf. Formula (2) reduces to $`N_4 M_1(\sigma_u)/M_1(\sigma_v)`$. Both $`u,v`$ have marginal $`\mu_1`$, so the expectation of the log correction is zero. The ratio is nonconstant. Choose colors of unequal weights for $`u,v`$ and a third color for all of their neighbors, then interchange the colors of $`u,v`$. Both colorings have positive probability. Jensen in (3) is strict.

For $`b=1`$ the tree is a star. Put $`g=M_1`$. The chain with transitions $`A_{ij}/g_i`$ is stationary under masses $`w_ig_i/N_1`$. For $`e\ge2`$ expand the $`e`$-edge path using this chain, and apply Hölder to its $`e-1`$ identically distributed interior factors. This gives $`N_e=N_1\mathbb E\prod_{j=1}^{e-1}g(X_j)\le N_1\mathbb E g(X_1)^{e-1}=\sum_iw_ig_i^e`$, the star partition function. At $`e\ge3`$ adjacent interior colors may have different $`g`$ with positive probability. Their identical marginals make equality in Hölder impossible. The stars with at most two edges and the one-vertex tree are paths.

Returning to the original weights multiplies both totals of an $`n`$-vertex comparison by the same factor $`\lambda^n`$. At equal weights $`c`$, every $`n`$-vertex tree has value $`q(q-1)^{n-1}c^n`$.
