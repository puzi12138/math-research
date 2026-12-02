# Two even arm lengths at one center and one odd length at the other

**English** · [简体中文](two-even-arm-lengths.zh-CN.md) · [Five weight values](../weighted-tree-colorings-five-values.md)

Let $`Z_T`$ be the sum over proper colorings of a tree $`T`$ of the product of the vertex color weights. Let $`P_n`$ be the path on $`n`$ vertices. A branching vertex has degree at least three. All lengths count edges.

**Theorem.** Join two centers by an edge. Attach $`m`$ arms of length two and $`p`$ arms of length four to the first center, and $`k`$ arms of one fixed positive odd length $`b`$ to the second. Assume $`m,p\ge0`$ and $`k\ge1`$ are integers. For arbitrary positive weights of $`q\ge3`$ colors, the tree $`T`$ satisfies $`Z_T\ge Z_{P_{|T|}}`$. The inequality is strict at unequal weights whenever $`T`$ has a branching vertex.

This comparison uses the path inequality for trees with only one branching vertex. [Proof by arm joining](../weighted-tree-colorings-four-values.md#1-path-messages-and-arm-joining)

## The signed comparison point

Rescale all weights by the same positive factor to make the Perron eigenvalue of $`A_{ij}=w_j\mathbf1_{i\ne j}`$ equal to one. This multiplies the partition functions of all same-order trees by the same factor. Put

```math
M_j=A^j\mathbf1,\qquad U=M_2,\qquad W=M_4,\qquad
 N_j=\sum_i w_iM_j(i),\qquad P_i=w_iM_1(i).
```

The inner product is $`\langle f,g\rangle_w=\sum_iw_if_ig_i`$. The matrix $`A`$ is self-adjoint and has one positive eigenvalue, while all others are negative with $`0\lt |\theta|\lt 1`$. Indeed, its symmetric form is $`vv^\mathsf T-\operatorname{diag}(w)`$, $`v_i=\sqrt{w_i}`$, which is negative definite on $`v^\perp`$, and $`A^2`$ is positive. Write $`C`$ for the squared norm of the projection of $`\mathbf1`$ on the Perron eigenspace and $`c_\theta`$ for the corresponding quantities on the negative eigenspaces. Then

```math
N_j=C+(-1)^jB_j,\qquad
 B_j=\sum_{\theta\lt 0}c_\theta|\theta|^j .
```

For unequal weights, $`A\mathbf1`$ is nonconstant, so at least one $`c_\theta>0`$, and $`B_j>0`$ decreases strictly.

We prove, at unequal weights,

```math
\min\left\{\sum_i P_i\,\frac{U_i}{W_i},\
             \sum_i P_i\,\frac{W_i}{U_i}\right\}\lt C. \tag{1}
```

Let $`e=\sum_{i\lt j}w_iw_j`$. Since $`\mathrm{tr}A=0`$, the absolute values of the negative eigenvalues counted with multiplicity sum to one. Hence $`2e=\mathrm{tr}(A^2)=1+\sum_{\theta\lt 0}\theta^2`$, where the sum counts multiplicities, and $`1/2\lt e\lt 1`$. Moreover,

```math
U_i=2e-w_iM_1(i)\in[e,2e],\qquad \frac{W_i}{U_i}\in[e,2e].
```

The first interval uses $`w_iM_1(i)\le e`$. The second follows because $`W_i=(A^2U)_i`$, so $`W_i/U_i`$ is an average of the coordinates of $`U`$. In particular $`W_i\ge e^2`$. The arithmetic mean of the two expressions in (1) is

```math
N_1+\frac12\sum_i w_i M_1(i)\frac{(U_i-W_i)^2}{U_iW_i}
 \lt \frac54 N_1, \tag{2}
```

where $`N_1=2e`$ and $`W_i/U_i\in(1/2,2)`$ give the strict inequality. This proves (1) if $`C\ge5N_1/4`$.

Otherwise, write $`a_i=w_i/(1+w_i)`$ and $`\alpha=\max_i a_i`$. The Perron equation gives $`\sum_i a_i=1`$ and $`C^{-1}=1-\sum_i a_i^2`$. Consequently

```math
\frac{\sum_iw_i}{C}
 =\left(\sum_i\frac{a_i}{1-a_i}\right)\left(1-\sum_i a_i^2\right)
 \le\frac{1-\alpha^2}{1-\alpha}\le2.
```

In this case $`\sum_iw_i\le2C\lt 5e`$, and $`M_1(i)/(2U_iW_i)\lt 5/(2e^2)\le10`$. By spectral decomposition, with $`t=|\theta|`$,

```math
\|U-W\|_w^2=\sum_{\theta\lt 0}c_\theta t^4(1-t^2)^2\lt \frac{B_1}{10}.
```

Indeed, the maximum of $`t^3(1-t^2)^2`$ for $`t\in[0,1]`$ is $`(3/7)^{3/2}(4/7)^2\lt 1/10`$, attained at $`t^2=3/7`$. Thus the correction term in (2) is strictly less than $`B_1=C-N_1`$. Thus the mean in (2) is below $`N_1+B_1=C`$, which proves (1) in this case.

## Extrapolating from a spider

For real $`x,y,z`$, define the positive sum

```math
\Phi(x,y,z)=\sum_{i\ne j} w_iw_j U_i^xW_i^y M_b(j)^z.
```

It agrees with the partition function on integer arm counts under the chosen normalization. Hölder's inequality makes $`\log\Phi`$ convex on all of $`\mathbb R^3`$. The three points $`(0,0,0),(1,0,0),(0,1,0)`$ represent odd-edge paths, with values $`N_1,N_3,N_5\lt C`$ at unequal weights. In addition, (1) shows that at least one of $`(1,-1,0)`$ and $`(-1,1,0)`$ has value strictly below $`C`$.

If $`k=1`$, the tree is a spider or a path. For $`k\ge2`$ we choose nonnegative integer counts $`h_2,h_4`$ so that

```math
(h_2,h_4,1)=\left(1-\frac1k\right)(s_2,s_4,0)+\frac1k(m,p,k),
 \qquad
 (s_2,s_4)=\frac{(kh_2-m,kh_4-p)}{k-1}, \tag{3}
```

with $`\Phi(s_2,s_4,0)\lt C`$ at unequal weights. First round both $`m/k,p/k`$ up. If the two nonnegative rounding deficits $`kh_2-m,kh_4-p`$ have sum at most $`k-1`$, the virtual point in (3) lies in the convex hull of the three odd-path points above. Otherwise the two remainders $`a=m\bmod k`$, $`d=p\bmod k`$ are positive and $`a+d\le k`$. Rounding $`m/k`$ down and $`p/k`$ up gives

```math
(s_2,s_4)=\bigl(-a/(k-1),(k-d)/(k-1)\bigr).
```

Since $`0\le -s_2\le s_4\le1`$, the point lies in the convex hull of $`(0,0,0),(0,1,0),(-1,1,0)`$. Rounding in the opposite directions gives the corresponding convex hull with $`(1,0,0),(1,-1,0)`$. Choose the direction for which (1) holds. In all cases $`0\le h_2\le m`$ and $`0\le h_4\le p`$.

The tree at $`(h_2,h_4,1)`$ is a spider or a path because the second center has degree two. Its edge count $`j=1+2h_2+4h_4+b`$ is even. The spider theorem gives $`\Phi(h_2,h_4,1)\ge N_j>C`$ at unequal weights. Convexity along (3) implies

```math
\Phi(m,p,k)\ge\Phi(h_2,h_4,1)
 \left[\frac{\Phi(h_2,h_4,1)}{\Phi(s_2,s_4,0)}\right]^{k-1}
 >N_j .
```

The original edge count $`r=1+2m+4p+bk`$ exceeds $`j`$. If $`r`$ is even then $`N_r\lt N_j`$. If $`r`$ is odd then $`N_r\lt C\lt N_j`$. Thus $`\Phi(m,p,k)>N_r`$. Scaling the weights back preserves the comparison. At equal weights $`w_i=c`$, every tree on $`n`$ vertices has partition function $`q(q-1)^{n-1}c^n`$.
