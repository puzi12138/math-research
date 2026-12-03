# Three weighted colors on trees with at most two branching vertices

**English** · [简体中文](weighted-tree-colorings-three-colors.zh-CN.md)

Give the three colors positive weights $w_1,w_2,w_3$. The total weight of the proper colorings of a tree $T$ is

$$
Z_T(w)=\sum_{\sigma\ \mathrm{proper}}\prod_{v\in V(T)}w_{\sigma(v)}.
$$

Here a coloring is proper if the ends of every edge have distinct colors. A branching vertex is a vertex of degree at least three.

**Theorem.** For every tree $T$ on $n$ vertices with at most two branching vertices, $Z_T(w)\ge Z_{P_n}(w)$, where $P_n$ is the $n$-vertex path. If two colors have different weights, equality holds exactly when $T$ is a path. If all three weights equal $c$, every tree on $n$ vertices has total weight $3\cdot 2^{n-1}c^n$.

For positive integer weights, each proper coloring specifies one part of a complete tripartite target at every source vertex. For each source vertex one may independently choose any target vertex in its specified part, giving exactly the product of the selected part sizes, counted with multiplicity. Thus the theorem treats a case of the path comparison in Galvin, Marmorino, McMillon, Nir and Redlich. [Hoffman–London graphs, Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)

## 1. Path messages and merging arms

Put $`A_{ij}=w_j\mathbf 1_{\{i\ne j\}}`$ and $M_\ell=A^\ell\mathbf 1$ for $\ell\ge0$, where $\mathbf 1$ is the vector of ones. With starting color $i$, an $\ell$-edge path contributes $M_\ell(i)$ after omitting the weight of the starting vertex. All these entries are positive. The kernel $A$ satisfies detailed balance, which extends to all its powers.

$$
\langle X,Y\rangle_w=\sum_i w_i X(i)Y(i),\qquad
w_i(A^\ell)_{ij}=w_j(A^\ell)_{ji}.
$$

For $w_i>w_j$, the entries $M_\ell(i)$ and $M_\ell(j)$ are strictly ordered as $M_\ell(i)<M_\ell(j)$ for $\ell\ge1$. The weighted entries satisfy $w_i M_\ell(i)>w_j M_\ell(j)$ for $\ell\ge0$. Indeed, the second inequality holds at $\ell=0$, while the first is then equality. The identities

$$
\begin{aligned}
M_{\ell+1}(i)-M_{\ell+1}(j)
   &=w_jM_\ell(j)-w_iM_\ell(i),\\
w_iM_{\ell+1}(i)-w_jM_{\ell+1}(j)
   &=(w_i-w_j)\sum_{h\ne i,j}w_hM_\ell(h)
     +w_iw_j\bigl(M_\ell(j)-M_\ell(i)\bigr)
\end{aligned}
$$

propagate both inequalities because the third color contributes a positive term to the second line. For tied weights, exchanging the two colors gives equal entries. In particular, a product of messages for one or more positive path lengths decreases strictly across unequal weights.

We will also use the fact that $A^2H$ is positive and decreases strictly across unequal weights whenever $H$ is positive and satisfies $H(i)\le H(j)$ for $w_i\ge w_j$, with equality at tied weights. Indeed,

$$
(A^2H)(i)-(A^2H)(j)
=-(w_i-w_j)\sum_{h\ne i,j}w_h H(h)
  +w_iw_j\bigl(H(i)-H(j)\bigr).
$$

An arm is a positive-length path from a branching vertex to a leaf with only degree-two interior vertices. Suppose two arms of lengths $a,b$ meet at a vertex, with remaining contribution $J(i)$ when the vertex has color $i$, excluding its own weight. Merging the two arms into a single $(a+b)$-edge arm preserves the number of vertices. It can be done by detaching the $b$-edge arm and attaching its first vertex to the leaf of the $a$-edge arm. Since $M_a=A^a\mathbf 1$ and $M_{a+b}=A^aM_b$, detailed balance gives

**(1)**

$$
\begin{aligned}
Z_{\mathrm{old}}-Z_{\mathrm{new}}
 &=\sum_i w_i J(i)\bigl(M_a(i)M_b(i)-M_{a+b}(i)\bigr)\\
 &=\frac12\sum_{i,j} w_i(A^a)_{ij}
       \bigl(J(i)-J(j)\bigr)\bigl(M_b(i)-M_b(j)\bigr).
\end{aligned}
$$

In fact, expanding the first line gives the sum with $J(i)(M_b(i)-M_b(j))$. Pairing the ordered color pairs yields the second line. If $J$ decreases in the weight order, the difference is nonnegative. If $J$ decreases strictly across unequal weights and the weights are unequal, the difference is positive. For any such color pair the two message differences are strict, and $(A^a)_{ij}>0$ for distinct $i,j$ and $a\ge1$. This positivity follows from the positive off-diagonal entries of $A$ and the entrywise positivity of $A^2$, which is preserved on multiplication by $A$.

A tree with exactly one branching vertex consists of at least three arms at that vertex. Repeatedly merge two arms until a path remains. At each step at least one other arm provides the factor $J$, so (1) gives a strict decrease for unequal weights.

Consider now a tree with exactly two branching vertices $u,v$, which are joined by a path of length $d\ge1$. Outside this path every component attached to either vertex is an arm. If $d$ is even, let $G$ be the product of the arm messages at $v$. The factor contributed by the connector and the $v$-arms, as seen at $u$, is $A^dG$. By the $A^2$ identity it decreases strictly across unequal weights. Hence (1) permits successive merges at $u$ with a strict decrease for unequal weights, until $u$ has only one external arm. The resulting tree has one branching vertex, so the same comparison finishes at the path.

## 2. Reducing each path length to one or two

It remains to prove strictness for unequal weights with an odd connector. Fix unequal positive weights and suppose a nonpath tree in the theorem satisfies $Z_T\le Z_{P_n}$. Among such trees take one with the smallest $n$, then with the smallest $`D(T)=\sum_{v\in V(T)}\max\{\deg_T(v)-2,0\}`$. There are finitely many tree shapes of each order. Section 1 shows that the chosen tree must have exactly two branching vertices.

Write $e_2=\sum_{i<j}w_iw_j$ and $e_3=w_1w_2w_3$. Expanding the determinant gives $\det(\lambda I-A)=\lambda^3-e_2\lambda-2e_3$. By Cayley–Hamilton,

**(2)**

$$
A^\ell=e_2A^{\ell-2}+2e_3A^{\ell-3}\qquad(\ell\ge3).
$$

Fix one arm or the connector and vary only its length $\ell$, keeping all attachments fixed. Let $T_\ell$ denote the resulting tree on $n_\ell=n_0+\ell$ vertices. At length zero, an arm disappears into its center, or a connector is contracted to one branching vertex whose other incident edges are those of both centers. The transfer contribution for the varying segment is of the form $\langle X,A^\ell Y\rangle_w$, with fixed endpoint factors $X,Y$. At zero length the identity matrix forces a common color at the coinciding endpoints, and the inner product counts the resulting vertex weight once. In each case $n_0\ge1$. The comparison path contributes $\langle\mathbf 1,A^{n_0+\ell-1}\mathbf 1\rangle_w$, so the difference $\Delta_\ell=Z_{T_\ell}-Z_{P_{n_\ell}}$ obeys

**(3)**

$$
\Delta_\ell=e_2\Delta_{\ell-2}+2e_3\Delta_{\ell-3}\qquad(\ell\ge3).
$$

If the chosen tree has a length $\ell\ge3$, the shortening to $\ell-2\ge1$ preserves the branch degrees and gives a smaller nonpath tree, so $\Delta_{\ell-2}>0$. The shortening to $\ell-3$ gives another smaller tree with at most two branching vertices, so $\Delta_{\ell-3}\ge0$, with zero allowed for a path. Both coefficients in (3) are positive. Thus every arm length and the connector length must be one or two in the chosen tree. The connector is odd, so the two branching vertices are adjacent.

## 3. Adjacent branching vertices

Any of the next moves preserves the number of vertices, creates no new branching vertex, and decreases $D(T)$ by one. The resulting tree is either a path or has strictly greater total weight than the path by the choice of $T$. A move that strictly decreases $Z_T$ will therefore give the required contradiction.

**A leaf is adjacent to a branching vertex.** Let $\xi$ be a leaf at $u$. Move an arm of length $b$ from the neighboring branching vertex $v$ to $\xi$ by reattaching its first edge. Now $\xi$ has degree two and $v$ loses one incident edge. Write $F(c)$ and $G(i)$ for the products of the remaining arm messages at $u$ and $v$. Given color $c$ at $u$, let $i,j\ne c$ be the colors of $v,\xi$. The moved arm contributes $M_b(i)$ before the move and $M_b(j)$ after it. Averaging over the two orders of $i,j$ gives

**(4)**

$$
Z_{\mathrm{old}}-Z_{\mathrm{new}}
=\frac12\sum_c w_c F(c)
  \sum_{i,j\ne c} w_iw_j\bigl(G(i)-G(j)\bigr)\bigl(M_b(i)-M_b(j)\bigr).
$$

At least one arm remains at $v$, so $G$ and $M_b$ both decrease strictly across unequal color weights. All summands are nonnegative. For a pair $i,j$ of unequal weights, any third color $c$ gives a positive term. This move works for every $q\ge3$.

**All external arms have length two.** Let $u,v$ have $m,k$ external arms with $m\ge k\ge2$. Merge two arms at $u$. The remaining factor in (1) is $J=M_2^{m-2}A(M_2^k)$, where powers and products of vectors are taken entrywise. For $x=w_i>y=w_j$, let $h$ be the third color and $z=w_h$. The two-edge messages satisfy

**(5)**

$$
M_2(i)=e_2+yz,\qquad M_2(j)=e_2+xz,\qquad
r=\frac{M_2(i)}{M_2(j)}>\frac{1+y/x}{2}\ge\sqrt{y/x}.
$$

The first inequality follows from $e_2>xz$. Put $g=M_2^k$, so $g(i)=r^k g(j)$. By (5), $y<xr^2$, and $r^{k-2}\le1$ since $0<r<1$ and $k\ge2$. Comparing the two terms in $Ag$ gives

**(6)**

```math
r^{k-2}(Ag)(i)
=r^{k-2}\bigl(y g(j)+z g(h)\bigr)
\lt x g(i)+z g(h)=(Ag)(j).
```

Multiplying by $r^{m-k}$ gives $J(i)/J(j)<r^{m-k}\le1$. The strict inequality in (6) also covers $m=k=2$. At tied weights the entries agree by color symmetry. The arm merge therefore strictly decreases the total weight by (1).

The two cases exhaust the reduced tree and contradict the minimal choice for unequal weights. If the three weights are all $c$, each coloring contributes $c^n$. Starting from a root, there are three choices at the root and two for each remaining vertex given its parent's color, yielding the asserted equality for every tree.

[Two weight values on arbitrary trees](weighted-tree-colorings-two-levels.md) · [Two degree-three branching vertices at odd distance with at least three colors](weighted-tree-colorings-odd-bridge.md)
