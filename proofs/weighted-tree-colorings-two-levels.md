# Weighted tree colorings with two distinct color weights

**English** · [简体中文](weighted-tree-colorings-two-levels.zh-CN.md)

Let $`\mathcal C_q(T)`$ be the set of colorings of $`T`$ with $`q\ge3`$ colors in which adjacent vertices receive distinct colors. For positive color weights $`w_1,\ldots,w_q`$, define

```math
Z_T(w)=\sum_{\sigma\in\mathcal C_q(T)}\prod_{v\in V(T)}w_{\sigma(v)}.
```

For positive integer weights, $`Z_T(w)`$ counts the homomorphisms from $`T`$ to the complete multipartite graph with part sizes $`w_1,\ldots,w_q`$. Each proper coloring specifies a part at each vertex, and the weight counts the ways to choose a target vertex in each specified part. Galvin, Marmorino, McMillon, Nir and Redlich ask whether the path minimizes this count for every complete multipartite target. [*Hoffman–London graphs*, Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)

**Theorem.** Suppose the positive real color weights take at most two distinct values. For every $`n\ge1`$ and every $`n`$-vertex tree $`T`$,

```math
Z_T(w)\ge Z_{P_n}(w).
```

When the weights take two distinct values, equality holds exactly when $`T`$ is a path. When all weights equal $`c`$, every tree has $`Z_T(w)=q(q-1)^{n-1}c^n`$. Indeed, with a root fixed, there are $`q`$ choices for its color and $`q-1`$ choices for each other vertex after its parent has been colored.

## 1. Transfer matrix and branch ratios

Let $`m_1`$ colors have weight $`a`$ and $`m_2`$ have weight $`b`$, with $`a\gt b\gt 0`$ and $`m_1+m_2=q`$. For a rooted subtree, condition on one specified color at the root and sum the weights from all vertices except that root. Permuting colors of the same weight leaves this sum unchanged, so the two possible sums form a positive vector. If this vector is $`U`$ for a branch rooted at a child, the factor contributed at the parent is $`CU`$, where

```math
C=
\begin{pmatrix}
(m_1-1)a & m_2 b\\ m_1 a & (m_2-1)b
\end{pmatrix},
\qquad
\mu=(m_1a,m_2b).
```

The entry $`C_{ij}`$ counts the available colors in group $`j`$ for the child of a vertex with a specified color in group $`i`$, each multiplied by its weight. The measure $`\mu`$ sums the weights of all choices for a root color in each group. In particular, $`\mu_1C_{12}=\mu_2C_{21}`$. Products and powers of positive vectors used for branch contributions are coordinatewise.

For a positive vector $`U`$, write $`\rho(U)=U_1/U_2`$. The ratio of $`CU`$ is $`\phi(\rho(U))`$, where

```math
\phi(s)=\frac{(m_1-1)as+m_2b}{m_1as+(m_2-1)b},
\qquad
H=C\mathbf 1,
\qquad
h=\rho(H)=\phi(1),
\qquad
t=\frac ba .
```

Here $`\mathbf 1=(1,1)^{\mathsf T}`$, so $`H`$ is the contribution of a leaf. The ratio map is strictly decreasing because $`\det C=-(q-1)ab\lt 0`$. With $`S=m_1a+m_2b`$, we have $`h=(S-a)/(S-b)`$ and $`S\gt a+b`$. Thus $`h\lt 1`$ and $`a(S-a)-b(S-b)=(a-b)(S-a-b)\gt 0`$ gives $`h\gt t`$. Substitution gives $`\phi(t)=1`$. In summary,

**(1)**

```math
0\lt t\lt h\lt 1,
\qquad
\phi(t)=1.
```

## 2. Effect of moving a branch

Consider endpoints $`p,s`$ of a path of one or two edges. Let $`X,Y`$ be their fixed branch factors, respectively, and let $`F`$ be the factor moved from $`p`$ to $`s`$. The path kernel $`L`$ is $`C`$ for one edge. For two edges it is $`C\mathrm{diag}(D)C`$, where $`D`$ is the fixed branch factor at the intervening vertex. In either case $`\mu_1L_{12}=\mu_2L_{21}\gt 0`$. For the two-edge case this follows from reversibility of $`C`$ and the fact that $`C`$ has positive off-diagonal entries and at least one positive diagonal entry, since $`q\ge3`$.

The original weight sum is $`\sum_{i,j}\mu_iL_{ij}X_iF_iY_j`$. After reattachment the sum is $`\sum_{i,j}\mu_iL_{ij}X_iY_jF_j`$. The diagonal terms cancel, leaving

**(2)**

```math
Z_{\rm old}-Z_{\rm new}
=\mu_1L_{12}(F_1-F_2)(X_1Y_2-X_2Y_1).
```

The sign is the sign of $`(\rho(F)-1)(\rho(X)-\rho(Y))`$. This formula also applies to several branches moved together by taking $`F`$ to be the product of their contributions.

## 3. A counterexample has no vertex of degree two

Suppose some nonpath $`T`$ satisfies $`Z_T(w)\le Z_{P_n}(w)`$. Choose such a tree with the smallest $`n`$, and among those choose one with least $`Z_T(w)`$. At this order, a tree with smaller weight sum would be a smaller-valued counterexample, since the path has weight sum at least $`Z_T(w)`$.

If $`T`$ has a vertex of degree two, fix its neighbors and consider replacing the two-edge connection by a chain of $`\ell`$ edges. Keep the exterior branches fixed. Write $`T_\ell`$ for the resulting tree, so $`T=T_2`$ and $`|V(T_\ell)|=n-2+\ell`$. At $`\ell=0`$ both edges are contracted, and their exterior branches meet at the resulting vertex. For some exterior factors $`X,Y`$, the weight sum of $`T_\ell`$ is $`\sum_{i,j}\mu_i (C^\ell)_{ij}X_iY_j`$. At $`\ell=0`$, the identity matrix pairs the factors for each color group at the merged vertex, and $`\mu`$ counts its color weight once. The path with $`n-2+\ell`$ vertices has weight sum $`\mu C^{n-3+\ell}\mathbf 1`$.

Since $`\mathrm{tr}C=(m_1-1)a+(m_2-1)b\gt 0`$, the Cayley–Hamilton identity gives

```math
C^2=(\mathrm{tr}C)C+(q-1)ab\,I.
```

Set $`\Delta_\ell=Z_{T_\ell}(w)-Z_{P_{n-2+\ell}}(w)`$. Both terms obey the matrix recurrence, so

**(3)**

```math
\Delta_2=(\mathrm{tr}C)\Delta_1+(q-1)ab\,\Delta_0.
```

Minimal order gives $`\Delta_0\ge0`$. Suppressing one degree-two vertex to form $`T_1`$ preserves all other vertex degrees, including a degree of at least three, so $`T_1`$ is a nonpath of smaller order and $`\Delta_1\gt 0`$. Equation (3) contradicts $`\Delta_2\le0`$.

## 4. Moving branches decreases the weight sum

With one branching vertex and no degree-two vertex, $`T`$ is a star with center $`u`$ and $`d\ge3`$ leaves. Choose two leaves $`x_1,x_2`$, delete $`ux_2`$ and add $`x_1x_2`$. For the endpoints $`u,x_1`$ in (2), the factors are $`F=H`$, $`X=H^{d-2}`$ and $`Y=\mathbf 1`$. The difference is strictly positive because $`(h-1)(h^{d-2}-1)\gt 0`$.

With at least two branching vertices, those vertices induce a tree, since paths between them contain neither leaves nor degree-two vertices. Choose a leaf $`u`$ of that induced tree. Its sole branching neighbor is $`v`$, and its other neighbors are leaves $`x_1,\ldots,x_k`$ with $`k\ge2`$. Let $`z_1,\ldots,z_j`$ be the neighbors of $`v`$ other than $`u`$. For each $`i`$, let $`B_i`$ be the rooted component on the $`z_i`$ side of the edge $`vz_i`$. Write $`U_i`$ for its conditional vector at $`z_i`$, excluding the weight at $`z_i`$, and set

```math
R_i=\rho(U_i),
\qquad
r_i=\rho(CU_i)=\phi(R_i),
\qquad
r_v=\prod_{i=1}^j r_i.
```

Thus the branch through $`v`$ contributes a factor of ratio $`\phi(r_v)`$ at $`u`$. Each move below reconnects detached components by one edge per component, producing a tree of the same order.

**Move one leaf to another leaf.** If $`r_v\gt t`$, delete $`ux_2`$ and add $`x_1x_2`$. Apply (2) at $`u,x_1`$ with moved factor $`H`$ and fixed factors of ratios $`h^{k-2}\phi(r_v)`$ and $`1`$. By (1) and strict decrease of $`\phi`$, $`\phi(r_v)\lt 1`$. The old weight sum exceeds the new one because

**(4)**

```math
(h-1)\bigl(h^{k-2}\phi(r_v)-1\bigr)\gt 0.
```

It remains to consider $`r_v\le t`$. Since $`t\lt 1`$, some $`r_i\lt 1`$. For this index put $`W=\prod_{\ell\ne i}r_\ell`$.

**Move a whole branch when $`W\lt 1`$.** Delete $`vz_i`$ and add $`x_1z_i`$. In (2) the path is $`v,u,x_1`$. The intervening factor is $`H^{k-1}`$ from the other leaves at $`u`$. The moved factor is $`CU_i`$, and the fixed factors at the endpoints have ratios $`W`$ and $`1`$. The old weight sum exceeds the new one because

**(5)**

```math
(r_i-1)(W-1)\gt 0.
```

**Move the other leaves of $`u`$ when $`W\ge1`$.** Keep $`x_1`$ at $`u`$. For $`\ell=2,\ldots,k`$, delete $`ux_\ell`$ and add $`z_ix_\ell`$. Use the path $`u,v,z_i`$ in (2). The intervening factor comes from the branches at $`v`$ other than those through $`u`$ and $`z_i`$. The moved factor is $`H^{k-1}`$, the fixed factor at $`u`$ is $`H`$, and the fixed factor at $`z_i`$ is $`U_i`$. Since $`r_iW=r_v\le t\lt h=\phi(1)`$ and $`W\ge1`$, we have $`\phi(R_i)=r_i\lt h`$. Strict decrease of $`\phi`$ gives $`R_i\gt 1`$. The old weight sum exceeds the new one because

**(6)**

```math
(h^{k-1}-1)(h-R_i)\gt 0.
```

One of these moves always produces a tree of the same order with strictly smaller weight sum, contradicting the choice of $`T`$. This proves the strict inequality for every nonpath when both weight values occur.
