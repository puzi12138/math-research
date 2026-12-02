# Weighted tree colorings with even or long segments between branching vertices

**English** · [简体中文](weighted-tree-colorings-branch-parity.zh-CN.md)

Give the $`q\ge3`$ colors positive weights $`w_1,\ldots,w_q`$. For a finite tree $`T`$, let $`Z_T(w)`$ be the sum of $`\prod_{v\in V(T)}w_{\sigma(v)}`$ over colorings $`\sigma`$ in which adjacent vertices receive distinct colors. Write $`P_n`$ for the path on $`n`$ vertices. A branching vertex has degree at least three. A connector is a path with branching endpoints and degree-two interior vertices. All lengths count edges.

**Theorem.** Let $`T`$ have $`n\ge1`$ vertices. If all branching vertices of $`T`$ belong to the same bipartition class, then

```math
Z_T(w)\ge Z_{P_n}(w).
```

This hypothesis is equivalent to every connector having even length. For these trees, order the colors so that $`w_1\le\cdots\le w_q`$ and substitute $`w_i=t_1+\cdots+t_i`$. Then $`Z_T(w)-Z_{P_n}(w)`$ has nonnegative coefficients in $`t_1,\ldots,t_q`$.

For each fixed unequal weight vector $`w`$, the same inequality also holds if every connector has even length or length at least the explicit threshold $`d_0(w)`$ in Section 4. Under either hypothesis, the inequality is strict for every nonpath whenever the weights are unequal. If all weights equal $`c`$, the common value is $`c^nq(q-1)^{n-1}`$, by coloring the root first and then giving each child any color distinct from its parent's.

For positive integer weights, $`Z_T(w)`$ counts homomorphisms to the complete multipartite graph with part sizes $`w_1,\ldots,w_q`$. A proper coloring specifies a part for each vertex, with $`w_i`$ choices of image in part $`i`$. [Galvin, Marmorino, McMillon, Nir and Redlich, Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)

## 1. Ordered path contributions

Define the transfer matrix, the contribution of a path of length $`a`$, and a weighted inner product by

```math
A_{ij}=w_j\mathbf 1_{\{i\ne j\}},\qquad
M_a=A^a\mathbf 1,\qquad
\langle f,g\rangle_w=\sum_i w_if_i g_i .
```

Here $`M_a(i)`$ is the contribution conditional on the path starting in color $`i`$, with the starting vertex's weight excluded. Products of vectors are entrywise. The identity $`w_i A_{ij}=w_j A_{ji}`$ makes $`A`$ self-adjoint in this inner product and gives $`w_i(A^a)_{ij}=w_j(A^a)_{ji}`$ for every power. Comparing the $`(i,j)`$ entry of $`A^aA=AA^a`$ using this symmetry yields

```math
M_a(i)-M_a(j)=(w_j-w_i)\frac{(A^a)_{ij}}{w_j}\qquad (a\ge1).
\tag{1}
```

The off-diagonal entries of $`A`$ are positive, and all entries of $`A^2`$ are positive because $`q\ge3`$. Every higher power is positive, since each column of $`A`$ contains a positive entry. Thus $`M_a`$ is nonincreasing in the color weight, with a strict decrease across unequal weights. It has equal entries at equal weights.

For any vector $`h`$, two steps give

```math
(A^2 h)_i-(A^2 h)_j
=(w_j-w_i)\sum_{k\ne i,j} w_k h_k+w_iw_j(h_i-h_j).
\tag{2}
```

In fact $`(Ah)_i=\sum_k w_kh_k-w_i h_i`$, and subtracting the two entries after one more step gives (2). If $`h`$ is positive and nonincreasing in the color weight, with equal entries at equal weights, then $`A^2 h`$ has these properties and strictly decreases across unequal weights. The sum over $`k\ne i,j`$ makes the inequality strict. Every positive even power of $`A`$ has the same property.

## 2. Joining pendant arms

The branching vertices form a tree when each connector is represented by one edge. Indeed, the path between any two branching vertices passes through a sequence of connectors, and a cycle of connectors would give a cycle in $`T`$. This also proves the equivalence between even connectors and a common bipartition class. If at least two branching vertices are present, choose a leaf of this tree of branching vertices. Its vertex $`v`$ in $`T`$ has one connector and at least two pendant arms. A pendant arm is a path from $`v`$ to a leaf with only degree-two vertices in its interior.

Given the color of a branching vertex, the contribution of the part on one side of a connector of length $`d`$ is $`A^d h`$. Here $`h`$ is the product of the contributions of all other arms and connectors at its far endpoint. Rooting the tree of branching vertices at $`v`$ computes these factors starting from its leaves. The factors from the arms have the order given by (1). Multiplication preserves this order on positive vectors, and each even connector propagates it by (2). Section 4 proves that sufficiently long connectors also propagate the order. Consequently the factor reaching $`v`$ along its one connector is strictly decreasing across unequal weights.

Choose two pendant arms of lengths $`a,b\ge1`$ at $`v`$. Delete the edge from $`v`$ to the first vertex of the $`b`$-arm and attach that vertex to the tip of the $`a`$-arm. The resulting tree $`T'`$ has the same vertices, with one arm of length $`a+b`$ in place of the two and one fewer leaf. Let $`F`$ be the product of all factors at $`v`$ apart from the two chosen arms. For a tree with exactly one branching vertex, choose any two arms there. The factor $`F`$ then includes at least one other arm, which gives strict decrease across unequal weights by (1).

The difference in the partition functions is

```math
Z_T(w)-Z_{T'}(w)=\langle F,M_a M_b-M_{a+b}\rangle_w.
```

Expand the inner product using $`M_a(i)=\sum_j(A^a)_{ij}`$ and $`M_{a+b}=A^a M_b`$. The identity for $`w_i(A^a)_{ij}`$ pairs the terms indexed by $`(i,j)`$ and $`(j,i)`$ to give

```math
Z_T(w)-Z_{T'}(w)
=\sum_{i\lt j}w_i(A^a)_{ij}(F_i-F_j)\bigl(M_b(i)-M_b(j)\bigr).
\tag{3}
```

Each summand is nonnegative because the two differences have the same sign or vanish. For unequal weights, a pair with distinct weights gives a positive summand. The move creates no branching vertex. If $`v`$ ceases to be a branching vertex, it was a leaf of the tree of branching vertices, so no connector between surviving branching vertices changes length. The move can therefore be repeated under the theorem's hypothesis, and the decreasing leaf count ensures it ends in $`P_n`$. This proves the inequalities and the strictness assertion.

## 3. Coefficients in the ordered gaps

When every connector is even, the same argument gives coefficientwise nonnegativity in the ordered gaps. The quotient $`(A^a)_{ij}/w_j`$ in (1) is a polynomial with nonnegative coefficients in the original weights because each walk contributing to $`(A^a)_{ij}`$ ends with a factor of $`w_j`$. For $`i\lt j`$, the factor $`w_j-w_i=t_{i+1}+\cdots+t_j`$ has nonnegative coefficients. Thus each ordered difference $`M_a(i)-M_a(j)`$ has nonnegative coefficients after the substitution.

Each entry of every contribution vector is itself a polynomial with nonnegative coefficients. For ordered differences, formula (2) propagates this property through even connectors. It is preserved by products since

```math
f_i g_i-f_j g_j=(f_i-f_j)g_i+f_j(g_i-g_j).
```

Both differences in each summand of (3) therefore have nonnegative coefficients for $`i\lt j`$. Sum the differences from all the joins to obtain the coefficientwise claim for $`Z_T(w)-Z_{P_n}(w)`$.

## 4. An explicit threshold for long connectors

Let $`W=\operatorname{diag}(w_1,\ldots,w_q)`$ and $`v_i=\sqrt{w_i}`$. The symmetric matrix similar to $`A`$ is

```math
S=W^{1/2}AW^{-1/2}=vv^{\mathsf T}-W.
```

It is negative definite on $`v^\perp`$, so all eigenvalues other than its positive Perron eigenvalue $`\lambda`$ are negative. Since $`A^2`$ is entrywise positive, the largest modulus of these other eigenvalues divided by $`\lambda`$ is a number $`\rho\in(0,1)`$. Normalize the positive Perron vector $`p`$ of $`A`$ by $`\langle p,p\rangle_w=1`$. The eigenvalue equation gives $`p_i=\kappa/(\lambda+w_i)`$ with $`\kappa>0`$ independent of $`i`$.

For unequal weights define

```math
\delta=\left(\min_k\sqrt{w_k}\,p_k\right)
\min_{w_i>w_j}\frac{p_j-p_i}{\sqrt{1/w_i+1/w_j}}.
```

```math
d_0(w)=\max\left\{1,\,1+\left\lfloor\frac{\log\delta}{\log\rho}\right\rfloor\right\}.
```

Here $`\delta>0`$, and every integer $`d\ge d_0(w)`$ satisfies $`\rho^d\lt\delta`$. Put $`u=W^{1/2}p`$, which has Euclidean norm one. The spectral theorem gives $`\lambda^{-d}S^d=uu^{\mathsf T}+E_d`$ with $`\|E_d\|_2\le\rho^d`$ in operator norm. For $`w_i>w_j`$ set $`g_{ij}=e_j/\sqrt{w_j}-e_i/\sqrt{w_i}`$, where $`e_i`$ is the $`i`$-th coordinate vector. Conjugating back to $`A`$ gives, for each column $`k`$,

```math
\frac{(A^d)_{jk}-(A^d)_{ik}}{\lambda^d\sqrt{w_k}}
=(p_j-p_i)u_k+g_{ij}^{\mathsf T}E_d e_k.
```

The absolute value of the last term is at most $`\rho^d\sqrt{1/w_i+1/w_j}`$, strictly less than the first term when $`d\ge d_0(w)`$. Therefore $`A^d`$ sends each nonzero nonnegative input to a vector that strictly decreases across unequal weights. It preserves equality within each equal-weight group whenever the input has that property, since $`A`$ commutes with permutations inside each group. The recursion in Section 2 uses positive inputs with this symmetry, so these lengths may be used along with the even lengths.
