# The endpoint color distribution majorizes every interior distribution on a path

**English** · [简体中文](weighted-tree-colorings-marked-paths.zh-CN.md) · [Diameter theorems and proofs](weighted-tree-colorings-diameter.md) · [M005 overview](weighted-tree-colorings.md)

Give $`q\ge3`$ colors positive real weights $`w_i`$, allowing ties. Write $`P_n`$ for the path on $`n`$ vertices and $`Z_T(w)`$ for the sum of the vertex-weight products over proper colorings of $`T`$. On a path of $`d\ge1`$ edges, sample a proper coloring with probability proportional to its vertex-weight product. Write $`p^{(a)}`$ for the color distribution at the vertex at distance $`a`$ from the first endpoint, $`0\le a\le d`$.

**Theorem.** For every $`a`$, $`p^{(0)}`$ majorizes $`p^{(a)}`$. Thus for each $`1\le k\lt q`$, the sum of the $`k`$ largest color probabilities at the endpoint is at least the sum of the $`k`$ largest at the marked vertex. If the weights are unequal and $`0\lt a\lt d`$, every one of these inequalities is strict. There is no parity condition on the two distances.

As a consequence, take any tree whose path comparison holds at every positive palette. Replace each vertex by a copy of one fixed path of positive length, using the same mark in every copy to join the backbone edges. The resulting tree satisfies the path comparison at every positive palette. The path length and mark can change from one round to the next.

## Proof of majorization

Set $`A_{ij}=w_j\mathbf1_{i\ne j}`$, $`M_l=A^l\mathbf1`$, and $`b=d-a`$. The unnormalized endpoint and mark distributions are

**(1)**

```math
 s_i=w_iM_d(i),\qquad t_i=w_i M_a(i)M_b(i),\qquad
 \sum_i s_i=\sum_i t_i=Z_{P_{d+1}}(w).
```

We may take $`a,b\ge1`$, since the cases of an endpoint mark follow by reflection. For $`w_i=x\gt w_j=y`$, the simultaneous induction based on

```math
 (Af)_j-(Af)_i=x f_i-y f_j,\qquad
 x(Af)_i-y(Af)_j=(x-y)\sum_{k\ne i,j}w_kf_k+xy(f_j-f_i)
```

shows that $`M_l`$ strictly decreases across unequal weights for $`l\ge1`$ and $`w_iM_l(i)`$ strictly increases there for $`l\ge0`$. In particular $`s`$ has the original weight order. Two refinements will be used. Computing the $`i,j`$ entry of $`A^{l+1}`$ using both $`A^l A`$ and $`A A^l`$, together with $`w_i(A^l)_{ij}=w_j(A^l)_{ji}`$, gives

```math
 M_l(i)-(A^l)_{ij}=(A^{l+1})_{ij}/y=M_l(j)-(A^l)_{ji}.
```

Consequently

**(2)**

```math
 M_l(j)-M_l(i)=(x-y)(A^l)_{ij}/y,\qquad
 s_i-s_j=(x-y)(A^{d+1})_{ij}/y.
```

Furthermore, if a third color has weight at least $`x`$, then $`M_l(i)/M_l(j)\gt \sqrt{y/x}`$ for every $`l\ge1`$. Indeed put $`f=M_{l-1}`$ and $`C=\sum_{k\ne i,j}w_k f_k`$. Weighted monotonicity of $`f`$ gives $`C\ge x f_i`$, while $`f_j\ge f_i`$. Hence

```math
 \frac{M_l(i)}{M_l(j)}=\frac{C+yf_j}{C+xf_i}
 \ge\frac{x+y}{2x}\gt \sqrt{y/x}.
```

Multiplying the bounds for $`l=a,b`$ shows that $`t_i\gt t_j`$ for every such pair. Thus the original order is retained among all colors except possibly the unique maximum-weight color. If the maximum is repeated, the entire order is retained. All ties in the original weights persist by color permutation symmetry.

For any set of color indices $`S`$ write $`t(S)=\sum_{i\in S}t_i`$, and similarly for $`s`$. Applying reversibility to (1) gives the exact flux through the cut of colors,

**(3)**

```math
 t(S)-s(S)=\sum_{i\in S,\ j\notin S}w_i(A^a)_{ij}(M_b(i)-M_b(j)).
```

For a set of the $`k`$ largest original weights, every summand is nonpositive. If $`0\lt k\lt q`$ and the weights are unequal, at least one crossing pair has unequal weights, and its summand is strictly negative. Every off-diagonal entry of $`A^a`$ is positive for $`a\ge1`$, since $`q\ge3`$.

Choose $`S`$ to consist of the $`k`$ largest mark masses $`t_i`$, breaking ties consistently with the original weights. When $`S`$ contains a largest original weight it may be chosen as the usual top-$`k`$ set, by the order above. This proves the required comparison in that case. Otherwise let $`*`$ be the unique largest original color, with weight $`X`$. The set $`S`$ comprises the $`k`$ largest of the other colors. Take $`y=w_h`$ smallest in $`S`$. In (3), only pairs whose outside color is $`*`$ can contribute positively. By (2), detailed balance and $`w_j\ge y`$ for $`j\in S`$,

**(4)**

```math
\begin{aligned}
 t(S)-s(S)
 &\le\sum_{j\in S} (X-w_j)(A^a)_{*j}(A^b)_{j*}\\[0pt]
 &\le (X-y)(A^d)_{**}\\[0pt]
 &\lt (X-y)(A^{d+1})_{*h}/y=s_*-s_h .
\end{aligned}
```

Indeed $`(A^{d+1})_{*h}/y=\sum_{k\ne h}(A^d)_{*k}`$ includes the term $`k=*`$ and a positive term from a third color because $`d\ge2`$ and $`A^d`$ is positive. The set $`(S\setminus\{h\})\cup\{*\}`$ comprises $`k`$ largest endpoint masses. This finishes the proof of strict majorization. At equal weights all the distributions in (1) are uniform.

## Marked blocks of every length

For a tree $`H`$ of order $`m`$, replace its vertices by disjoint copies of this same marked path $`B`$, connecting their marks by the edges of $`H`$. This joins disjoint trees along the edges of a tree and gives $`m(d+1)`$ vertices. The resulting tree is denoted $`H[B]`$, and summing out block vertices gives $`Z_{H[B]}(w)=Z_H(t)`$. Let $`B_0`$ denote the same path marked at an endpoint. For every path backbone,

**(5)**

```math
 Z_{P_m[B]}(w)= Z_{P_m}(t)\ge Z_{P_m}(s)=Z_{P_m[B_0]}(w)
 \ge Z_{P_{m(d+1)}}(w).
```

For completeness, the path coloring polynomial is Schur-concave in its palette on every fixed-sum simplex. Let $`e_j`$ be the elementary symmetric polynomial of degree $`j`$ in $`z_1,\ldots,z_q`$, with $`e_0=1`$, and set $`Z_{P_0}=1`$. Counting words with no equal neighboring symbols by their first color gives the formal identity

**(6)**

```math
 \sum_{m\ge0} Z_{P_m}(z)u^m
 =\frac1{1-\sum_i z_i u/(1+z_i u)}
 =\frac{\sum_{j=0}^q e_j u^j}{1-\sum_{j=2}^q(j-1)e_j u^j}.
```

In the first equality the series $`F_i`$ of nonempty words starting in color $`i`$ solves $`F_i=z_iu(F-F_i)`$, where $`F=1+\sum_iF_i`$. Every coefficient on the right is a polynomial in the $`e_j`$ with nonnegative coefficients. To verify Schur concavity of each $`e_j`$, hold all other coordinates and $`x+y`$ fixed. Its dependence on $`x,y`$ then has the form $`C_0+(x+y)C_1+xy C_2`$ with $`C_2\ge0`$. Averaging the two coordinates increases their product, and such averaging operations characterize majorization. Strict majorization gives $`e_2(t)\gt e_2(s)`$, by $`2e_2=(\sum z_i)^2-\sum z_i^2`$ and strict convexity of the square. For each $`m\ge2`$, (6) contains $`e_2^{\lfloor m/2\rfloor}`$, multiplied by $`e_1`$ for odd $`m`$, with positive coefficient. This proves the first inequality in (5), strictly for unequal weights and an interior mark when $`m\ge2`$. The last inequality is the already established endpoint-marked path-backbone comparison, strict for unequal weights when $`m\ge3`$ and $`d\ge1`$. [Path-backbone proof by moving one edge per block](weighted-tree-colorings-pendant-paths.md)

## Tree backbones and repeated substitution

Suppose $`H`$ satisfies $`Z_H(t)\ge Z_{P_m}(t)`$ at the effective palette $`t`$ in (1). Summing out each block and applying (5) gives

**(7)**

```math
 Z_{H[B]}(w)=Z_H(t)\ge Z_{P_m}(t)\ge Z_{P_{m(d+1)}}(w).
```

At unequal original weights this is strict whenever $`H[B]`$ is a nonpath. For $`m\ge3`$, the last step in (5) is strict. For $`m=2`$ an interior mark gives strictness in the first step of (5), and an endpoint mark gives a path. For $`m=1`$ the tree is $`B`$. Equal original weights $`w_i=c`$ give $`q(q-1)^{n-1}c^n`$ for every tree on $`n`$ vertices.

**Closure at all palettes.** Fix $`q\ge3`$. If a tree $`H`$ satisfies the weak path comparison at every positive $`q`$-color palette, then (7) proves the comparison for $`H[B]`$ at every such palette, strictly at unequal weights for every resulting nonpath. Iteration allows any finite sequence of path blocks. At each step the same path and mark are used for every vertex of the current tree. Both may change at the next step. This applies, for example, when the initial tree has diameter at most four or has even order and diameter five. [Diameter theorems](weighted-tree-colorings-diameter.md)

**Least-order witnesses.** Minimize the order of a failing tree over all positive palettes, with $`q\ge3`$ either fixed or unrestricted. Failure of the weak comparison means $`Z_T\lt Z_{P_n}`$. Failure of the strict comparison means $`Z_T\le Z_{P_n}`$ for an unequal-weight nonpath. In either case a least-order witness cannot have shape $`H[B]`$ for any path block of $`d\ge1`$ edges. Its smaller backbone satisfies the weak comparison at the effective palette $`t`$. This also holds when $`t`$ is constant, because all trees of the same order then agree. At one fixed original palette $`w`$, applying (7) requires the backbone comparison at $`t`$, which can differ from $`w`$.

**Central marks on an odd number of edges.** If $`d=2a+1`$ and the mark is either vertex of the middle edge, its reflection through that edge has the same color distribution. For any color $`i`$, the event that the left central vertex has color $`i`$ is disjoint from the event that the right central vertex has that color. Alternating two of the other colors gives positive mass to their complement. Hence

```math
 2t_i\lt Z_B(w)=\sum_j t_j \qquad(1\le i\le q).
```

Writing $`T_{\max}=\max_i t_i`$, this implies $`\sum_i t_i/(T_{\max}+t_i)\ge\sum_i t_i/(2T_{\max})\gt 1`$. The all-tree Perron theorem now gives the backbone inequality at $`t`$ for every tree $`H`$, so (7) applies at every original palette. [All-tree Perron criterion](weighted-tree-colorings-perron.md)
