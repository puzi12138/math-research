# Weighted colorings of two-branch trees with repeated arm lengths

**English** · [简体中文](weighted-tree-colorings-equal-arms.zh-CN.md)

Let $q\ge3$ and give color $i$ a positive weight $w_i$. For a tree $T$, define

$$
Z_T(w)=\sum_{\sigma\ \mathrm{proper}}\prod_{v\in V(T)}w_{\sigma(v)},
$$

where a proper coloring gives different colors to the endpoints of each edge.

**Theorem.** Suppose $T$ has exactly two vertices of degree at least three, at odd distance $d$. An arm is a path from one of these vertices to a leaf that uses no edge of the connector. Suppose all arms have the same positive length $a$, with $m\ge2$ arms at one center and $k\ge2$ at the other. If $a(m+k)$ is even, then

$$
Z_T(w)\ge Z_{P_n}(w),\qquad n=d+1+a(m+k).
$$

Equality holds exactly when all the color weights are equal. In particular, any positive even arm length works for any odd distance between the centers and any $m,k\ge2$.

When the centers are adjacent, the comparison also holds with several arm lengths, provided every length occurs at least twice and the total length of all arms is even.

For positive integer weights, $Z_T(w)$ counts homomorphisms into the complete multipartite graph with part sizes $w_1,\ldots,w_q$. A proper coloring specifies a part for each vertex, and its weight counts the choices of a target vertex in each specified part. The path comparison for complete multipartite targets is Problem 6.4 of Galvin, Marmorino, McMillon, Nir, and Redlich. [Hoffman–London graphs, §6](https://arxiv.org/html/2512.23828v1#S6)

## 1. Log-concavity for paths of odd edge length

Write $w=(w_1,\ldots,w_q)^{\mathsf T}$, let $\mathbf 1$ denote the vector of ones, and use the transfer matrix $`A_{ij}=w_j\mathbf 1_{\{i\ne j\}}`$. Detailed balance $w_i A_{ij}=w_j A_{ji}$ makes $A$ self-adjoint for

$$
\langle f,g\rangle_w=\sum_{i=1}^q w_i f_i g_i,\qquad
L_j=\langle\mathbf 1,A^j\mathbf 1\rangle_w=Z_{P_{j+1}}(w)\quad(j\ge0).
$$

The final identity follows by starting at one endpoint of the path. The weight of the first color is included in the inner product, and every transition supplies the weight of the next color.

Let $`D=\mathop{\mathrm{diag}}\nolimits(\sqrt{w_1},\ldots,\sqrt{w_q})`$. The symmetric matrix

$$
DAD^{-1}=D(\mathbf 1\mathbf 1^{\mathsf T}-I)D
$$

has one positive eigenvalue $\lambda$ and $q-1$ negative eigenvalues $\lambda_2,\ldots,\lambda_q$ by Sylvester's law of inertia. Indeed, $\mathbf 1\mathbf 1^{\mathsf T}-I$ has eigenvalue $q-1$ along $\mathbf 1$ and eigenvalue $-1$ on its orthogonal complement. The entries of $A^2$ are all positive. A walk of two edges between distinct colors can use a third color, and a walk returning to its starting color can use any other color. Perron–Frobenius for the nonnegative matrix $A$ with a positive power gives $|\lambda_j|<\lambda$ for $j=2,\ldots,q$.

Choose an eigenbasis of $A$ orthonormal for $\langle\cdot,\cdot\rangle_w$, and write $b_j$ for the coordinate of $\mathbf 1$ on the $`j`$th eigenvector, with $j=1$ corresponding to $\lambda$. Define, for real $x\ge0$,

$$
F(x)=\lambda b_1^2-\sum_{j=2}^q (-\lambda_j)b_j^2
       \left(\frac{\lambda_j^2}{\lambda^2}\right)^x,\qquad
L_{2p+1}=\lambda^{2p}F(p)\quad(p=0,1,2,\ldots).
$$

Every base $\lambda_j^2/\lambda^2$ lies strictly between zero and one. Its $`x`$th power is decreasing and strictly convex. Thus $F$ is nondecreasing and concave, and $F(x)\ge F(0)=L_1>0$. The function

$$
G(x)=2x\log\lambda+\log F(x)
$$

is concave on $[0,\infty)$ because $\log$ is increasing and concave. It interpolates the logarithms of the odd-edge path sums through $G(p)=\log L_{2p+1}$. If the weights are unequal, then $A\mathbf 1=(\sum_i w_i)\mathbf 1-w$ is not proportional to $\mathbf 1$. At least one coefficient $b_j$ with $j\ge2$ is therefore nonzero. In that case $F$, and hence $G$, is strictly concave.

## 2. Comparing the equal-arm tree with the path

Set $z=A^a\mathbf 1$. An arm at a center of color $i$ contributes $z_i$, which includes the weight of every vertex along that arm other than the center. Put $t=(m+k)/2$. The connector defines a probability distribution on ordered pairs of endpoint colors,

$$
\pi(i,j)=\frac{w_i(A^d)_{ij}}{L_d}.
$$

Detailed balance for $A^d$ makes $\pi$ symmetric in $i,j$. With expectation denoted by $\mathbb E_\pi$, summing over the connector and the arms gives

```math
\begin{aligned}
\frac{Z_T(w)}{L_d}
 &=\mathbb E_\pi\!\left[\frac{z_i^m z_j^k+z_j^m z_i^k}{2}\right]
 \\ &\ge \mathbb E_\pi[(z_i z_j)^t]
 \ge \bigl(\mathbb E_\pi[z_i z_j]\bigr)^t.
\end{aligned}
```

The first inequality is the arithmetic–geometric mean inequality. The second follows from convexity of $s^t$ for $s>0$, since each center has at least two arms and therefore $t\ge2$. Self-adjointness of $A$ gives

$$
\mathbb E_\pi[z_i z_j]
=\frac{\langle A^a\mathbf 1,A^d A^a\mathbf 1\rangle_w}{L_d}
=\frac{L_{d+2a}}{L_d}.
$$

Let $p_0=(d-1)/2$. The three numbers $p_0$, $p_0+a$, and $p_0+at$ are integers because $d$ is odd and $a(m+k)$ is even. Also $p_0+a=(1-1/t)p_0+(1/t)(p_0+at)$. Applying concavity of $G$ at these three points yields

$$
\log L_{d+2a}\ge
\left(1-\frac1t\right)\log L_d+\frac1t\log L_{d+a(m+k)}.
$$

Consequently

$$
Z_T(w)\ge L_d\left(\frac{L_{d+2a}}{L_d}\right)^t
       \ge L_{d+a(m+k)}=Z_{P_n}(w).
$$

Strict concavity makes the second inequality strict for unequal weights. When every color has weight $c$, each proper coloring has weight $c^n$, and every tree on $n$ vertices has $q(q-1)^{n-1}$ proper colorings. Thus equality holds for equal weights.

## 3. Adjacent centers with several arm lengths

**Corollary.** Suppose the two branching vertices are adjacent. For every arm length $a$ that occurs, let $h_a$ be its multiplicity across both centers. If every $h_a\ge2$ and $\sum_a a h_a$ is even, then $Z_T(w)\ge Z_{P_n}(w)$ for $n=2+\sum_a a h_a$. Equality holds exactly when all the color weights are equal.

For each nonnegative integer $\ell$, write $M_\ell=A^\ell\mathbf 1$. The two inequalities $M_\ell(i)\le M_\ell(j)$ and $w_iM_\ell(i)\ge w_jM_\ell(j)$ hold whenever $w_i\ge w_j$. Both hold at $\ell=0$. For distinct colors $i,j$, the following identities prove the induction.

$$
\begin{aligned}
M_{\ell+1}(i)-M_{\ell+1}(j)
 &=w_jM_\ell(j)-w_iM_\ell(i),\\
w_iM_{\ell+1}(i)-w_jM_{\ell+1}(j)
 &=(w_i-w_j)\sum_{b\ne i,j}w_bM_\ell(b)
   +w_iw_j\bigl(M_\ell(j)-M_\ell(i)\bigr).
\end{aligned}
$$

Order the color indices so that $w_1\le\cdots\le w_q$. Under $\pi$ with $d=1$, each pair of distinct colors occurs in both orders with equal mass. Let $(I,J)$ be the increasing rearrangement of this pair, so $I<J$ and $\mathbb P(I=i,J=j)=2w_iw_j/L_1$ for $i<j$. Put $Y_a=M_a(I)M_a(J)$ and $t_a=h_a/2$. Averaging the two orders of the endpoint colors and applying the arithmetic–geometric mean inequality gives

```math
\frac{Z_T(w)}{L_1}\ge \mathbb E\!\left[\prod_a Y_a^{t_a}\right].
```

Indeed, a length-$`a`$ arm contributes one factor of $M_a$ at its center. The product of the weights in the two orders contains exactly $h_a$ factors of each of $M_a(I)$ and $M_a(J)$. Taking the square root gives the exponent $t_a$.

For functions $f,g$ of $(I,J)$ that are nonincreasing in each coordinate, $`\mathop{\mathrm{Cov}}\nolimits(f,g)\ge0`$. Conditional on $I=i$, the distribution of $J$ gives weights proportional to $w_j$ on $j>i$. This distribution is stochastically nondecreasing with $i$, since changing $i$ upward deletes smaller $j$ from the support. Hence the conditional means of $f$ and $g$ are both nonincreasing in $i$. At every fixed $i$, the conditional covariance is nonnegative by the one-variable covariance inequality for functions monotone in the same direction. The covariance of the conditional means is also nonnegative by that inequality, so the law of total covariance proves the assertion. The one-variable inequality follows by taking an independent copy $X'$ of $X$ and writing $`2\mathop{\mathrm{Cov}}\nolimits(u(X),v(X))=\mathbb E[(u(X)-u(X'))(v(X)-v(X'))]`$.

Each $Y_a$ is positive and nonincreasing in both coordinates by the induction above. Products of these functions, including their positive powers, have the same monotonicity. Repeatedly applying the covariance inequality and then Jensen's inequality with $t_a\ge1$ yields

```math
\mathbb E\!\left[\prod_a Y_a^{t_a}\right]
\ge \prod_a \mathbb E[Y_a^{t_a}]
\ge \prod_a \bigl(\mathbb E[Y_a]\bigr)^{t_a}
=\prod_a \left(\frac{L_{1+2a}}{L_1}\right)^{t_a}.
```

The final identity is the same transfer calculation as in Section 2 with $d=1$, because $M_a(i)M_a(j)$ is symmetric in the two colors.

Let $B=\sum_a a t_a$ and $g(x)=G(x)-G(0)$. By hypothesis $B$ is an integer. Every occurring length $a$ satisfies $0<a<B$, since all $t_a\ge1$ and there are at least four arms in total. Concavity and $g(0)=0$ give $g(a)\ge (a/B)g(B)$, strictly for unequal weights. Summing with coefficients $t_a$ gives

$$
\sum_a t_a\log\left(\frac{L_{1+2a}}{L_1}\right)
=\sum_a t_a g(a)\ge g(B)
=\log\left(\frac{L_{1+2B}}{L_1}\right).
$$

Thus $Z_T(w)\ge L_{1+2B}=Z_{P_n}(w)$, strictly for unequal weights. Equal weights give equality by the tree coloring count in Section 2.

## 4. One arm merge at adjacent centers

When the centers are adjacent and all arms have length two, there is also a direct comparison with a single move. Let the two centers have $m\ge k\ge2$ arms. At the center with $m$ arms, detach the first vertex of one arm from the center and reattach it to the leaf of another arm. This produces a tree $T'$ of the same order with a single length-four arm in place of the two length-two arms. We prove that $Z_T(w)>Z_{T'}(w)$ when the color weights are unequal. The comparison with the path was proved directly in Section 2.

Write $H=M_2^{m-2}A(M_2^k)$ for the contribution at the chosen center from the connector and all arms outside the merge. Powers and products of vectors are taken coordinatewise. For colors $i,j$ with $x=w_i>y=w_j$, put $U=\sum_{b\ne i,j}w_b$ and $E_0=\sum_{b<c,\ b,c\ne i,j} w_b w_c$. Write $E=\sum_{b<c}w_b w_c$ and $C=E+E_0$. Expanding $M_2=A^2\mathbf 1$ gives

$$
M_2(i)=C+yU,\qquad M_2(j)=C+xU,\qquad C-xU=xy+yU+2E_0>0.
$$

Thus $r=M_2(i)/M_2(j)$ is a convex combination of $1$ and $y/x$, with weight $C/(C+xU)>1/2$ on $1$. In particular $1>r>(1+y/x)/2\ge\sqrt{y/x}$. Set $S=\sum_{b\ne i,j}w_b M_2(b)^k$ and $B=xM_2(i)^k$. Both are positive. The ratio of the remaining contributions is

```math
\frac{H(i)}{H(j)}
=r^{m-2}\frac{S+yM_2(j)^k}{S+xM_2(i)^k}
=\frac{S}{S+B}\,r^{m-2}+\frac{B}{S+B}\,\frac{y}{x}r^{m-2-k}.
```

The first value in this convex combination is at most one. The second is at most $(y/x)r^{-2}<1$, since $m\ge k$ and $r<1$. Hence $H(i)<H(j)$ for every $w_i>w_j$. If $w_i=w_j$, exchanging the two colors gives $H(i)=H(j)$.

The Dirichlet identity for joining two arms gives the weight difference. [Arm comparison, equation (5)](weighted-tree-colorings-odd-bridge.md#3-comparing-the-tree-with-the-path)

$$
Z_T(w)-Z_{T'}(w)
=\frac12\sum_{i,j}w_i(A^2)_{ij}
    \bigl(H(i)-H(j)\bigr)\bigl(M_2(i)-M_2(j)\bigr).
$$

Both differences have the same sign for every pair. If some weights are unequal, their pair contributes strictly positively, since $(A^2)_{ij}>0$ and both differences are strict. Equal weights give equality by the tree coloring count.

[Two trivalent vertices at odd distance](weighted-tree-colorings-odd-bridge.md) · [Three colors on trees with at most two branching vertices](weighted-tree-colorings-three-colors.md)
