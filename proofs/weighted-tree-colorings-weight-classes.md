# Distinct positive weights and exact ties in a bounded witness

**English** · [简体中文](weighted-tree-colorings-weight-classes.zh-CN.md) · [Overview](weighted-tree-colorings.md)

For a tree $`T`$, let $`Z_T(w)`$ be the sum, over proper colorings, of the products of the vertex-color weights. All actual colors have positive real weights. Fix $`q\ge3`$ unless varying the size of the palette is stated explicitly. Write $`n=|V(T)|`$, $`P_n`$ for the path and $`F_T=Z_T-Z_{P_n}`$. Unequal weights means that at least two *positive* weights differ.

**Theorem.** If $`F_T\lt 0`$ is possible, it is possible with $`n\le 10^{270}`$ and $`3\le q\lt 10^{292}`$. The same bounds hold for an unequal-weight nonpath with $`F_T\le0`$. If an exact unequal-weight tie is possible, a tree and a palette within these bounds give an exact tie. The bound on order alone can be attained while retaining the entire original palette in the negative and the nonpositive tests. Preserving exact equality can require a change of weights. The finite decision has not been evaluated. [Same-palette order proof](weighted-tree-colorings-same-palette-order.md) · [Unrestricted decision proof](weighted-tree-colorings-unrestricted-decision.md)

## Why the order bound also covers ties

Fix all labeled weights and choose the smallest nonpath witnessing the specified failure. The published uniform leaf bound gives fewer than $`L_0=10^{82}`$ leaves. Its weight-domain estimates allow us to set the sum of the remaining weights to one and write the largest as $`1\lt M\lt 10^{20}`$. [Published preliminary bounds](weighted-tree-colorings-finite-decision.md)

For a maximal path segment of $`d`$ edges, with $`e`$ edges outside it, the signed spectral expansion yields $`d\le e+1`$. Only eigenfunctions constant on each equal-weight class contribute. The restricted operator has a simple eigenvalue for every active mode, and the other eigenspaces have zero projection at both endpoints. The shortening inequality is a nonnegative sum of smaller comparisons. If $`d\ge e+2`$, all surviving segment lengths are positive, so every shortened tree is still a nonpath. For the nonpositive test at least one term is strictly positive by minimality. [Spectral proof of the segment bound](weighted-tree-colorings-same-palette-order.md)

Set $`D_0=10^{186}`$. The original proof bounds the relative entrywise error for replacement of any segment of at least $`D_0`$ edges by its Perron projection by $`\xi=10^{-166L_0}`$. Cutting two or more such segments gives a component with at least two marked endpoints, counting multiplicity. Its normalized weight exceeds one by $`\delta\gt 10^{-165L_0}`$ through a conditional variance at a vertex whose original degree differs from two. Each singly marked component can instead be tested by attaching a $`D_0`$-edge path. The resulting tree is smaller than the witness, including when it becomes a path. The total logarithmic cost of all cuts is at most $`12L_0\xi\lt \delta/2`$. Thus at most one segment can be this long. The $`2L_0-3`$ segment bound and $`d\le e+1`$ give order at most $`2+2(2L_0-4)(D_0-1)\lt 10^{270}`$. [Order proof with explicit constants](weighted-tree-colorings-same-palette-order.md)

## Counting actual colors by minimizing the polynomial difference

Now choose the least witness order over *all* finite palettes, separately for each comparison. Every smaller tree satisfies the weak inequality at every palette with at least three positive colors. For the strict test, equal positive weights give the same value on every tree.

Holding the witnessing tree and initial palette size fixed, normalize the total weight to one. For a negative witness minimize the polynomial $`F_T`$ on the closed simplex. Its negative minimum has at least three positive coordinates. A one-color palette gives zero for both trees; with two positive colors the path has the most balanced bipartition and is a minimizer. An all-equal positive support also gives zero. For an unequal tie, use a negative minimum if there is one, and otherwise retain the tie, itself a minimum. Discard zeros, let $`q'`$ be the remaining number of labels, and scale the residual weight sum to one. Each partial derivative at the minimizing palette has the same value $`c=nF_T/(M+1)\le0`$ by stationarity on the positive face and homogeneity. Equal-weight coordinates remain separate variables.

Write $`z_j=Z_{P_j}`$, $`z_0=1`$, $`A_v=Z_{T-v}`$, $`B_u=Z_{P_n-u}`$, and $`G=\sum_v A_v-\sum_u B_u`$. If $`C`$ is a component of $`T-v`$, let $`r_C(i)`$ be the probability that its unique neighbor of $`v`$ has color $`i`$ under the coloring distribution on $`C`$. Differentiation with respect to a single label gives

```math
\partial_{w_i}Z_T=\sum_v A_v\prod_{C\subset T-v}(1-r_C(i)).
```

Here the product ranges over the components. For every $`v`$, summing $`1-\prod_C(1-r_C(i))`$ over actual labels gives at most $`\deg_T(v)`$ by the union bound. Subtract the path derivative, sum over all $`q'`$ labels and use $`q'c\le0`$. With $`\Delta`$ the largest degree this gives $`q'G\le\Delta\sum_v A_v`$.

Put $`D(T)=\sum_v\prod_{C\subset T-v}z_{|C|}`$. Least order gives $`G\ge D(T)-D(P_n)`$. The three-arm deletion identity gives a positive term $`\sum_i w_i^3 M_{a-1}(i)M_{b-1}(i)M_{c-1}(i)`$ at each pendant-arm merge, plus a nonnegative remainder. Here $`a+b+c=n-1`$ and $`M_j(i)`$ is the contribution from a $`j`$-edge path excluding its fixed starting vertex. Let $`\lambda`$ be the Perron root of $`A_{ij}=w_j{\bf1}_{i\ne j}`$. The vector $`p_i=1/(\lambda+w_i)`$ satisfies $`\sum w_i p_i=1`$ and $`\lambda p\le{\bf1}\le(\lambda+M)p`$. Each of the $`L-2`$ merges contributes at least $`\lambda^{n-1}(M/(\lambda+M))^3`$ from the largest color alone. Meanwhile $`\sum_uB_u\le n\lambda^{n-1}(1+M/\lambda)^2`$. Consequently

```math
q'\le\Delta+\frac{\Delta n}{L-2}(1+\lambda/M)^3(1+M/\lambda)^2
\le n[1+24(1+10^{10})^2]\lt 10^{292}.
```

The last inequalities use $`\Delta\le L`$, $`L\ge3`$, $`\sqrt M\le\lambda\lt M`$ and $`n\le10^{270}`$. This argument both counts repeated labels and includes a minimum with $`F_T=0`$. [Deletion identity and color-count proof](weighted-tree-colorings-unrestricted-decision.md)

## Fewer real variables and exact ties

In the finite decision it suffices, at order $`n`$, to allow

```math
k=\max\{2,\lfloor (n-1)/2\rfloor\}
```

distinct positive values. Their positive integer multiplicities still count toward $`q'`$. Here is a proof on each tree, including preservation of positive support of size at least three and unequal weights. It uses the coefficient perturbation behind the half-degree principle and the balanced-edge coefficient for a tree of even order. [Riener, *On the degree and half degree principle for symmetric polynomials*](https://arxiv.org/abs/1001.4464)

Write $`e_j`$ for the elementary symmetric functions of a fixed list of $`q'`$ nonnegative coordinates and $`p_j=\sum_i w_i^j`$. If $`q'\le k`$ nothing is needed. Fix $`e_1,\ldots,e_k`$ at their witness values. The set is compact. Support of size at least three and inequality of the positive weights are detected by $`e_3\gt 0`$ and

```math
p_1p_3-p_2^2=\sum_{i\lt j}w_iw_j(w_i-w_j)^2\gt 0,
```

respectively. For fixed $`e_1,e_2`$ the left hand side is a constant plus $`3p_1 e_3`$, by Newton's identities.

The symmetric polynomial $`F_T`$ has weighted degree $`n`$ in the $`e_j`$, giving $`e_j`$ degree $`j`$. At odd order it is affine in the unfixed coefficients. For $`n=2m`$, if $`k=m-1`$, the only possible nonaffine term is a multiple of $`e_m^2`$. Its coefficient is $`m^2(b_T-1)\le0`$, where $`b_T`$ counts edges cutting $`T`$ into two parts of size $`m`$. There is at most one such edge: two distinct cuts would give two disjoint outer pieces of size $`m`$ and a nonempty piece between them. The path has exactly one. To see the coefficient, expand $`Z_T=\sum_{A\subseteq E(T)}(-1)^{|A|}\prod_{C}p_{|C|}`$, where $`C`$ runs over the components of $`(V,A)`$. On formally setting all $`e_j`$ except $`e_m`$ to zero, only $`p_{2m}`$ and $`p_m^2`$ can contribute. The former cancels between the two trees. The coefficient of the latter in their difference is $`b_T-1`$, and $`p_m=(-1)^{m-1}m e_m`$ under this specialization. Coefficients may be computed first with at least $`n`$ variables and then specialized by $`e_j=0`$ for $`j\gt q'`$. Thus on any coefficient line respecting the fixed entries $`F_T`$ is concave. The same assertion follows from affinity when $`k\ge m`$.

Minimize $`F_T`$ on that compact set. Among minimizers first maximize $`e_3`$, then maximize $`\sum_{j\gt k} e_j^2`$. If the minimum is negative, any minimizer must have at least three positive colors with unequal weights. If the minimum is zero, the original tie is itself a minimizer, so the chosen $`e_3`$ is at least its original value. Both strict conditions persist. If the chosen list has $`s\gt k`$ distinct positive entries, write its root polynomial as $`H(t)U(t)`$, where $`U(t)`$ has each distinct positive root once and $`H(t)`$ has the zero roots and remaining multiplicities. For small $`\epsilon\gt 0`$, $`H(U+\epsilon)`$ and $`H(U-\epsilon)`$ still have only nonnegative real roots. Indeed the simple roots of $`U`$ remain real and positive under either small constant perturbation. Both monic polynomials have the same first $`k`$ coefficients as the original because $`\deg H=q'-s`$. Their coefficient vectors are distinct and have the original vector as midpoint. Concavity and minimality force both endpoints to be minimizers. Affinity of $`e_3`$ on the line gives both the same maximal $`e_3`$. Strict convexity of the sum of squares now contradicts its maximality.

A negative comparison stays negative. A nonpositive comparison stays nonpositive on a nonpath with unequal positive weights. To preserve an exact tie when the new comparison is negative, keep the maximal-weight group fixed and interpolate all other positive weights linearly to their common mean. The group of maximal weights remains strictly heavier, no label disappears, and equal weights move together. At the endpoint there are two distinct weight values among at least three actual colors. The two-weight theorem makes $`F_T\gt 0`$ there. Continuity gives a genuine unequal-weight tie on the same reduced tree with at most $`k`$ distinct positive values. [Two-weight theorem](weighted-tree-colorings-two-levels.md)

One may now enumerate the bounded orders, tree shapes and integer multiplicity lists and apply real quantifier elimination to the distinct weights. The numerical bounds are sufficient for termination and exceed the reach of direct enumeration.
