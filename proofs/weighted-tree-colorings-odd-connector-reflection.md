# Path minimality by reflection at an odd connector

**English** · [简体中文](weighted-tree-colorings-odd-connector-reflection.zh-CN.md) · [Overview](weighted-tree-colorings.md)

Give the $`q\ge3`$ colors arbitrary positive real weights $`w_1,\ldots,w_q`$. For an $`n`$-vertex tree $`T`$, $`Z_T`$ sums the product of the vertex weights over proper colorings. A branching vertex has degree at least three. A connector joins two branching vertices and has only degree-two interior vertices. All lengths count edges.

**Theorem 1.** Suppose precisely one connector has odd length $`d`$. Remove its edges and consider each branch growing out from either of its endpoints. Write $`s_i`$ for the number of vertices that branch adds beyond its endpoint, and $`S=\sum_i s_i`$. If $`S`$ is even and $`2\sum_i s_i^2\le S^2`$, then $`Z_T\ge Z_{P_n}`$, with $`n=d+S+1`$. The inequality is strict at unequal weights, including equality in the size condition. Each branch can have arbitrarily many branching vertices.

**Theorem 2.** Suppose $`n`$ is even. Choose a longest path in $`T`$, and take its middle edge if its length is odd, or either of its two edges incident to its middle vertex if its length is even. The same strict comparison holds for every nonpath under either hypothesis below.

- Exactly one connector is odd, and it contains this chosen edge.
- Delete this edge and root each component at the endpoint it contains. At each vertex with two or more children, all of its child subtrees are mutually isomorphic as rooted trees. The two components may differ, and the lengths of their connectors have unrestricted parity.

For instance, every positive-radius ball in an infinite regular tree of odd degree at least three has even order. A central edge on a diameter satisfies the second hypothesis at every radius. Each tree in either theorem has the usual common value $`q(q-1)^{n-1}c^n`$ when all weights are $`c`$.

## 1. Reflected branch contributions

Let $`A_{ij}=w_j{\bf1}_{i\ne j}`$, $`\langle f,g\rangle_w=\sum_i w_if_ig_i`$, and let $`\lambda`$ be the Perron eigenvalue of $`A`$. Set $`K=A/\lambda`$, $`N_t=\langle{\bf1},K^t{\bf1}\rangle_w`$, $`L_t=\lambda^t N_t=Z_{P_{t+1}}`$. Normalize the conditional contribution of each rooted subtree by dividing it by $`\lambda`$ per edge. At a vertex the incoming factors from the children multiply. Crossing an edge toward the parent applies $`K`$ to that product. A leaf contributes the empty product $`1`$ before crossing its edge.

Take any path of odd length $`d\ge1`$ whose interior vertices have degree two. Call this the base path and orient all exterior edges away from it. Its endpoints may have any degree. Denote the products at its endpoints by $`F,G`$. If $`S`$ is the number of exterior edges, then $`Z_T/\lambda^{d+S}=\langle F,K^dG\rangle_w`$. For positive $`f`$ and odd $`t`$ put

```math
b_t(f)=\frac{\langle f,K^t f\rangle_w}{N_t}.
```

The weighted symmetric form of $`A`$ is congruent to $`{\bf1}{\bf1}^{\mathsf T}-I`$. It has one positive and $`q-1`$ negative eigenvalues. The same inertia holds for odd powers. The orthogonal complement of $`F`$ for the form $`\langle \cdot,K^d\cdot\rangle_w`$ is negative definite because $`\langle F,K^dF\rangle_w\gt 0`$. Applying this to $`G-\langle F,K^dG\rangle_w F/\langle F,K^dF\rangle_w`$ gives

**(1)**

```math
\frac{Z_T}{\lambda^{d+S}N_d}\ \ge\ \sqrt{b_d(F)b_d(G)} .
```

Under the symmetric endpoint law $`\pi_t(i,j)=w_i(K^t)_{ij}/N_t`$, $`b_t(f)=\mathbb E[f(I)f(J)]`$. At each vertex with at least two children assume either that all child messages $`f_l`$ are nonincreasing in color weight, or that the rooted child subtrees are mutually isomorphic. One can choose the alternative separately at each vertex. Then

**(2)**

```math
b_t\!\left(\prod_l f_l\right)\ \ge\ \prod_l b_t(f_l).
```

In the first case, the positive functions $`f_l(I)f_l(J)`$ and their products are nonincreasing in each coordinate of the sorted pair. The association theorem for odd $`t`$ applies successively, including when color weights repeat. In the second case all messages equal some $`f`$; apply Jensen's inequality to the appropriate positive integer power of $`f(I)f(J)`$. Vertices with one child require no comparison, regardless of the ordering of its message. [Sorted endpoint association, §2](weighted-tree-colorings-endpoint-association.md#2-association-of-the-sorted-endpoint-colors)

For the unique odd connector in Theorem 1, all required messages are nonincreasing. For a path arm the messages $`M_a=A^a{\bf1}`$ decrease with the weight, while $`w_i M_a(i)`$ increases. These assertions follow together by induction from $`M_{a+1}(i)=\sum_{j\ne i}w_jM_a(j)`$; for $`q\ge3`$ and $`a\ge1`$, $`M_a`$ decreases strictly across different weights. For an internal branch, multiply the messages at its next branching vertex, then cross the even connector. Even powers preserve nonnegative nonincreasing vectors by

```math
(A^2 f)_i-(A^2 f)_j
=-(w_i-w_j)\sum_{l\ne i,j}w_lf_l+w_iw_j(f_i-f_j).
```

This proves the assertion up from the leaves. If the base is a single edge of the odd connector instead, the portions from that edge to the original two endpoints contain only one-child steps until an original endpoint is reached. Their lengths can be odd or even.

## 2. Counting exterior edges by depth

For an exterior edge, define its depth as the distance of its nearer vertex from the base path. Write $`m_j`$ for the number at depth $`j`$. Self-adjointness gives the exact edge identity

```math
b_t(Kf)=\frac{N_{t+2}}{N_t}\,b_{t+2}(f).
```

Use this identity once per edge in (2), starting from (1). An edge at depth $`j`$ is reached after $`j`$ applications of the shift $`t\mapsto t+2`$. The empty products contribute $`b_t({\bf1})=1`$. Thus

**(3)**

```math
\frac{Z_T}{\lambda^{d+S}N_d}
\ \ge\ \prod_{j\ge0}
\left(\frac{N_{d+2j+2}}{N_{d+2j}}\right)^{m_j/2}.
```

At unequal weights, (3) is strict for any nonpath under the local hypotheses of (2). Choose a vertex of greatest depth among those with at least two children, treating both base endpoints as depth zero. Each of its children starts a positive-length path arm. For either of two such arms define $`Y_a=M_a(I)M_a(J)`$. It strictly decreases under each genuine coordinate increase of a sorted pair of **weights**. All functions are constant on ties. On this finite partially ordered set one can therefore choose $`\epsilon\gt 0`$ so that $`Y_b-\epsilon Y_a`$ is still nonincreasing. Applying association to $`Y_a,Y_b-\epsilon Y_a`$ yields $`\mathrm{Cov}(Y_a,Y_b)\ge\epsilon\mathrm{Var}(Y_a)\gt 0`$. For the last inequality take two different-weight colors and pair each with the same third color; every off-diagonal pair has positive mass. This argument uses path messages only at the deepest split. With isomorphic children the strict Jensen inequality there gives the same conclusion. All remaining factors are positive.

Suppose $`S=2k`$. A sufficient condition for (3) to compare $`T`$ to the path is

**(4)**

```math
P(z)=\sum_{j\ge0}m_j z^j-2\sum_{j=0}^{k-1}z^j\ \ge0
\qquad(0\lt z\lt 1).
```

Indeed, write $`C=\|\Pi_\lambda{\bf1}\|_w^2`$, where $`\Pi_\lambda`$ denotes orthogonal Perron projection. Since $`A^2`$ is positive for $`q\ge3`$, every other eigenvalue is $`-\lambda u_\nu`$ with $`0\lt u_\nu\lt 1`$. For odd $`d`$,

```math
N_{d+2j}=C\left(1-\sum_\nu a_\nu z_\nu^j\right),
\qquad z_\nu=u_\nu^2,\qquad
a_\nu=C^{-1}\|\Pi_{-\lambda u_\nu}{\bf1}\|_w^2 u_\nu^d .
```

Here $`\sum a_\nu\lt 1`$ because $`N_d\gt 0`$. Expand $`-\log(1-x)=\sum_{r\ge1}x^r/r`$. Each log increment $`\log N_{d+2j+2}-\log N_{d+2j}`$ is a positive mixture of $`(1-z)z^j`$, with $`z`$ a product of $`r`$ of the $`z_\nu`$. The mixture is independent of $`j`$ and converges absolutely. The log of the right side of (3) minus $`\log(N_{d+S}/N_d)`$ is therefore the same mixture of $`(1-z)P(z)/2`$. This proves the comparison, with strictness supplied by (3) even if $`P`$ vanishes identically.

## 3. Size, reflection, and the center edge

For a single branch of size $`s`$, its exterior parent depths in increasing order satisfy $`h_l\le l-1`$ for $`1\le l\le s`$. Every edge at depth $`j`$ has $`j`$ ancestors. Thus its contribution to $`\sum m_jz^j`$ is at least $`\sum_{j=0}^{s-1}z^j`$. This also proves the reflected branch bound: use the same edge expansion on $`b_d(X)`$ alone, with exponent $`1`$ per edge in place of $`1/2`$. Since each log increment is a mixture of $`(1-z)z^j`$, the lower bound is $`b_d(X)\ge N_{d+2s}/N_d`$. For the unnormalized branch message $`X_{\rm raw}=\lambda^s X`$, this reads $`\langle X_{\rm raw},A^d X_{\rm raw}\rangle_w\ge L_{d+2s}`$. A path branch has equality. A branched subtree has strict inequality at unequal weights by the deepest split.

For $`S=\sum s_i=2k`$, the size hypothesis gives $`\sum s_i^2/S\le k`$. Jensen's inequality with probabilities $`s_i/S`$ gives, for $`u\gt 0`$,

```math
\sum_i s_i e^{-u s_i}\ge S e^{-u\sum_i s_i^2/S}\ge 2k e^{-uk}.
```

Integration from $`0`$ to $`-\log z`$, followed by division by $`1-z`$, yields (4). This proves Theorem 1. When every external branch is a path, $`P(1)=0`$ and $`P'(1)=(\sum_i s_i^2-S^2/2)/2`$. Nonnegativity just to the left of $`1`$ requires $`P'(1)\le0`$. The size condition and (4) are therefore equivalent for path arms.

For a branched example, take any odd base connector, put two leaves at one end, and put a leaf and a two-edge connector at the other end. The far end of that two-edge connector has $`l`$ leaf children, with $`l\ge5`$ odd. Then $`s=(l+2,1,1,1)`$, $`m=(4,1,l)`$, and $`2\sum s_i^2-S^2=l^2-2l-11\gt 0`$. Still every depth prefix satisfies

**(5)**

```math
\sum_{j\lt r}m_j\ge\min(2r,S)\qquad(r\ge0,\ r\ \text{integer}).
```

The coefficients of $`P(z)/(1-z)`$ are precisely the differences in (5) for $`r=1,2,\ldots`$. Hence (5) suffices.

For the chosen central edge in Theorem 2 the two parts of the diameter beyond it have lengths $`H,H`$ or $`H,H-1`$. No other vertex on either side is farther away than its diameter tip on that side, since that would extend the diameter using the opposite tip. Up to the shallower height, two diameter edges contribute at each depth. At the next radius in the unequal-height case all exterior edges have been counted. This proves (5). The two alternatives in Theorem 2 satisfy the local hypotheses of (2), proving both claims.

## 4. Boundary of the local argument

There is an exact necessary condition on an even-order nonpath with $`Z_T\le Z_{P_n}`$ at unequal weights. Orient it away from **any** central edge chosen as in Theorem 2. For a vertex $`v`$ at depth $`h`$, with child messages $`f_l`$, let

```math
\delta_v=\log b_{1+2h}\!\left(\prod_l f_l\right)-\sum_l\log b_{1+2h}(f_l).
```

Writing the edge recursions as equalities adds $`\frac12\sum_v\delta_v`$ and the nonnegative logarithmic slack of (1) to the log of the product in (3). At a central edge that product already reaches the same-order path bound by (5). A deepest split has $`\delta_v\gt 0`$, as shown above, so some other split must have $`\delta_v\lt 0`$. There the child branches are not all isomorphic, and at least one child message increases between two increasing color weights. A leaf arm cannot supply that increase. At a two-child split the negative sign is precisely a strict negative covariance of the two endpoint products under $`\pi_{1+2h}`$.

The mixed local split can have strictly negative covariance without a hypothesis on its children. Take $`w=(2,1,1)`$ and a bare edge. Use child messages $`M_1=(2,3,3)`$ and $`A(M_1^2)=(18,17,17)`$, the latter from an adjacent vertex with two leaf children. Under the sorted endpoint law a heavy–light pair has probability $`4/5`$ and a light–light pair has probability $`1/5`$. The two products take values $`(6,9)`$ and $`(306,289)`$ respectively, so their covariance is $`-204/25`$. This refutes unrestricted use of (2). The general path-minimality question remains open. [Galvin et al., Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)
