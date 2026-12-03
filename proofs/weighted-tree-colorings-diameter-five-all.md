# Path minimality for every tree of diameter at most five

**English** · [简体中文](weighted-tree-colorings-diameter-five-all.zh-CN.md) · [Overview](weighted-tree-colorings.md) · [Diameter-six theorem](weighted-tree-colorings-diameter-six.md)

Let $`q\ge3`$ be the number of colors and $`w_1,\ldots,w_q\gt 0`$ their weights. A proper coloring has weight equal to the product of its vertex color weights. Write $`Z_T`$ for the sum over all proper colorings of $`T`$.

**Theorem.** Every tree $`T`$ of diameter at most five satisfies $`Z_T\ge Z_{P_{|T|}}`$. If the weights are unequal and $`T`$ is a nonpath, the inequality is strict. The number of colors, the multiplicities of equal weights, the order of the tree and its vertex degrees are arbitrary.

The new case is every odd-order tree of diameter five. The proof establishes a scalar inequality for every pair of nonnegative integer exponents, then uses it at the central edge of the tree. The remaining diameter and parity cases have independent proofs. [Diameter at most four](weighted-tree-colorings-diameter.md#1-a-center-for-diameter-at-most-four) · [Even order and diameter five](weighted-tree-colorings-diameter.md#4-even-order-and-diameter-five)

## Path messages and a nonnegative residual

Divide all weights by the Perron root of $`A_{ij}=w_j{\bf1}_{i\ne j}`$, retaining $`w,A`$ for the normalized quantities. Both sides of the tree inequality scale by the same factor. Write

```math
\begin{aligned}
 &\int f=\sum_i w_i f_i,\quad \langle f,k\rangle=\int f k,
 \\[0pt] &M_j=A^j{\bf1},\quad N_j=\int M_j,
 \\[0pt] &g=M_1,\quad U=M_2,\quad V=M_3 .
\end{aligned}
```

The path with $`j`$ edges has partition function $`N_j`$. Products and powers of vectors below are coordinatewise. Set $`p_i=(1+w_i)^{-1}`$. The Perron equation gives $`Ap=p`$ and $`\int p=1`$. Set $`C=(\int p^2)^{-1}`$. The orthogonal projection onto the Perron line has squared norm $`C(\int p f)^2`$ on input $`f`$.

The transfer is self-adjoint for $`\langle\ ,\,\rangle`$. Its symmetric representative is congruent to $`{\bf1}{\bf1}^{\mathsf T}-I`$, and $`A^2`$ has strictly positive entries. Its eigenvalues other than 1 therefore have the form $`-t`$, $`0\lt t\lt 1`$. Its zero trace gives $`\sum t=1`$, with multiplicities. On grouping eigenspaces with the same eigenvalue,

```math
N_j=C+(-1)^j\sum_t b_t t^j,\qquad b_t\ge0 .
```

At unequal weights some $`b_t\gt 0`$, since $`A{\bf1}`$ is nonconstant. Odd moments lie strictly below $`C`$. Even moments decrease strictly above $`C`$.

Write $`e_j`$ for the elementary symmetric polynomials in the actual color weights. Let

**(1)**

```math
\begin{aligned}
 &c=e_2=\tfrac12\mathrm{tr}(A^2),
 \\[0pt] &R=\frac{V-cg}{1-c},
 \\[0pt] &Y=V/g=c+(1-c)R/g.
\end{aligned}
```

Since $`2c=1+\sum t^2`$, we have $`t^2\lt c\lt 1`$ for every negative mode. The upper bound uses at least two strictly positive magnitudes with sum one. If $`W=\sum_i w_i`$, direct recursion gives $`g_i=W-w_i,\ U_i=2c-w_i g_i,\ N_2=Wc+3e_3`$ and $`V_i=N_2-w_iU_i`$. Thus

```math
V_i-cg_i=2e_3+e_3(w_{\ne i})\gt 0 .
```

In particular $`R`$ is positive and nonincreasing in color weight. So are $`g,U`$. For $`w_i\gt w_j`$, the difference $`U_j-U_i`$ is $`(w_i-w_j)(W-w_i-w_j)\gt 0`$. As a polynomial in $`A`$ applied to $`{\bf1}`$, $`R`$ has multiplier 1 on the Perron line and

**(2)**

```math
r(t)=\frac{t(c-t^2)}{1-c}\gt 0
```

on the $`-t`$ eigenspace. In particular $`\int pR=\int pU=1`$, and at unequal weights

**(3)**

```math
\begin{aligned}
 &S_0=\int gR=C-\sum_t b_t t r(t)\lt C,
 \\[0pt] &\int VR=C-\sum_t b_t t^3r(t)\lt C.
\end{aligned}
```

We use two consequences of reversibility. For $`a\ge0`$,

**(4)**

```math
\int M_a f k-\langle f,A^a k\rangle
 =\tfrac12\sum_{i,j} w_i(A^a)_{ij}(f_i-f_j)(k_i-k_j).
```

It is nonnegative when $`f,k`$ are ordered in the same direction or $`f=k`$. With $`k=M_b`$ it permits two path arms of lengths $`a,b`$ to be joined while keeping a nonnegative test message that is nonincreasing in color weight. All $`M_b`$ are nonincreasing. Indeed the formulas for $`AM_b`$ show inductively that $`M_b`$ is nonincreasing and $`w_i M_b(i)`$ nondecreasing in $`w_i`$. For $`w_i\gt w_j`$, both orders are strict when $`b\ge1`$. Thus a nonpath spider is strictly above its same-order path at unequal weights. In each join keep at least one other positive-length arm. Its message is strictly ordered, as is $`M_b`$, and an unequal-color pair has a positive entry of $`A^a`$ for $`a\ge1`$. [Spider proof](weighted-tree-colorings-branch-parity.md#2-joining-pendant-arms)

## Paying for the higher powers

The following comparison uses integers $`h\ge0,\ k\ge3`$:

**(5)**

```math
\int U^h R^k g^{2-k}\ \ge C .
```

Assume unequal weights and put $`L=\int pUR`$. The weights $`w_i p_i`$ form a probability distribution. Since $`U,R`$ are ordered in the same direction and each has mean one under it, $`L\ge1`$.

We first compare $`S_1=\int gUR`$ with $`C L^2`$. The vector $`H=2Cp-g`$ is nonincreasing in color weight. To see this, set $`d_i=w_i/(1+w_i)`$. Then $`\sum d_i=1`$ and $`1/C=1-\sum d_i^2`$. For $`i\ne j`$,

```math
2(1-d_i)(1-d_j)-1/C
 =(1-d_i-d_j)^2+\sum_{\ell\ne i,j}d_\ell^2\gt 0 .
```

Consequently $`H_j-H_i=(w_i-w_j)(2C/[(1+w_i)(1+w_j)]-1)\gt 0`$ whenever $`w_i\gt w_j`$. Equation (4) with $`a=2,\ f=H,\ k=R`$ now gives

```math
2C L-S_1=\int UHR\ge\langle H,A^2R\rangle
       =2C-\int VR\gt C .
```

Hence $`S_1\lt C(2L-1)\le C L^2`$. For $`0\le b\le1`$, Hölder and (3) give

**(6)**

```math
\int gR U^b\le S_0^{1-b} S_1^b\lt C L^2.
```

For every integer $`a\ge2`$, $`J_a=\int U^a R^2`$ satisfies $`J_a\ge C L^2`$. Retain $`(UR)^2`$ and join the other $`a-2`$ arms of length two, using (4). This gives $`J_a\ge\int M_{2a-4}(UR)^2`$, also for $`a=2,3`$. Apply (4) again with $`f=k=UR`$. Since $`A^{2a-4}`$ is positive semidefinite, retaining just its Perron term proves the bound.

If $`s=h/(k-1)\gt 1`$, let $`a=\lceil s\rceil\ge2`$ and $`b=((k-1)a-h)/(k-2)`$. Integer rounding gives $`0\le b\le1`$. Hölder yields

**(7)**

```math
\int U^h R^k g^{2-k}\ \ge\ \frac{J_a^{\,k-1}}{(\int gR U^b)^{\,k-2}}\gt C,
```

using (6) and $`CL^2\ge C`$.

For $`0\le s=h/(k-1)\le1`$ use the reversible Markov matrix $`K_{ij}=A_{ij}p_j/p_i`$ with stationary law $`\pi_i=C w_i p_i^2`$. Put $`f=1/p`$, so $`U=K^2 f/f`$. Convexity of the reciprocal in each row and reversibility give

```math
\begin{aligned}
 \mathbb E_\pi U^{-1}&=\mathbb E_\pi\frac{f}{K^2f}
 \\[0pt] &\le\mathbb E_\pi\big[f K(1/Kf)\big]
 \\[0pt] &=\mathbb E_\pi\big[(Kf)(1/Kf)\big]=1 .
\end{aligned}
```

Concavity of $`x^s`$ gives $`\mathbb E_\pi U^{-s}\le1`$. Cauchy–Schwarz yields $`\int U^sR^2\ge(\int pR)^2/\int p^2U^{-s}\ge C`$. Apply Hölder as in (7), now with numerator $`(\int U^sR^2)^{k-1}`$ and denominator $`S_0^{k-2}\lt C^{k-2}`$. This proves (5) strictly at unequal weights in every case.

## All exponents and their path moment

For every pair of integers $`h,z\ge0`$, we claim

**(8)**

```math
F(h,z)=\int g^2 U^h Y^z\ \ge\ N_{e+2z},\qquad e=2+2h.
```

Expand $`Y^z`$ using (1), with coefficients $`p_k=\binom zk c^{z-k}(1-c)^k`$ for $`0\le k\le z`$. All coefficients are positive and sum to one. The term indexed by $`k`$ is $`I_k=\int U^h R^k g^{2-k}`$. For $`k\ge3`$, (5) supplies its Perron contribution $`C`$. The first three terms satisfy

**(9)**

```math
\begin{aligned}
 I_0 &\ge N_e,
 \\[0pt] I_1 &\ge\langle R,M_{2h+1}\rangle,
 \\[0pt] I_2 &\ge\langle R,A^{2h}R\rangle .
\end{aligned}
```

The first is the spider with two length-one arms and $`h`$ length-two arms. For the second retain $`R`$ and join the ordinary arms. For the third retain $`R^2`$, join the length-two arms and apply (4) with both functions $`R`$. At $`h=0`$ these estimates hold with equality.

For an active negative mode $`-t`$, the three right sides in (9) have coefficients per $`b_t`$ equal to $`t^e,\ -t^e u,\ t^e u^2`$, respectively, where $`u=(c-t^2)/(1-c)`$. This follows from (2). For $`z\ge2`$, Taylor's formula about $`c`$ for the function $`x^z`$ on $`[t^2,c]`$ gives

**(10)**

```math
\begin{aligned}
 (t^2)^z &\le c^z-zc^{z-1}(c-t^2)+\tbinom z2 c^{z-2}(c-t^2)^2
 \\[0pt] &=p_0-p_1u+p_2u^2 .
\end{aligned}
```

The third derivative is nonnegative on this interval and the displacement $`t^2-c`$ is negative. At $`z=0,1`$ use the corresponding exact expansion and omit the missing terms. Multiplying (10) by $`b_t t^e`$, summing over $`t`$, and adding $`C\sum p_k=C`$ proves (8). At unequal weights $`I_0\gt N_e`$ whenever $`h\ge1`$ by the nonpath spider comparison. If $`z\ge3`$, $`p_3 I_3\gt p_3C`$ by (5). Hence (8) is strict whenever $`h\ge1`$ or $`z\ge3`$.

## The two sides of the central edge

For an odd-order diameter-five tree let $`r,s`$ be the numbers of exterior neighbors of its two central vertices, and $`P,Q`$ the respective numbers of exterior vertices at distance two. All four counts are positive. Orient the edge so that $`D=r-s-P+Q`$ is positive. This is the odd difference of the bipartition sizes. Write $`n=2+r+s+P+Q`$ and $`\Phi(\alpha,\beta,\gamma)=\int g^\alpha U^\beta V^\gamma`$.

An exterior neighbor with $`j`$ children contributes $`A(g^j)\ge U^j g^{1-j}`$ by Jensen in a row of $`A`$ normalized by $`g`$, including $`j=0`$. In a normalized row expectation $`E_i`$,

```math
E_i[U^Q g^{s-Q}]\ge (E_iU)^Q(E_i g)^{s-Q}.
```

For $`Q\le s`$, use the common order and Jensen. For $`Q\gt s`$, Hölder first gives $`(E_i U^{Q/(Q-s+1)})^{Q-s+1}/(E_i g)^{Q-s}`$, and $`Q/(Q-s+1)\ge1`$. Since $`E_iU=V_i/g_i,\ E_i g=U_i/g_i`$, multiplication by the left endpoint factors gives

**(11)**

```math
Z_T\ge\Phi(1+D-Q,r-D,Q).
```

Put $`h=\lceil r/D\rceil-1,\ z=\lceil Q/D\rceil`$. If $`D=1`$, the right side in (11) equals $`F(h,z)`$ and the target is $`N_{2+2h+2z}`$. When $`h=0,\ z\le2`$, positivity of the four counts forces $`(r,s,P,Q)=(1,1,1,2)`$, a nonpath spider. All other cases are strict by (8).

If $`D\gt 1`$, set $`b=(Dh-r+D)/(D-1)`$, $`d=(Dz-Q)/(D-1)`$. Integer rounding gives $`b,d\in[0,1]`$ and

```math
(2-z,h,z)=D^{-1}(1+D-Q,r-D,Q)+(1-D^{-1})(1-d,b,d).
```

The logarithm of $`\Phi`$ is convex by Hölder. The four corners of $`(1-d,b,d)`$ give odd path moments $`N_1,N_3,N_3,N_5`$, all below $`C`$ at unequal weights. Meanwhile $`\Phi(2-z,h,z)=F(h,z)\ge N_{2+2h+2z}\gt C`$. Thus (11) exceeds $`F(h,z)`$ strictly. The linear edge-count functional $`(\alpha,\beta,\gamma)\mapsto\alpha+2\beta+3\gamma`$ makes $`2+2h+2z`$ a strict convex combination of $`n-1\ge6`$ and a number at most five. Since both $`n-1`$ and $`2+2h+2z`$ are even and the even moments decrease, (11) strictly exceeds $`N_{n-1}`$. This completes the odd-order case. At equal weights $`c_0`$, every $`n`$-vertex tree has partition function $`q(q-1)^{n-1}c_0^n`$. The conjecture over all tree diameters remains open.
