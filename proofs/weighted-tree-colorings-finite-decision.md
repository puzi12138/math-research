# A finite decision procedure for weighted tree colorings with a prescribed number of colors

**English** · [简体中文](weighted-tree-colorings-finite-decision.zh-CN.md) · [Overview](weighted-tree-colorings.md) · [The two-color boundary theorem](weighted-tree-colorings-two-color-boundary.md)

Give $`q\ge3`$ colors positive real weights $`w_1,\ldots,w_q`$. For a tree $`T`$, let $`Z_T`$ be the sum over its proper colorings of the products of the vertex-color weights. A tree of order $`n`$ witnesses failure of path minimality if $`Z_T<Z_{P_n}`$. It witnesses failure of strict path minimality if it is a nonpath, the color weights are unequal, and $`Z_T\le Z_{P_n}`$.

**Theorem.** Let $`L_0=10^{82}`$. Every tree witnessing either kind of failure has fewer than $`L_0`$ leaves. Fix a weight vector and one kind of failure. If the vector has $`s`$ distinct weight values and admits a witness, a witness of smallest order has at most

```math
 N(s)=1+(s-1)(2L_0-3)
```

vertices. Consequently, given a positive integer $`q\ge3`$, there is a terminating algorithm that decides each of the following questions. Does the path minimize $`Z_T`$ for **every positive real $`q`$-tuple and every tree order**? Is the path the unique minimizer up to isomorphism for every such tuple with unequal weights and every tree order? The proof gives finite bounds for the algorithm. The resulting enumerations have not been carried out here.

In particular, every tree with at least $`10^{82}`$ leaves has strictly larger partition function than the path of the same order for every $`q\ge3`$ and every unequal positive weight vector. A tree of arbitrarily large order can still have few leaves, since subdividing edges preserves the leaf count.

## 1. The weights of any witness

Order the weights so that $`w_1\ge w_2\ge\cdots\ge w_q`$. Put $`X=w_1`$, $`S=\sum_{i=2}^q w_i`$, $`M=X/S`$, $`p_i=w_i/S`$ for $`i\ge2`$, and $`\rho=1-\sum_{i=2}^q p_i^2`$. Divide all weights by $`S`$ for the rest of the proof. This preserves comparisons between trees of the same order. Thus the weights are now $`(M,p_2,\ldots,p_q)`$ and $`\sum_{i\ge2}p_i=1`$. Let $`A_{ij}=w_j\mathbf1_{i\ne j}`$ for these normalized weights, and let $`\lambda`$ be its Perron eigenvalue.


The all-tree theorem for $`\lambda\ge M`$ gives $`\lambda<M`$ for a witness. Also $`M>1`$, since the smallest row sum of $`A`$ equals $`1`$, so $`\lambda\ge1`$. [The Perron weight condition](weighted-tree-colorings-perron.md)

The all-tree theorem for a dominant color gives $`M<10^{20}`$ for a witness. [The absolute dominant-color theorem](weighted-tree-colorings-dominant-color.md)

With $`\delta=10^{-67}`$, the two-color boundary theorem gives strict path minimality whenever $`\sum_{i\ge3}w_i\le\delta w_2`$, uniformly over the number of colors, the ratio of the first two weights, and tree order. Therefore a witness has $`1-p_2>\delta p_2`$. Since $`\sum_{i\ge2}p_i^2\le p_2`$, it follows that

**(1)**

```math
\rho\ge1-p_2>\frac{\delta}{1+\delta}.
```

The boundary theorem counts tentative assignments of the two largest colors at isolated vertices carrying another color, then compares long path segments with convex combinations of segments of lengths seven and eight. Its absolute constant also uses the dominant-color theorem. [The uniform boundary estimate](weighted-tree-colorings-two-color-boundary.md)

## 2. An absolute bound on the leaves of every witness

Write $`t=\sqrt M>1`$. The symmetric transfer matrix has entries $`\sqrt{w_iw_j}\mathbf1_{i\ne j}`$. Its entries coupling the first color to all other colors form a weighted star of spectral radius $`t`$. The remaining principal block is similar to a nonnegative matrix with all row sums at most one, so its symmetric operator norm is at most one. Entrywise monotonicity of the Perron root and the triangle inequality for the operator norm give

```math
 t\le\lambda\le t+1\le2t .
```

Put

```math
 a_i=\frac{w_i}{\lambda+w_i},\qquad D=1-\sum_i a_i^2,\qquad
 \pi_i=\frac{a_i(1-a_i)}{D},\qquad
 P_{ij}=\frac{a_j}{1-a_i}\mathbf1_{i\ne j},\qquad Y_i=1+\frac{w_i}{\lambda}.
```

The Perron equation gives $`\sum_i a_i=1`$. The transition matrix $`P`$ is reversible for $`\pi`$, since $`\pi_iP_{ij}=a_i a_j/D`$ for $`i\ne j`$. Define the stationary mean of the rowwise logarithmic Jensen gaps by

```math
 c=\sum_i\pi_i\bigl(\log(PY)_i-(P\log Y)_i\bigr).
```

For a tree with $`L`$ leaves, conditioning on its nonleaf colors yields

**(2)**

```math
 \log(Z_T/Z_{P_n})\ge Lc-2\log(1+t).
```

Indeed, choose a positive Perron vector $`u_i\propto1/Y_i`$ and put $`g_i=\log u_i-\mathbb E_\pi\log u`$. Sample a root color from $`\pi`$ and sample child colors from the rows of $`P`$, independently given their parent colors. Multiplying the transition probabilities shows that, at fixed order, $`Z_T`$ is a common positive factor times

```math
 \mathbb E_T\exp\!\left(\sum_{v\in V(T)}(\deg_T(v)-2)g(C_v)\right).
```

Condition on the nonleaf colors and integrate the leaves independently. Each nonleaf term in the resulting exponent has mean zero, and the row contribution from each leaf has mean $`\mathbb E_\pi \log(Pe^{-g})=c`$ by stationarity. Jensen's inequality therefore bounds the logarithm of the tree expectation below by $`Lc`$. On a path only the two endpoint factors $`e^{-g}`$ appear. Their product is at most $`(\max Y/\min Y)^2\le(1+t)^2`$, since $`M/\lambda\le t`$. This proves (2). [The tree-chain identity](weighted-tree-colorings-leaf-bound.md)

We claim that throughout the remaining weight region,

**(3)**

```math
 c\ge\frac{\rho}{1152\sqrt M}.
```

On the range of $`Y`$, the second derivative of $`-\log y`$ is at least $`1/Y_1^2`$. The Jensen gap in each row is therefore at least the row variance of $`Y`$ divided by $`2Y_1^2`$. In row $`i\ge2`$, keep only the terms of the variance pairing the first color with another color $`j\ge2`$, $`j\ne i`$. Substituting $`\pi_iP_{i1}P_{ij}`$ and using $`(1-a_i)^{-1}\ge1`$ gives

```math
 c\ge\frac{a_1}{2D}
 \sum_{\substack{i,j\ge2\\i\ne j}} a_i a_j
 \left(\frac{M-p_j}{M+\lambda}\right)^2 .
```

Average the two squared factors associated with $`(i,j)`$ and $`(j,i)`$. Since $`p_i+p_j\le1`$, their average is at least $`(M-1/2)^2/(M+\lambda)^2\ge1/16`$, using $`M\ge1`$ and $`\lambda<M`$. Now $`D\le1-a_1^2\le2(1-a_1)`$, $`a_1/(1-a_1)=M/\lambda`$, and $`a_i\ge p_i/(\lambda+1)`$ for $`i\ge2`$. Because $`\sum_{i\ne j,\ i,j\ge2}p_i p_j=\rho`$, we conclude

```math
 c\ge\frac{M\rho}{64\lambda(\lambda+1)^2}\ge\frac{\rho}{1152t}.
```

The last inequality uses $`\lambda\le2t`$ and $`\lambda+1\le3t`$. For a witness the right-hand side of (2) is at most zero, so (1) and (3) give

```math
 L\le\frac{2304\sqrt M\log(1+\sqrt M)}{\rho}
 \lt 2304\cdot10^{10}\cdot24\cdot(10^{67}+1)\lt 10^{82}.
```

This holds for every witness, before choosing one of minimum order or grouping equal weights.

## 3. Shortening path segments and deciding the universal statements

Fix the weights and choose a witness of minimum order for the specified kind of failure. Group the colors into $`s`$ sets of equal weight, with values $`b_i`$ and multiplicities $`m_i`$. On vectors constant on each group, the transfer matrix is $`B_{ij}=m_jb_j-\mathbf1_{i=j}b_i`$. Its characteristic polynomial is

```math
 \det(zI-B)=z^s-\sum_{j=1}^s c_j z^{s-j},\qquad
 c_j=\sum_{|J|=j}\left(\sum_{i\in J}m_i-1\right)\prod_{i\in J}b_i .
```

Indeed, the principal minor indexed by $`J`$ is a rank-one update of $`-\mathrm{diag}(b_i)_{i\in J}`$. The determinant lemma gives $`(-1)^{|J|}(1-\sum_{i\in J}m_i)\prod_{i\in J}b_i`$ for this minor.

Choose a maximal path segment whose internal vertices have degree two, and let $`T_\ell`$ be the tree obtained by making its length $`\ell`$. Conditional on a given color at an endpoint, all branches off the segment contribute a factor depending only on its weight group. If $`F`$ and $`G`$ are the two endpoint factors excluding the endpoint weights, then $`Z_{T_\ell}=\sum_i m_i b_i F_i(B^\ell G)_i`$. At $`\ell=0`$, this identifies the endpoints and counts the weight of their common vertex once. The value of the path of order $`|T_\ell|`$ is also linear in $`B^\ell`$, since its edge count changes by the same amount. With $`\Delta_\ell=Z_{T_\ell}-Z_{P_{|T_\ell|}}`$, Cayley–Hamilton gives

```math
 \Delta_\ell=\sum_{j=1}^s c_j\Delta_{\ell-j}\qquad(\ell\ge s).
```

All $`c_j`$ are nonnegative. For failure of path minimality, minimum order makes every term on the right nonnegative, ruling out $`\Delta_\ell<0`$. For failure of strict path minimality, the shortened trees again have nonnegative differences, including those that have become paths. When $`s\ge3`$, the $`j=2`$ coefficient is positive and the remaining segment has length $`\ell-2\ge1`$. The shortened tree retains all branching vertices, so its difference is strictly positive. When $`s=2`$, use $`j=1`$ instead, since $`q\ge3`$ forces some $`m_i\ge2`$, hence $`c_1>0`$. When $`s=1`$ all trees of the same order have the same value. Thus in a minimum-order witness every segment has at most $`s-1`$ edges. Since $`\sum_{\deg(v)\ge3}(\deg(v)-2)=L-2`$, suppressing the degree-two vertices leaves at most $`2L-3`$ segments. The order bound $`N(s)`$ follows. [Grouped transfer and the endpoint convention](weighted-tree-colorings-leaf-bound.md)

Given $`q`$, enumerate all nonpath trees of order at most $`N(q)`$. For each tree, $`Z_T-Z_{P_n}`$ is a homogeneous polynomial with integer coefficients in the $`q`$ color weights. It can be generated exactly by the rooted-tree recurrence, multiplying the weight of the root color by the product over children of the sums over allowed child colors. Real closed field quantifier elimination decides whether there exist positive real $`w_i`$ for which the polynomial is negative. To test strict path minimality, require also $`\sum_{i<j}(w_i-w_j)^2>0`$ and ask whether the polynomial is nonpositive. Since $`s\le q`$, the finite enumeration captures any failure at any positive real weight vector for that input $`q`$. The order bound $`N(s)`$ itself is uniform over arbitrary multiplicities of $`s`$ distinct weights. The decision procedure given here takes the total number of colors $`q`$ as its input. [Tarski's decision method for real algebra](https://www.ucpress.edu/books/a-decision-method-for-elementary-algebra-and-geometry/epub-pdf)
