# Weighted tree colorings with two trivalent vertices at odd distance

**English** · [简体中文](weighted-tree-colorings-odd-bridge.zh-CN.md)

Let $q\ge3$ and give each color $i$ a positive weight $w_i$. For a tree $T$, define

$$
Z_T(w)=\sum_{\sigma}\prod_{v\in V(T)}w_{\sigma(v)},
$$

where $\sigma$ ranges over the colorings in which adjacent vertices receive different colors.

**Theorem.** Suppose the only two vertices of $T$ of degree at least three both have degree three, and the distance between them is odd. If $T$ has $n$ vertices, then $Z_T(w)\ge Z_{P_n}(w)$, where $P_n$ is the $n$-vertex path. Equality holds exactly when all color weights are equal.

For positive integer weights, $Z_T(w)$ counts homomorphisms to the complete multipartite graph with part sizes $w_1,\ldots,w_q$. The path comparison for complete multipartite targets is Problem 6.4 of Galvin, Marmorino, McMillon, Nir, and Redlich. [Hoffman–London graphs, §6](https://arxiv.org/html/2512.23828v1#S6)

## 1. Weighted path sums

Write $`A_{ij}=w_j\mathbf 1_{\{i\ne j\}}`$ and $M_\ell=A^\ell\mathbf 1$ for $\ell\ge0$, where $\mathbf 1$ is the vector of ones. Then $M_\ell(i)$ sums the weights of proper colorings of an $\ell$-edge path starting in color $i$, with the weight of the starting vertex omitted. The entries of $M_\ell$ are positive. Detailed balance makes $A$ and all its powers self-adjoint in the weighted inner product

$$
\langle f,g\rangle_w=\sum_i w_i f(i)g(i),\qquad
w_i(A^\ell)_{ij}=w_j(A^\ell)_{ji}.
$$

Every entry of $A^2$ is positive. For distinct endpoints a two-step transition can use a third color, and for equal endpoints it can use any different color. Multiplication on the right by $A$ keeps a positive matrix positive because each column of $A$ contains a positive entry. Thus $(A^\ell)_{ij}>0$ for distinct $i,j$ and every $\ell\ge1$.

Fix colors $i,j$ with $x=w_i>y=w_j$, and set $K_\ell=(A^{\ell+1})_{ij}/y$ for $\ell\ge0$. The decomposition $`A=\mathbf 1w^{\mathsf T}-\mathop{\mathrm{diag}}\nolimits(w)`$ and detailed balance give two expressions for the same entry of $A^\ell A$ and $AA^\ell$.

$$
(A^{\ell+1})_{ij}
=yM_\ell(i)-y(A^\ell)_{ij}
=yM_\ell(j)-x(A^\ell)_{ij}.
$$

It follows that $xM_\ell(i)-yM_\ell(j)=(x-y)K_\ell$ and, for $\ell\ge1$,

**(1)**

$$
M_\ell(i)=K_\ell+yK_{\ell-1},\qquad
M_\ell(j)=K_\ell+xK_{\ell-1}.
$$

In particular $M_\ell(i)<M_\ell(j)$ for every $\ell\ge1$ when $w_i>w_j$. If $w_i=w_j$, exchanging those colors gives equal path sums.

## 2. Combining the two arm configurations

For positive arm lengths $a,b$, write $F=M_a M_b$ for the two-arm contribution at a vertex, using entrywise multiplication, and $P=M_{a+b}$ for the contribution when the two arms are merged. Applying (1) to $F$ and the weighted difference formula to $P$ gives

**(2)**

$$
\frac{x(F+P)(i)-y(F+P)(j)}{x-y}
=K_aK_b-xyK_{a-1}K_{b-1}+K_{a+b}.
$$

In the matrix product $A^a A A^b$, retain the term with intermediate colors $j,i$. It counts the concatenation of an $a$-step walk from $i$ to $j$, one step from $j$ to $i$, and a $b$-step walk from $i$ to $j$. All terms have nonnegative weight, so

$$
(A^{a+b+1})_{ij}
\ge (A^a)_{ij} A_{ji} (A^b)_{ij}
=x(A^a)_{ij}(A^b)_{ij},
\qquad
K_{a+b}\ge xyK_{a-1}K_{b-1}.
$$

The right side of (2) is therefore at least $K_aK_b>0$. Thus for $h=F+P$, the numbers $w_i h(i)$ increase strictly across unequal weights and agree when the weights agree.

We next apply $A$ along the path between the two branching vertices. For a vector $h$ with the order just proved,

$$
(Ah)(i)-(Ah)(j)=w_j h(j)-w_i h(i),
$$

which is strictly negative whenever $w_i>w_j$. For any positive vector $f$ with $f(i)\le f(j)$ whenever $w_i\ge w_j$, the identity

**(3)**

$$
(A^2 f)(i)-(A^2 f)(j)
=-(w_i-w_j)\sum_{k\ne i,j}w_k f(k)
  +w_iw_j\bigl(f(i)-f(j)\bigr)
$$

shows that $A^2f$ has the same order, with strict inequality for unequal weights. The sum over $k\ne i,j$ is positive because $q\ge3$. Since $Ah$ is positive, applying $A^2$ another $(d-1)/2$ times shows that $A^d h$ decreases strictly across unequal weights for every positive odd $d$. For $d=1$ this follows directly from the formula for $Ah$.

## 3. Comparing the tree with the path

Write $d$ for the distance between the two branching vertices. Their external arms are paths, with positive lengths $a,b$ at one end and $c,e$ at the other. The tree has $n=d+1+a+b+c+e$ vertices. Let $F,P$ be as above and put $G=M_cM_e$, $Q=M_{c+e}$. Merging both pairs of arms leaves a single path of $a+b+d+c+e$ edges and hence $n$ vertices. Summing first over the arm colorings and then over the connector gives

$$
Z_T(w)=\langle F,A^dG\rangle_w,\qquad
Z_{P_n}(w)=\langle P,A^dQ\rangle_w .
$$

Self-adjointness of $A^d$ gives

**(4)**

$$
Z_T(w)-Z_{P_n}(w)
=\frac12\left(
\langle F-P,A^d(G+Q)\rangle_w
+\langle G-Q,A^d(F+P)\rangle_w
\right).
$$

For any vector $J$, use $M_a=A^a\mathbf 1$ and $M_{a+b}=A^aM_b$ to expand the difference between the two arm configurations. Interchanging $i,j$ and averaging by detailed balance gives the Dirichlet identity

**(5)**

```math
\begin{aligned}
\langle F-P,J\rangle_w
&=\sum_{i,j}w_i(A^a)_{ij}\,J(i)\bigl(M_b(i)-M_b(j)\bigr)
\\ &=\frac12\sum_{i,j}w_i(A^a)_{ij}
      \bigl(J(i)-J(j)\bigr)\bigl(M_b(i)-M_b(j)\bigr).
\end{aligned}
```

Take $J=A^d(G+Q)$ and apply the same identity at the other end with $J=A^d(F+P)$ and arm lengths $c,e$. By (1)–(3), both differences in each summand of (5) have the same sign. For any pair with unequal weights, both differences are nonzero and the off-diagonal matrix entry is positive. Thus (4) is nonnegative and is strictly positive whenever the weights are unequal. If all weights equal $s$, every tree on $n$ vertices has $q(q-1)^{n-1}$ proper colorings, each of weight $s^n$, giving equality.
