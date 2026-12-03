# A two-color boundary neighborhood uniform in tree order and palette size

**English** · [简体中文](weighted-tree-colorings-two-color-boundary.zh-CN.md) · [Overview](weighted-tree-colorings.md)

Let a proper vertex coloring of a tree have weight equal to the product of its vertex-color weights, and write $`Z_T`$ for the sum of these weights. Let $`L`$ be the number of leaves of a nonpath tree. We give all formulas for trees of order at least four, which includes every nonpath.

**Theorem.** Given a finite $`K\ge1`$, there are $`c_K,\delta_K>0`$ such that, for any number $`q\ge3`$ of positive color weights

```math
 w_1=x,\qquad w_2=x^{-1},\qquad 1\le x\le K,\qquad
 \varepsilon=\sum_{i\ge3}w_i\in(0,\delta_K],
```

every nonpath tree of any order $`n`$ satisfies

**(1)**

```math
 \log (Z_T/Z_{P_n})\ge c_K L\varepsilon .
```

The constants are independent of the number and relative masses of the remaining colors.

**Corollary.** Take the absolute constant $`\delta=10^{-67}`$. For positive weights in decreasing order and every $`q\ge3`$, if $`\sum_{i\ge3}w_i\le\delta w_2`$, every nonpath tree has strictly larger partition function than the path of the same order. Indeed, normalize by $`\sqrt{w_1w_2}`$ and put $`x=\sqrt{w_1/w_2}`$. Use the theorem with $`K=2\cdot10^{10}`$ if $`x\le K`$. Here $`\varepsilon\le\delta/x\le\delta`$. If $`x>K`$, then $`w_1/\sum_{i\ge2}w_i\ge x^2/(1+\delta)>10^{20}`$, so the absolute dominant-color theorem applies. The final paragraph verifies the numerical choice. At the boundary $`\varepsilon=0`$ itself, the two bipartition sizes determine the value, and equality is possible for a nonpath. [Absolute dominant-color theorem](weighted-tree-colorings-dominant-color.md)

## 1. A parity calculation using the two large colors

Call the first two colors heavy and all others rare. Suppose a coloring has no two neighboring rare vertices. At each rare vertex temporarily assign a heavy label. The edges joining equal tentative labels will be called marked. A rare vertex of degree $`d`$ has two possible tentative labels, and their sets of incident marked edges are complementary in its set of $`d`$ edges. The pair consisting of the empty and the full set will always be represented by the empty set. This choice makes the vertex **neutral**. In any other complementary pair we can use one representative with coefficient one, or use representatives with coefficients whose sum is at most one. These choices make the vertex **active**. All choices at the rare vertices are independent once the actual heavy labels have been specified, because the rare vertices are pairwise nonadjacent. Thus the total coefficient of a coloring produced by any such restricted collection of representatives is at most one. Its sum over the actual rare colors at the isolated rare vertices is exactly $`\varepsilon`$ per vertex.

Conversely, prescribe a pairwise nonadjacent set $`R`$ of active vertices and a nonempty allowed set of marked edges at each $`v\in R`$. The edges in their union join equal tentative labels and every remaining edge joins opposite labels. Since the graph is a tree, exactly two tentative assignments realize these prescriptions. They are obtained from one another by interchanging the heavy labels. After making the active vertices rare, all other vertices can retain their tentative labels. Any additional pairwise nonadjacent set of vertices outside $`R\cup N(R)`$ can instead be made neutral rare vertices, because all their incident edges are unmarked. The resulting coloring is proper.

Write

```math
 G=\sqrt{(x+\varepsilon)(x^{-1}+\varepsilon)},\qquad
 r=\sqrt{(x+\varepsilon)/(x^{-1}+\varepsilon)},\qquad u=\varepsilon/G .
```

Assume $`\varepsilon\le1`$. Then $`1\le r\le K`$, $`1\le G\le K+1`$, and $`\varepsilon/(K+1)\le u\le\varepsilon`$. Let $`f_j=2`$ for even integers $`j`$ and $`f_j=r+r^{-1}`$ for odd integers $`j`$. In particular,

**(2)**

```math
 K^{-1}f_j\le f_{j+1}\le K f_j.
```

For a fixed pair of complementary tentative labelings outside $`k`$ active vertices, summing over unrestricted neutral choices replaces each remaining heavy weight $`w`$ by $`w+\varepsilon`$. The sum of the resulting two products is $`G^{n-k}(r^h+r^{-h})`$, where $`h`$ is the difference between the two label counts on the remaining vertices. Since $`h\equiv n-k\pmod2`$, this sum is at least $`G^{n-k}f_{n-k}`$. Actual restrictions on neutral vertices will be estimated explicitly below.

Define

```math
 E_n(t)=\sum_{k\ge0}\frac{t^k}{k!} f_{n-k},\quad t\ge0 .
```

Parity and (2) give $`K^{-1}\le(\log E_n)'(t)\le K`$. For site activities $`z_v\in[0,1]`$ one has

**(3)**

```math
 e^{-\sum_v z_v^2/2}E_n\Big(\sum_vz_v\Big)
 \le \sum_{S} f_{n-|S|}\prod_{v\in S}z_v
 \le E_n\Big(\sum_vz_v\Big).
```

Indeed, on the two parity coordinates let $`J`$ exchange the coordinates. The middle expression is obtained by applying $`\prod_v(I+z_vJ)`$ to $`f`$ and reading coordinate $`n\bmod 2`$. The two bounds follow from $`I+zJ\le e^{zJ}\le e^{z^2/2}(I+zJ)`$ entrywise, since $`e^{zJ}=\cosh z\,I+\sinh z\,J`$, $`\cosh z\le e^{z^2/2}`$, and $`\sinh z\le z\cosh z`$. All of these matrices have nonnegative entries.

## 2. Path upper bound

We first require that all rare vertices be isolated. At an internal rare vertex with two identically labeled neighbors choose the neutral representative. At one with differently labeled neighbors, the two ways to mark a single incident edge each receive coefficient $`1/2`$. A rare leaf uses its neutral representative. This accounts for each proper coloring with isolated rare vertices with coefficient exactly one.

Fix the active sites $`R`$ and their single-edge choices. Removing these sites from the ordered path leaves an alternating sequence of tentative labels. Consecutive surviving vertices were either already consecutive across an unmarked edge or had a single active vertex between them. In the latter case their labels differ because exactly one of the two intervening edges was marked. The two complementary assignments therefore give exactly $`G^{n-|R|} f_{n-|R|}`$ when all neutral choices are allowed without restrictions. Discarding the restrictions increases the sum. Each internal active site has two choices of total coefficient one. Allowing arbitrary subsets of the $`n-2`$ internal vertices in the resulting upper bound gives, by (3),

**(4)**

```math
 Z_{P_n}^{\mathrm{isolated}}/G^n\le E_n(u(n-2)).
```

To allow neighboring rare vertices, multiply each edge weight joining distinct rare colors by $`s\in[0,1]`$ and keep every other edge rule. Let $`M_j(i)`$ denote the length-$`j`$ continuation sum conditional on color $`i`$, excluding its weight. Uniformly in $`s,j`$,

**(5)**

```math
 M_j(1)\le M_j(2)\le x^2 M_j(1),\qquad
 M_j(i)\le(1+K^2)M_j(1)\quad(i\ge3).
```

For the first inequalities put $`U=\sum_{i\ge3} w_iM_j(i)`$. The next heavy terms are $`x^{-1}M_j(2)+U`$ and $`xM_j(1)+U`$. The stated interval is preserved, starting at one. Every rare next term is at most $`xM_j(1)+x^{-1}M_j(2)+U\le(1+x^2)M_{j+1}(1)`$. For a fixed edge with continuation vectors $`M_a,M_b`$ on its two sides, its contribution to the derivative of the partition function is at most $`(1+K^2)^2\varepsilon^2 M_a(1)M_b(2)`$. The full partition function is at least $`w_1w_2M_a(1)M_b(2)=M_a(1)M_b(2)`$. Integrate the logarithmic derivative over $`s`$ to obtain

**(6)**

```math
 \log (Z_{P_n}/G^n)\le \log E_n(u(n-2))+(1+K^2)^2(n-1)\varepsilon^2 .
```

## 3. A leaf surplus for every tree up to an error proportional to its order

Write $`d_v=\deg v`$ and $`b=|\{v:d_v\ge3\}|`$. At a low-degree active site we allow just one marked edge. A leaf has no such choice, an ordinary degree-two vertex uses coefficient $`1/2`$ for each singleton, and a vertex of degree at least three uses coefficient one for each singleton. In the last case distinct singletons are never complementary. The sum of the singleton coefficients at a vertex is

```math
 b_v=0\ (d_v=1),\qquad b_v=1\ (d_v=2),\qquad b_v=d_v\ (d_v\ge3).
```

The degree sum gives $`\sum_v b_v=n-2+b`$. At a high-degree active site we can use one representative from every complementary pair except the neutral pair. This gives

```math
 c_d=2^{d-1}-1
```

nonempty choices of coefficient one.

Fix a degree cutoff $`D\ge4`$ to be chosen shortly. Write $`H=\{v:d_v>D\}`$ and $`S=\sum_{v\in H}d_v`$. Restrict the two bipartition classes of $`T`$ to $`H`$ and choose the part $`I`$ with the larger degree sum. Then $`I`$ is independent and $`\sum_{v\in I} d_v\ge S/2`$. Put $`B=H\cup N(I)`$ and $`U=V(T)\setminus B`$. We have

**(7)**

```math
 |B|\le2S,\qquad W_B=\sum_{v\in B} b_v\le(1+D)S .
```

Indeed the low vertices of $`B`$ are neighbors of $`I`$, and there are at most $`\sum_I d_v`$ of these. If $`H`$ is empty all sets and sums involving high vertices are empty.

Choose any $`R_H\subseteq I`$ and an independent $`R_0\subseteq U`$. Their union is independent. Use all $`c_{d_v}`$ active choices on $`R_H`$ and all $`b_v`$ weighted singleton choices on $`R_0`$. Permit neutral vertices only outside $`B\cup R_0\cup N(R_0)`$, and require the neutral vertices to be independent. Starting from the unrestricted weight product on the vertices outside the active set, forcing a remaining vertex to retain its heavy label costs a factor at least $`(1+K\varepsilon)^{-1}\ge e^{-K\varepsilon}`$. This restriction is applied at most $`|B|+D|R_0|`$ times. No neutral vertex can now be adjacent to an active vertex.

Requiring independence among the neutral choices costs an additional factor at least $`\exp(-K^2(n-1)\varepsilon^2)`$. To see this, express choices relative to retaining the heavy label, giving activities at most $`K\varepsilon`$. Impose the at most $`n-1`$ forbidden adjacencies one at a time. For an edge $`vw`$, remove both vertices from any otherwise admissible selection containing both. This is injective into the admissible selections avoiding the forbidden pair, and the former weight is at most $`K^2\varepsilon^2`$ times the latter. Thus each imposed edge costs a factor at most $`1+K^2\varepsilon^2`$ in the upper-to-lower ratio.

Combining this bound with the parity calculation, the resulting lower bound for $`Z_T/G^n`$ is

**(8)**

```math
 e^{-K\varepsilon |B|-K^2n\varepsilon^2}
 \sum_{R_H\subseteq I}\ \sum_{R_0\subseteq U\ \mathrm{independent}}
 f_{n-|R_H|-|R_0|}
 \prod_{v\in R_H}(u c_{d_v})
 \prod_{v\in R_0} z_v ,
 \qquad z_v=u b_v e^{-KD\varepsilon}.
```

For each choice of $`R_0`$, summing over $`I`$ gives at least $`f_{n-|R_0|}\prod_{v\in I}(1+u c_{d_v}/K)`$ by (2). Removing two neighboring vertices from $`R_0`$ preserves the parity weight exactly. The same successive-edge argument now shows that the independent-set sum on $`U`$ is at least $`\exp(-D^2n\varepsilon^2)`$ times its unrestricted sum. Apply (3) to that sum. Here $`\sum_{U}z_v^2\le D^2 n\varepsilon^2`$ and $`\sum_{U}b_v\le\sum_v d_v<2n`$. With $`W_U=\sum_U b_v`$, replacing the argument $`u e^{-KD\varepsilon}W_U`$ by $`uW_U`$ in $`\log E_n`$ costs at most $`2K^2D n\varepsilon^2`$ by its derivative bound. We have proved

**(9)**

```math
 \log(Z_T/G^n)\ge \log E_n(u W_U)
 +\sum_{v\in I}\log(1+u c_{d_v}/K)
 -K\varepsilon |B|-C_{K,D}n\varepsilon^2
```

for a finite constant depending only on $`K,D`$.

Put $`\gamma=1/(K(K+1))`$ and $`A_D=4(K(D+3)+1)`$. Choose $`D`$ large enough that for every integer $`d>D`$,

**(10)**

```math
 \gamma(2^{d-1}-1)\ge A_D d\,2^{d/4}.
```

Such $`D`$ exists since $`A_D`$ grows only linearly in $`D`$. Require $`D\varepsilon\le1`$ and $`A_D\varepsilon\le(\log2)/4`$. Now $`e^{A_D\varepsilon d}-1\le A_D\varepsilon d\,2^{d/4}\le(u/K)c_d`$, so the sum over $`I`$ in (9) is at least $`A_D\varepsilon S/2`$. Since $`W_U=n-2+b-W_B`$, the two bounds on the derivative of $`\log E_n`$ yield

```math
 \log E_n(uW_U)-\log E_n(u(n-2))\ge u b/K-KuW_B.
```

Equations (6), (7), and (9) therefore give

```math
 \log(Z_T/Z_{P_n})
 \ge \gamma\varepsilon b+\varepsilon S-C'_{K,D}n\varepsilon^2 .
```

Indeed $`KuW_B+K\varepsilon |B|\le K(D+3)\varepsilon S`$. Finally $`L-2=\sum_{d_v\ge3}(d_v-2)\le Db+S`$, and $`L-2\ge L/3`$ for a nonpath. With constants depending only on $`K`$ this proves

**(11)**

```math
 \log(Z_T/Z_{P_n})\ge a_K L\varepsilon-C_K n\varepsilon^2,
 \qquad a_K=\gamma/(3D)>0 .
```

## 4. Uniformity in order

Let $`b_i=\sqrt{w_i}`$, $`H_{ij}=b_i b_j\mathbf1_{i\ne j}`$, $`\lambda`$ be its largest eigenvalue, and $`M=H/\lambda`$. In this section the matrix $`H`$ and the vector entries $`b_i`$ are separate from the degree notation in Section 3. The heavy two-by-two principal matrix has off-diagonal entries one, so $`1\le\lambda\le 2K+1`$. The representation $`H=bb^{\mathsf T}-\mathrm{diag}(w)`$ gives exactly one positive eigenvalue. Its most negative normalized eigenvalue $`h_*`$ lies in $`(-1,0)`$ by positivity of $`H^2`$.

Suppose $`\varepsilon<1/K`$. Every eigenvalue of $`M`$ other than $`1`$ and $`h_*`$ has modulus at most $`\eta=2\varepsilon`$. To see this, let $`-h`$ be a negative eigenvalue of the unnormalized $`H`$ other than its smallest. Eigenvalue interlacing for a positive rank-one update gives $`h\le 1/x`$. The endpoint $`h=1/x`$ cannot occur when $`x>1`$, because $`1/x`$ is a simple weight and $`b`$ has no zero coordinates. Indeed an eigenvector at a diagonal pole must be orthogonal to $`b`$ and supported on the coordinates of that weight. When $`x=1`$, the eigenspace at $`-1`$ consists of the difference of the two heavy coordinates and gives the smallest eigenvalue. Thus only $`\varepsilon<h<1/x`$ requires an estimate. The eigenvalue equation there gives

```math
 1\lt \frac{x}{x-h}+\frac{x^{-1}}{x^{-1}-h}-1
   =\sum_{i\ge3}\frac{w_i}{h-w_i}
   \le\frac{\varepsilon}{h-\varepsilon}.
```

It follows that $`h<2\varepsilon`$. Normalizing by $`\lambda\ge1`$ gives the claimed bound.

For $`d>8`$, choose $`p_d\in[0,1]`$ so that $`h_*^d=p_d h_*^7+(1-p_d)h_*^8`$. The matrix $`Q_d=p_dM^7+(1-p_d)M^8`$ agrees with $`M^d`$ on both extreme modes. For any other eigenvalue $`h`$, the absolute difference of the two scalar polynomials is at most $`2h^2\eta^5`$ when $`\eta<1`$. Therefore $`M^d-Q_d=MEM`$ with $`\|E\|\le2\eta^5`$. Since $`\|Me_i\|^2\le(2K+1)b_i^2`$,

**(12)**

```math
 |(M^d-Q_d)_{ij}|\le 2(2K+1)\eta^5 b_i b_j .
```

For each pair of endpoints other than two copies of the same heavy color, we can use the two different heavy colors in some order as the internal colors of a three-edge walk. They contribute $`w_1w_2=1`$ to $`(H^3)_{ij}/(b_i b_j)`$. For two copies of the same heavy color use the other heavy color and any rare color internally, giving at least $`\varepsilon/K`$. Thus $`H^3\ge(\varepsilon/K)bb^{\mathsf T}`$ entrywise. A Perron eigenvector is $`p_i=b_i/(\lambda+w_i)`$, as follows immediately from the rank-one formula for $`H`$. The inequalities $`b\ge\lambda p`$ and $`p\ge b/(\lambda+K)`$ give, for $`d\ge3`$,

**(13)**

```math
 (M^d)_{ij}\ge
 \frac{\varepsilon b_i b_j}{K\lambda^2(\lambda+K)} .
```

Combining (12) and (13) with $`\eta=2\varepsilon`$, the replacement of $`M^d`$ by $`Q_d`$ has relative entrywise error at most $`C_1\varepsilon^4`$, where $`C_1=64K(2K+1)^3(3K+1)`$. This is uniform for $`d>8`$ and all palettes.

Suppress the degree-two vertices of $`T`$. There are at most $`2L-3`$ remaining path segments of positive lengths $`d_j`$. The normalized value $`Z_T/\lambda^{n-1}`$ is the sum over colors at segment endpoints of the product of the entries of $`M^{d_j}`$, with factor $`\prod_v w_{i(v)}^{1-\deg(v)/2}`$ at the retained vertices. This follows from the square-root weight at each end of an edge. Cut the path $`P_n`$ into segments of the same list of lengths. Replace each $`M^{d_j}`$ for $`d_j>8`$ by $`Q_{d_j}`$ in both sums. By multilinearity the new sums are averages over the same independent choices of lengths seven and eight. For every realization the two graphs have the same new order $`n'\le1+8(2L-3)\le16L`$, and the tree retains all its leaves and branching vertices. By (11), decreasing $`\delta_K`$ if needed makes every new ratio at least $`\exp(a_K L\varepsilon/2)`$. The normalizing powers of $`\lambda`$ are identical within each realization, so the same inequality holds between the averages.

Put $`v=C_1\varepsilon^4\le1/2`$. Reversing all replacements decreases the lower bound on the log ratio by at most $`(2L-3)\log((1+v)/(1-v))\le6L v`$. Reduce $`\delta_K`$ further to make this at most $`a_K L\varepsilon/4`$. Equation (1) now holds with $`c_K=a_K/4`$.

For the corollary take $`K=2\cdot10^{10}`$, $`D=256`$ and $`\delta=10^{-67}`$. In (10) it suffices to check $`d=D+1`$, since $`(2^{d-1}-1)/(d\,2^{d/4})`$ increases for $`d\ge 2`$. At $`d=257`$ one may lower bound this ratio by $`2^{190}/257`$, which is greater than $`A_D/\gamma`$. In (11) take $`C_0=K^2+2D^2+2K^2D+(1+K^2)^2+1`$ as a common upper bound for $`C'_{K,D}`$. Direct substitution gives

```math
 a_K=\frac1{3DK(K+1)}>3\cdot10^{-24},\qquad
 C_0\lt 2\cdot10^{41},\qquad C_1\lt 5\cdot10^{54}.
```

In particular $`32C_0\delta\le a_K`$ and $`24C_1\delta^3\le a_K`$, which give the required error budgets for the shortened and original trees, respectively. The preliminary conditions $`D\delta\le1`$, $`A_D\delta\le(\log2)/4`$, $`\delta<1/K`$, $`2\delta<1`$ and $`C_1\delta^4\le1/2`$ also hold.
