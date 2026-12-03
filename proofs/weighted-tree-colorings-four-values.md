# Two branching vertices with at most four color-weight values

**English** · [简体中文](weighted-tree-colorings-four-values.zh-CN.md)

Let $`q\ge3`$ and give color $`i`$ positive weight $`w_i`$. A proper coloring assigns different colors to adjacent vertices. Write $`Z_T(w)`$ for the sum over proper colorings of $`\prod_{v\in V(T)}w_{\sigma(v)}`$, and let $`P_n`$ denote the path on $`n`$ vertices.

**Theorem.** Suppose the $`q`$ colors have at most four distinct weight values. Let $`T`$ have exactly two vertices of degree at least three. If their degrees are $`(3,D)`$ for any $`D\ge3`$, or $`(4,4)`$, then $`Z_T(w)\ge Z_{P_n}(w)`$, where $`n=|V(T)|`$. Every arm length and the distance between the branching vertices can be arbitrary positive integers. Each distinct weight may be assigned to any number of colors.

The inequality is strict if the weights are unequal. If all weights equal $`c`$, every $`n`$-vertex tree has value $`c^nq(q-1)^{n-1}`$, since a root has $`q`$ color choices and each other vertex has $`q-1`$ choices given its parent's color.

For positive integer weights this is a case of path minimization for complete multipartite target graphs, with part sizes $`w_i`$. [Galvin, Marmorino, McMillon, Nir and Redlich, Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)

## 1. Path messages and arm joining

The two branching vertices are the centers. Their connector is the path joining them. An external arm is a path from a center to a leaf, disjoint from the connector apart from its center. Lengths count edges. Set

```math
A_{ij}=w_j\mathbf 1_{\{i\ne j\}},\qquad
M_\ell=A^\ell\mathbf 1,\qquad
\langle f,g\rangle_w=\sum_i w_if_ig_i .
```

Thus $`M_\ell(i)`$ is the contribution of an $`\ell`$-edge path starting in color $`i`$, excluding the weight of its start. Products of messages are entrywise. Detailed balance gives $`w_i(A^\ell)_{ij}=w_j(A^\ell)_{ji}`$. When $`w_i>w_j`$, the path messages satisfy $`M_\ell(i)<M_\ell(j)`$ for $`\ell\ge1`$ and $`w_iM_\ell(i)>w_jM_\ell(j)`$ for $`\ell\ge0`$. Both inequalities follow by induction from

```math
\begin{aligned}
M_{\ell+1}(i)-M_{\ell+1}(j)&=w_jM_\ell(j)-w_iM_\ell(i),\\[0pt]
w_iM_{\ell+1}(i)-w_jM_{\ell+1}(j)
&=(w_i-w_j)\sum_{h\ne i,j}w_hM_\ell(h)
+w_iw_j\bigl(M_\ell(j)-M_\ell(i)\bigr).
\end{aligned}
```

The sum in the second line is positive since $`q\ge3`$. Colors of equal weight have equal messages by relabeling. The entries of $`A^2`$ are all positive, so $`(A^\ell)_{ij}>0`$ for every $`\ell\ge1`$ and $`i\ne j`$.

Joining arms of lengths $`a,b`$ consists of deleting the edge from their center to the first vertex of the $`b`$-arm and connecting that vertex to the tip of the $`a`$-arm. The detached component is reconnected by one edge, giving a tree on the same vertices with one arm of length $`a+b`$ in place of the two. If $`J`$ is the remaining factor at the center, detailed balance gives

**(1)**

```math
\langle M_a M_b-M_{a+b},J\rangle_w
=\frac12\sum_{i,j}w_i(A^a)_{ij}(J_i-J_j)(M_b(i)-M_b(j)).
```

Indeed, $`M_a`$ gives the row sums of $`A^a`$ and $`M_{a+b}=A^aM_b`$. Expand the left side, interchange the two colors and average. If $`J`$ is nonincreasing in the color weight, joining the arms weakly decreases $`Z`$. It strictly decreases $`Z`$ at unequal weights when $`J`$ is strictly decreasing across unequal weights. For a tree with a single branching vertex, at least one other arm remains when a pair is joined. Its message gives the strict order in (1), and successive joins give the path.

For $`x=w_i>y=w_j`$ and any positive vector $`J`$, set $`S=\sum_{h\ne i,j}w_hJ_h`$. Two steps give

**(2)**

```math
(A^2J)_i-(A^2J)_j=xy(J_i-J_j)-(x-y)S,\qquad
(A^2J)_j\ge xyJ_j .
```

The first formula follows by applying $`A`$ twice, and the second keeps the walk $`j,i,j`$. Therefore $`A^2`$ preserves the nonincreasing order in the weights and gives strict inequality across unequal weights. If the connector length is even, the other end contributes $`A^dG`$ with $`G`$ the product of its arm messages. This makes the test factor in (1) strictly decreasing across unequal weights. Successive joins at one end reduce the tree to one branching vertex.

## 2. Odd connectors and matching arm lengths

For a positive vector $`H`$, write $`r_H=H_i/H_j`$ at a fixed pair $`x=w_i>y=w_j`$. For odd $`d\ge1`$,

**(3)**

```math
r_{A^dH}\le\max\left(1,\frac{y}{x r_H}\right).
```

At $`d=1`$ the ratio is $`(S+yH_j)/(S+xH_i)`$, where $`S=\sum_{h\ne i,j}w_hH_h`$. For any $`b\ge1`$, if $`J_i/J_j\le b`$, then (2) gives $`(A^2J)_i-(A^2J)_j\le(b-1)xyJ_j\le(b-1)(A^2J)_j`$. This propagates the bound in (3) from $`d`$ to $`d+2`$. In particular, for any positive $`L`$,

**(4)**

```math
r_{L A^d(LH)}\le\max\left(r_L,\frac{y}{x r_H}\right).
```

### Two unmatched arms at each of two equal-count centers

We first record an inequality for a pair of arms. For $`U=M_a M_b`$ and $`P=M_{a+b}`$,

**(5)**

```math
x(U_i+P_i)>y(U_j+P_j).
```

For $`\ell\ge0`$ put $`K_\ell=(A^{\ell+1})_{ij}/y`$. The two products $`A^\ell A=AA^\ell`$ and detailed balance give $`K_\ell=M_\ell(i)-(A^\ell)_{ij}=M_\ell(j)-(A^\ell)_{ji}`$. Thus $`xM_\ell(i)-yM_\ell(j)=(x-y)K_\ell`$. For $`\ell\ge1`$ we also have $`M_\ell(i)=K_\ell+yK_{\ell-1}`$ and $`M_\ell(j)=K_\ell+xK_{\ell-1}`$. Substituting gives

```math
\frac{x(U_i+P_i)-y(U_j+P_j)}{x-y}
=K_aK_b-xyK_{a-1}K_{b-1}+K_{a+b}.
```

Keeping the two intermediate colors $`j,i`$ in the matrix product $`A^aAA^b`$ gives $`K_{a+b}\ge xyK_{a-1}K_{b-1}`$. The resulting lower bound $`K_aK_b`$ is positive.

Suppose each center has $`k\ge2`$ arms and at least $`k-2`$ arm lengths match, counted with multiplicity. Retain $`k-2`$ pairs of matching arms. Write $`L`$ for the product of the retained messages at either end, with $`L=\mathbf 1`$ when $`k=2`$. Write $`U=M_aM_b`$, $`P=M_{a+b}`$ at one end for the remaining pair and its join, and write $`V=M_cM_e`$, $`Q=M_{c+e}`$ at the other. Join both pairs, using the same operation independently at both ends. The old value is $`\langle LU,A^d(LV)\rangle_w`$, and the new value uses $`P,Q`$ instead of $`U,V`$. By self-adjointness their difference is

**(6)**

```math
\frac12\bigl(
\langle U-P,L A^d(L(V+Q))\rangle_w+
\langle V-Q,L A^d(L(U+P))\rangle_w\bigr).
```

By (5), both $`H=U+P`$ and $`H=V+Q`$ satisfy $`r_H>y/x`$. If $`k>2`$, $`r_L<1`$ and (4) makes both test vectors strictly decreasing across unequal weights. If $`k=2`$, the test vector is $`A^dH`$. In that case $`(AH)_i-(AH)_j=yH_j-xH_i<0`$, and (2) preserves strictness for an odd connector. Hence each term of (6) is a positive joining difference at unequal weights by (1).

When $`k=2`$, both joins give a path. For $`k>2`$, the new tree has $`k-1`$ arms at each end and still has at least $`k-2`$ matches. Induction on $`k`$ gives the strict path comparison whenever the two arm counts equal $`k`$ and there are at least $`k-2`$ matches.

### Unequal arm counts and a weighted product test

Suppose the centers have $`m\ge k\ge2`$ arms. Retain $`h\le k-1`$ common arm lengths at both centers, with $`L`$ their message product and $`H`$ the product of the other messages at the $`k`$-arm center. Assume $`w_iH_i`$ is nondecreasing in $`w_i`$. Then $`r_H\ge y/x`$ and (4) shows that $`L A^d(LH)`$ is nonincreasing in $`w_i`$. When joining two unretained arms at the $`m`$-arm center, this factor times the other unretained arm messages is the test vector in (1). Thus those joins weakly decrease $`Z`$ and can continue until the $`m`$-arm end has $`h+1`$ arms.

In particular, when $`h=k-1`$, $`H`$ consists of a single arm message, which always has the required weighted order. This gives the path comparison whenever the two ends share at least $`k-1`$ lengths, because the resulting counts are equal. For general $`h\ge1`$, the two counts after joining are $`h+1`$ and $`k`$, and there are at least $`h`$ matches. The preceding $`k-1`$ overlap argument, with smaller arm count $`h+1`$, applies to this tree. If $`h=0`$, joining leaves one branching vertex with the opposite center still of degree at least three. The terminal tree in each case is a nonpath, so its strict comparison with the path also proves strictness for the original tree.

An explicit test is available when $`H=M_2^p`$ for $`1\le p\le3`$. Set $`R=\sum_{h\ne i,j}w_h`$ and $`C=xy+2\sum_{u<v,\,u,v\notin\{i,j\}}w_uw_v>0`$. Direct expansion gives

```math
M_2(i)=C+(x+2y)R,\qquad M_2(j)=C+(2x+y)R.
```

With $`t=(y/x)^{1/3}<1`$,

```math
r_{M_2}>\frac{x+2y}{2x+y}>t,\qquad
\frac{1+2t^3}{2+t^3}-t=\frac{(1-t)^3(1+t)}{2+t^3}.
```

Thus $`r_{M_2}^p>y/x`$ for $`1\le p\le3`$, which proves the weighted order.

### Equal counts with two possible arm lengths

Suppose both centers have $`k`$ arms. Pair their common lengths with multiplicity. If only two lengths occur overall, the two remainders are $`p`$ copies of a length $`a`$ at one end and $`p`$ copies of the other length $`b`$ at the other end. This includes $`p=0`$. If $`p\le1`$, the existing matches already suffice. Otherwise detach $`\lfloor p/2\rfloor`$ of the $`a`$-arms and the same number of the $`b`$-arms, and attach each detached arm to the opposite center. The bridge and the paired arms are retained, and the moves give a tree of the same order.

For endpoint colors $`i,j`$, set $`X=M_a(i)M_b(j)`$ and $`Y=M_a(j)M_b(i)`$. Apart from the symmetric bridge and common-arm factors, the sum over the two endpoint orientations is

```math
X^p+Y^p=2(XY)^{p/2}\cosh\left(\frac p2\log(X/Y)\right).
```

Exchanging $`h=\lfloor p/2\rfloor`$ arms in each direction changes the sum to $`X^{p-h}Y^h+X^hY^{p-h}`$. It replaces $`p`$ by $`p-2h`$ in the argument of the hyperbolic cosine and preserves the other factors. Since $`\cosh`$ increases with the absolute value of its argument, $`Z`$ weakly decreases. Diagonal endpoint terms agree. The new tree has at least $`k-p+2h\ge k-1`$ matches, giving the strict path comparison.

## 3. Shortening segments and reattaching an arm

Let the distinct weights be $`a_1,\ldots,a_s`$, with multiplicities $`m_1,\ldots,m_s`$. On vectors constant within each weight group, $`A`$ acts by the matrix

```math
B_{rt}=m_t a_t-\mathbf 1_{\{r=t\}}a_r.
```

The group multiplicities count all colors in the receiving group, and a fixed starting color excludes exactly one choice in its own group. All path messages and products used for the trees are constant in each group. The grouped weighted inner product assigns weight $`m_r a_r`$ to coordinate $`r`$.

Writing $`B=\mathbf 1v^{\mathsf T}-\mathrm{diag}(a_r)`$ with $`v_r=m_ra_r`$, the determinant formula for a rank-one update gives

**(7)**

```math
\begin{aligned}
\det(zI-B)
&=\prod_{r=1}^s(z+a_r)
\left(1-\sum_{r=1}^s\frac{m_ra_r}{z+a_r}\right)\\[0pt]
&=z^s-\sum_{j=1}^s c_j z^{s-j},\qquad
c_j=\sum_{\substack{J\subseteq\{1,\ldots,s\}\\ |J|=j}}
\left(\sum_{r\in J}m_r-1\right)\prod_{r\in J}a_r .
\end{aligned}
```

All $`c_j`$ are nonnegative and $`c_2>0`$ when $`s\ge2`$. Vary the length $`\ell`$ of one arm or the connector, holding the other lengths fixed. The difference $`\Delta_\ell`$ compares the resulting tree to the path of the same order. Both values are linear forms in $`B^\ell`$, since the order is $`n_0+\ell`$ for a fixed $`n_0`$, and the path transfer is $`B^{n_0-1}B^\ell`$. A segment of length zero identifies its endpoints. The identity matrix combines the two exterior factors at the resulting common color and counts the weight there once. Cayley–Hamilton therefore gives

**(8)**

```math
\Delta_\ell=\sum_{j=1}^s c_j\Delta_{\ell-j}\qquad(\ell\ge s).
```

If the connector has length $`d`$ and an arm at center $`v`$ also has length $`d`$, let $`z`$ be its tip. Detach an arm from the opposite center $`u`$ and attach its first vertex to $`z`$. The tree stays connected and acyclic on the same vertices. The tip $`z`$ becomes degree two, and $`u`$ loses one incident edge and still has degree at least two. The number of leaves decreases by one.

To compare the two values, fix the color $`c`$ at $`v`$ and first leave out the arms attached at $`u`$. The undecorated paths to $`u`$ and $`z`$ have length $`d`$, so their endpoint colors are independent with common law $`p_c(i)=(A^d)_{ci}/M_d(c)`$. Let $`F`$ be the product of the retained arm messages at $`u`$ and $`G`$ the message of the moved arm. The old endpoint contribution is proportional to $`\mathbb E_{p_c}[FG]`$ and the new one to $`\mathbb E_{p_c}[F]\mathbb E_{p_c}[G]`$, with the same positive factor. Their difference is proportional to the covariance. Both $`F`$ and $`G`$ are nonincreasing in the color weight, so this covariance is nonnegative. If the weights are unequal, a pair of unequal-weight colors is supported by at least one conditioning color $`c`$, since a third color exists and $`A^d`$ is positive off the diagonal. Both functions then decrease strictly across that pair, so the total decrease is strict.

## 4. Proof of the theorem

Equal weights have the common value stated above. For two distinct weights, the path comparison holds on all trees by the two-value theorem. [Two color-weight values](weighted-tree-colorings-two-levels.md)

Fix unequal weights taking $`s=3`$ or $`s=4`$ values. Suppose some tree in the stated degree families satisfies $`Z_T\le Z_{P_n}`$. Choose such a tree minimizing the pair (number of vertices, number of leaves) in lexicographic order. Paths and trees with one branching vertex already satisfy the claimed inequalities.

If a segment has length $`\ell\ge s`$, every term of (8) comes from a smaller order. A positive shortened length preserves both degrees. A zero-length arm reduces one degree by one, so with two branching vertices the resulting degrees remain in the theorem. A zero connector gives a single branching vertex. Hence every shorter difference is nonnegative. The $`c_2`$ term retains a positive length since $`\ell-2\ge1`$, and retains the two branching vertices, so its difference is positive by the minimal choice. Thus (8) contradicts the choice of $`T`$. All segments have length at most $`s-1`$.

An even connector is treated by (2). If an arm length equals the odd connector length, reattach an opposite arm to its tip. At the same order the result has fewer leaves and lies in one of the degree families or has only one branching vertex. The strict decrease contradicts minimality, even if the new arm length exceeds $`s-1`$. Thus the remaining possibilities are

```math
\begin{array}{c|c}
d & \text{possible arm lengths for }s=4\\ \hline
1 & 2,\ 3\\[0pt]
3 & 1,\ 2
\end{array}
```

For $`s=3`$ the remaining connector is $`d=1`$ and every arm has length two. With degrees $`(4,4)`$, both arm counts are three and at most two lengths occur, so the exchange argument of Section 2 gives the strict comparison. With degrees $`(3,D)`$, the smaller arm count is two. A common length suffices by the weighted-product argument of Section 2. If there is no common length, both ends use a single length, and those lengths differ. Write $`o=4-d`$ for the odd option. If the degree-three center has both arms of length two, use $`H=M_2^2`$ and $`h=0`$ in Section 2. If it has both arms of length $`o`$, the other end has $`D-1\ge2`$ arms of length two. Both occurring lengths have multiplicity at least two across the ends, and their total length is $`2o+2(D-1)`$, which is even. The odd-connector theorem for repeated arm lengths gives strictness in this case. [Odd connectors with repeated arm lengths](weighted-tree-colorings-endpoint-association.md)

All possibilities contradict the chosen failure, proving the theorem.
