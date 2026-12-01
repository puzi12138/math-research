# Repeated arm lengths at any odd connector

**English** · [简体中文](weighted-tree-colorings-endpoint-association.zh-CN.md)

Give each of $`q\ge3`$ colors a positive real weight $`w_i`$. For a tree $`T`$, let

```math
Z_T(w)=\sum_{\sigma\ \mathrm{proper}}\prod_{v\in V(T)}w_{\sigma(v)},
```

where a proper coloring has different colors at the endpoints of each edge.

**Theorem.** Suppose $`T`$ has exactly two vertices of degree at least three, joined by a connector of odd length $`d`$. An external arm runs from one branching vertex to a leaf without using a connector edge. All lengths count edges. For each occurring external arm length $`b`$, let $`h_b`$ be its multiplicity across both vertices. If every $`h_b\ge2`$ and $`S=\sum_b b h_b`$ is even, then

```math
Z_T(w)\ge Z_{P_n}(w),\qquad n=1+d+S.
```

Equality holds exactly when all the color weights are equal. The same length may occur entirely at one vertex. For instance, the two vertices can have arm lengths $`(1,1)`$ and $`(2,2,2)`$, respectively, at any positive odd distance.

The parity hypothesis makes the whole tree have an odd number of edges. The result extends the equal-arm theorem and the adjacent-center result with repeated lengths to multiple lengths at any odd distance. For positive integer weights this is a case of the complete multipartite target problem for tree homomorphisms. [Earlier equal-arm and adjacent-center proofs](weighted-tree-colorings-equal-arms.md) · [Galvin et al., Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)

## 1. The transfer matrix and the path count

Write $`w=(w_1,\ldots,w_q)^{\mathsf T}`$ and set $`W=\mathrm{diag}(w_1,\ldots,w_q)`$ and $`A_{ij}=w_j\mathbf 1_{\{i\ne j\}}`$. Write $`\mathbf 1`$ for the vector of ones and $`M_b=A^b\mathbf 1`$. An arm of length $`b`$ at a vertex of color $`i`$ contributes $`M_b(i)`$, with the branching vertex weight excluded. Detailed balance $`w_i A_{ij}=w_j A_{ji}`$ makes $`A`$ self-adjoint for the weighted inner product below. The total weight of proper colorings of a path with $`r`$ edges is $`L_r`$.

```math
\langle f,g\rangle_w=\sum_i w_i f_i g_i,\qquad
L_r=\langle \mathbf 1,A^r\mathbf 1\rangle_w=Z_{P_{r+1}}(w).
```

Order the colors so that $`w_1\le\cdots\le w_q`$, breaking ties arbitrarily. Each $`M_b`$ is nonincreasing in this order. In fact, for $`w_i\ge w_j`$, both $`M_b(i)\le M_b(j)`$ and $`w_iM_b(i)\ge w_jM_b(j)`$ follow by simultaneous induction from $`M_0=\mathbf 1`$. The step uses

```math
\begin{aligned}
M_{b+1}(i)-M_{b+1}(j)
&=w_jM_b(j)-w_iM_b(i),\\[0pt]
w_iM_{b+1}(i)-w_jM_{b+1}(j)
&=(w_i-w_j)\sum_{k\ne i,j}w_kM_b(k)
+w_iw_j\bigl(M_b(j)-M_b(i)\bigr).
\end{aligned}
```

The symmetric matrix $`R=W^{1/2}AW^{-1/2}`$ is congruent to $`\mathbf 1\mathbf 1^{\mathsf T}-I`$, which has one positive eigenvalue and $`q-1`$ negative eigenvalues. Thus $`A`$ has one positive eigenvalue $`\lambda`$ and all its other eigenvalues are strictly negative. For $`q\ge3`$ every entry of $`A^2`$ is positive. A two-step transition between distinct colors can use a third color, and one returning to its starting color can use any other color. Perron–Frobenius therefore gives $`|\theta|<\lambda`$ for every eigenvalue $`\theta<0`$.

## 2. Association of the sorted endpoint colors

Let $`(I,J)`$ be the ordered endpoint colors of the connector drawn with probabilities proportional to coloring weights. Set $`\pi(i,j)=w_i(A^d)_{ij}/L_d`$. The law $`\pi`$ is symmetric by detailed balance. We show that for any two functions $`f,g`$ that are nonincreasing in each coordinate of the sorted pair $`(\min(I,J),\max(I,J))`$, their covariance is nonnegative.

Use the symmetric matrix $`K=A^dW^{-1}`$. The unnormalized mass of a sorted state $`(i,j)`$ with $`i\le j`$ is $`m_{ij}=(2-\mathbf 1_{\{i=j\}})w_iw_j K_{ij}`$. The diagonal state receives one orientation, and every off-diagonal state receives two.

### Four distinct indices

For $`\alpha<\beta<\gamma<\delta`$ we need

```math
K_{\alpha\delta}K_{\beta\gamma}
\le K_{\alpha\beta}K_{\gamma\delta}+K_{\alpha\gamma}K_{\beta\delta}.
```

To prove this, let $`e_r(w)`$ denote the elementary symmetric polynomial of degree $`r`$ in the color weights. From $`A=\mathbf 1 w^{\mathsf T}-W`$, the inverse of $`I-zA`$ is the inverse of a rank-one update of the diagonal matrix $`I+zW`$. For $`i\ne j`$, taking the coefficient of $`z^d`$ in its $`(i,j)`$ entry and dividing by $`w_j`$ gives

```math
K_{ij}
=[z^{d-1}]\frac{\prod_{h\ne i,j}(1+w_hz)}
{1-\sum_{r=2}^q(r-1)e_r(w)z^r}.
```

Indeed the off-diagonal entry is $`zw_j/((1+w_i z)(1+w_j z)(1-\sum_h zw_h/(1+w_hz)))`$. Multiplying the last denominator factor by $`\prod_h(1+w_hz)`$ gives $`1-\sum_{r=2}^q(r-1)e_r(w)z^r`$. The reciprocal of this polynomial has nonnegative formal coefficients.

Fix the four indices. For any pair among them write $`s,t`$ for the weights of the other two. The corresponding entry is $`Q(s,t)=u+v(s+t)+p st`$ with the same $`u,v,p\ge0`$ for all six pairs. These are the coefficients of degrees $`d-1,d-2,d-3`$ in the displayed series with all four numerator factors omitted, using zero for a negative degree. Write the four weights in order as $`a\le b\le c\le e`$. Expanding

```math
Q(a,b)Q(c,e)+Q(a,c)Q(b,e)-Q(a,e)Q(b,c)
```

in the monomials $`u^2,uv,up,v^2,vp,p^2`$ gives the respective coefficients

```math
1,\quad a+b+c+e,\quad (e-b)(c-a)+ac+be,\quad
2(ae+bc),\quad abc+abe+ace+bce,\quad abce .
```

They are nonnegative, which proves the bound. Distinct indices in this argument may have equal weights.

### A repeated middle index

For $`\alpha<\beta<\delta`$ the needed bound is

```math
K_{\alpha\delta}K_{\beta\beta}\le 2K_{\alpha\beta}K_{\beta\delta}.
```

If $`K_{\beta\beta}=0`$, both factors on the right are nonnegative and the bound follows. Otherwise the Schur complement of $`K_{\beta\beta}`$ in $`K`$ is negative semidefinite. Indeed, $`K=W^{-1/2}R^dW^{-1/2}`$ is congruent to $`R^d`$, which has one positive eigenvalue because $`d`$ is odd. The positive pivot $`K_{\beta\beta}`$ accounts for that direction. The Cauchy–Schwarz inequality for the negative of the Schur complement gives

```math
\begin{aligned}
K_{\alpha\delta}K_{\beta\beta}
&\le K_{\alpha\beta}K_{\beta\delta}
+\sqrt{(K_{\alpha\beta}^2-K_{\alpha\alpha}K_{\beta\beta})
(K_{\beta\delta}^2-K_{\delta\delta}K_{\beta\beta})}\\[0pt]
&\le 2K_{\alpha\beta}K_{\beta\delta},
\end{aligned}
```

where the last step uses the nonnegative entries of $`K`$.

### Covariance

For each unordered pair of distinct sorted states $`u,v`$, the contribution to $`\mathrm{Cov}(f,g)`$ is

```math
\frac{m_um_v}{L_d^2}(f(u)-f(v))(g(u)-g(v)).
```

Group these contributions by the multiset of four color indices. For a negative contribution the two states must be incomparable in coordinate order. The only candidate in a group is $`(\alpha,\delta)`$ paired with $`(\beta,\gamma)`$ for $`\alpha<\beta\le\gamma<\delta`$. With four distinct indices the other pairings are $`((\alpha,\beta),(\gamma,\delta))`$ and $`((\alpha,\gamma),(\beta,\delta))`$. In each pairing the smaller state is below both incomparable states and the larger is above both. The two nonincreasing functions then give differences whose product is at least the absolute product in the negative contribution. The first kernel bound makes the combined mass product of the two comparable pairings at least the mass product of the incomparable pairing. If $`\beta=\gamma`$, the sole comparable pairing $`((\alpha,\beta),(\beta,\delta))`$ suffices by the second bound. Its two states each receive two orientations, whereas $`(\beta,\beta)`$ receives one. Thus each group contributes a nonnegative sum, which proves association.

## 3. Comparison with the path

Let $`t_b=h_b/2\ge1`$ and $`Y_b=M_b(I)M_b(J)`$. For fixed endpoint colors, average the two possible orientations of the arm configurations and apply the arithmetic–geometric mean inequality. The geometric mean contributes $`Y_b^{t_b}`$ from length $`b`$, regardless of how its occurrences are split across the two vertices. Each $`Y_b^{t_b}`$ and each product of such factors is positive and nonincreasing in both sorted endpoint coordinates. Association and then Jensen's inequality yield

```math
\begin{aligned}
\frac{Z_T(w)}{L_d}
&\ge \mathbb E_\pi\!\left[\prod_b Y_b^{t_b}\right]
\ge \prod_b \mathbb E_\pi[Y_b^{t_b}]
\ge \prod_b \left(\frac{L_{d+2b}}{L_d}\right)^{t_b},\\[0pt]
\mathbb E_\pi Y_b
&=\frac{\langle A^b\mathbf 1,A^d A^b\mathbf 1\rangle_w}{L_d}
=\frac{L_{d+2b}}{L_d}.
\end{aligned}
```

For an eigenvalue $`\theta`$ of $`A`$, let $`c_\theta`$ be the squared norm of the projection of $`\mathbf 1`$ onto its eigenspace in the weighted inner product. For real $`x\ge0`$ set

```math
H(x)=\lambda c_\lambda-\sum_{\theta\lt 0}|\theta|c_\theta
\left(\frac{\theta^2}{\lambda^2}\right)^x.
```

The spectral expansion gives $`L_{2j+1}=\lambda^{2j}H(j)`$ for integers $`j\ge0`$. As each base lies in $`(0,1)`$, $`H`$ is nondecreasing and concave, and $`H(x)\ge H(0)=L_1>0`$. Thus $`G(x)=2x\log\lambda+\log H(x)`$ is a concave interpolation of $`\log L_{2j+1}`$. At unequal weights, the varying row sums of $`A`$ force $`\mathbf 1`$ to have a nonzero projection onto a negative eigenspace. The corresponding $`c_\theta>0`$ makes $`H`$ and $`G`$ strictly concave.

Set $`s=(d-1)/2`$ and $`B=S/2=\sum_b t_b b`$. Both are integers, and $`0<b<B`$ for every occurring length. Indeed, either some other length also contributes to $`B`$, or all arms have length $`b`$ and at least four arms contribute. Concavity gives

```math
G(s+b)-G(s)\ge\frac bB\bigl(G(s+B)-G(s)\bigr).
```

Multiply by $`t_b`$ and sum to obtain

```math
\prod_b\left(\frac{L_{d+2b}}{L_d}\right)^{t_b}
\ge \frac{L_{d+S}}{L_d}.
```

This proves the theorem since $`L_{d+S}=Z_{P_n}(w)`$. At unequal weights the chord comparison is strict. At equal weights $`w_i=c`$, every $`n`$-vertex tree has value $`c^n q(q-1)^{n-1}`$ because one root color has $`q`$ choices and each other vertex has $`q-1`$ choices given its parent color.
