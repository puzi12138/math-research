# A finite decision for weighted tree coloring with an unrestricted number of colors

**English** · [简体中文](weighted-tree-colorings-unrestricted-decision.zh-CN.md) · [Overview](weighted-tree-colorings.md)

For $`q\ge3`$ positive color weights, write $`Z_T`$ for the sum of the products of the vertex weights over all proper colorings of a tree $`T`$. Set $`R_T=Z_T/Z_{P_n}`$ when $`T`$ has $`n`$ vertices. Both the universal assertion $`R_T\ge1`$ and the assertion $`R_T\gt 1`$ for nonpaths with unequal weights admit a **finite, effective decision with $`q`$ unrestricted**.

More precisely, put

```math
 N=10^{270},\qquad Q=10^{292}.
```

If either assertion fails, the same assertion fails for a nonpath on at most $`N`$ vertices with between three and $`Q`$ **actual colors**, counting repeated weights with their full multiplicities. For the weak assertion the reduced example still has ratio strictly below one. For the strict assertion it has unequal weights and ratio at most one. The order bound alone holds at the original weights. Bounding the number of colors may change the weights. The two finite decision problems have not been evaluated. [Original question, Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)

**Exact equality at unequal weights.** The same bounds also suffice to witness an actual equality if one exists. When the bounded nonpath obtained from a failure of strictness has ratio below one, keep its residual weights fixed and continuously increase its unique maximum to $`10^{20}`$ times their sum. The absolute dominance theorem gives ratio strictly above one at the endpoint. Continuity gives an intermediate equality on the same bounded tree and support, with its maximum still unique. [Dominant-color theorem](weighted-tree-colorings-dominant-color.md)

## 1. A strict identity from deleting one vertex

Write $`z_j=Z_{P_j}`$, with $`z_0=1`$, and introduce

```math
 D(T)=\sum_{v\in T}\prod_{C\in\mathrm{comp}(T-v)}z_{|C|}.
```

This definition uses only the sizes of the components left after deletion. Let $`M_j(i)`$ be the contribution of an attached $`j`$-edge path conditional on the color $`i`$ at its starting vertex, excluding that vertex's weight. Thus $`M_0(i)=1`$.

**Deletion lemma.** For a spider with three arms of lengths $`a,b,c\ge1`$ and $`n=1+a+b+c`$,

```math
 D(\mathrm{Sp}_{a,b,c})-D(P_n)
   =\sum_i w_i^3 M_{a-1}(i)M_{b-1}(i)M_{c-1}(i)\gt 0 .                    \tag{1}
```

Every nonpath $`T`$ has $`D(T)\gt D(P_n)`$. If the largest weight $`M`$ is at least one and the other weights sum to one, then $`D(T)-D(P_n)\ge1`$.

To prove (1), put $`m=a+b+c`$ and $`S_h=\sum_{j=0}^{h-1}z_j z_{m-j}`$, with $`S_0=0`$. Deletion of the center gives $`z_a z_b z_c`$, and deletion along the arms gives $`S_a+S_b+S_c`$. The path sum is $`\sum_{j=0}^m z_j z_{m-j}`$. These formulas hold for zero arm lengths as well. Let $`Z(t)=\sum_{j\ge0}z_jt^j,\ f(t)=tZ(t)`$, and denote the second divided difference at $`u,v,w`$ by $`[u,v,w]`$. Since $`[u,v,w]t^{m+2}=\sum_{a+b+c=m}u^a v^b w^c`$, the trivariate generating function of the differences is

```math
 Z(u)Z(v)Z(w)
 +\big(f(u)+f(v)+f(w)\big)[u,v,w]f
 -[u,v,w](f^2).
```

For example the $`S_a`$ contribution is $`uZ(u)[u,v,w]f`$, by writing $`a=j+1+a'`$ when summing the terms with $`j\lt a`$. The expression simplifies to

```math
       uvw Z(u)Z(v)Z(w)\,[u,v,w]\!\left(\frac{1-1/Z(t)}t\right).          \tag{2}
```

Indeed, in the barycentric formula $`[u,v,w]f=\sum_i c_i f(i)`$ over the three arguments, $`\sum_i c_i=0`$. The coefficient of $`f(i)f(j)`$ for $`i\ne j`$ in the last two terms of the preceding display is $`c_i+c_j=-c_k`$ for the third argument $`k`$. Use also $`[u,v,w](1/t)=1/(uvw)`$. The identities are rational identities for distinct arguments, and their combined formal power series gives the desired coefficients.

The path recursion $`M_{j+1}(i)=z_{j+1}-w_iM_j(i)`$, together with $`z_{j+1}=\sum_i w_i M_j(i)`$, yields

```math
 \sum_{j\ge0} M_j(i)t^j=\frac{Z(t)}{1+w_i t},\qquad
 \frac{1-1/Z(t)}t=\sum_i\frac{w_i}{1+w_i t}.
```

The second divided difference of $`w_i/(1+w_i t)`$ is $`w_i^3/\prod_{s\in\{u,v,w\}}(1+w_i s)`$. Extracting coefficients in (2) gives (1).

In any nonpath choose a branching vertex with two pendant arms, of lengths $`a,b`$. Such a vertex exists at an end of the tree formed by the branching vertices and their connecting paths; a single branching vertex also suffices. Let the sizes of its other branches be $`r_i`$ with sum $`c\ge1`$. Detach the first edge of the $`b`$-arm from the center and attach that arm to the tip of the $`a`$-arm. The resulting tree $`T'`$ has one fewer leaf. Every deletion outside the two arms and their center gives exactly the same list of component sizes before and after this operation. At the center, the change is $`(\prod_i z_{r_i})(z_a z_b-z_{a+b})`$. The change along the two arms is $`S_a+S_b-S_{a+b}`$. Hence

```math
 D(T)-D(T')
 =D(\mathrm{Sp}_{a,b,c})-D(P_n)
   +\left(\prod_i z_{r_i}-z_c\right)(z_a z_b-z_{a+b}).                 \tag{3}
```

Both factors in the last product are nonnegative since joining disjoint paths by new edges only removes colorings. Repetition ends in $`P_n`$. In the stated normalization, $`M_j(*)\ge1`$ for the largest color $`*`$: color alternate vertices of the continuation with the largest color and allow the entire residual palette on the others. Thus the largest-color summand in the first application of (1) is at least one. This proves all claims of the lemma.

## 2. A linear bound on the actual color count

Argue separately for failures of the weak and strict assertions. Among all failures of the assertion under consideration, over every finite palette, choose one of smallest **tree order** $`n`$. The same-palette order theorem gives $`n\le N`$. Every tree of smaller order satisfies the weak inequality at all positive palettes. In the strict problem the same holds for equal weights, for which all trees have the same partition function. [Proof of the order theorem](weighted-tree-colorings-same-palette-order.md)

On this tree minimize the ratio over its palette simplex, allowing zero coordinates. For a starting negative comparison a minimum below one is attained with at least three positive colors. Indeed one can truncate the simplex by $`\max_i w_i\le B/(1+B)`$, $`B=10^{20}`$, in the total-mass-one normalization: outside and on this boundary the dominant-color comparison excludes negative examples, and two-color palettes give ratio at least one by the bipartition formula. The remaining compact set has positive path denominator. Delete any zero coordinates. For a starting equality at unequal weights, use such a negative minimum if available on that simplex. Otherwise keep the initial equality point, which is already a minimum. This gives a minimizing palette with $`R_T\le1`$ and unequal weights. Normalize its residual mass to one; then the largest weight satisfies $`1\lt M\lt B`$ and its Perron root satisfies $`\sqrt M\le\lambda\lt M`$. [Weight-domain bounds](weighted-tree-colorings-finite-decision.md)

Let $`q'`$ denote the actual number of colors in this positive support. Stationarity on the face makes the $`q'`$ coordinate derivatives of $`\log R_T`$ equal. Their common value is zero by degree-zero homogeneity. Write

```math
 A_v=\frac{Z_{T-v}}{Z_T},\qquad B_u=\frac{Z_{P_n-u}}{z_n},
 \qquad G=\sum_{v\in T}A_v-\sum_{u\in P_n}B_u .
```

For each component $`C`$ of $`T-v`$, let $`r_C(i)`$ be the probability that its unique neighbor of $`v`$ has color $`i`$ under that component's normalized coloring measure. Differentiating the coloring monomials once tags a vertex bearing color $`i`$ and removes the weight at that vertex. Conditional on the tagged vertex, the components can be colored independently. Hence

```math
 \partial_{w_i}\log Z_T=\sum_v A_v\prod_{C\subset T-v}(1-r_C(i)),
```

where the product runs over components; the path has the same formula. Summing these equal derivatives for tree and path over all $`q'`$ colors gives

```math
 q' G\le\sum_v A_v\sum_i\!\left[1-\prod_{C\subset T-v}(1-r_C(i))\right]
        \le\sum_v\deg_T(v)A_v\le\Delta(T)\sum_v A_v .                    \tag{4}
```

The first bound drops the path's nonnegative correction; the second uses the union bound and $`\sum_i r_C(i)=1`$. Each label contributes one term even when several labels have a common weight.

Minimality of $`n`$ gives $`Z_C\ge z_{|C|}`$ for each component after deleting any vertex of $`T`$; both path components are already paths. Using $`Z_T\le z_n`$ and §1 gives

```math
 G\ge\frac{D(T)-D(P_n)}{z_n}\gt 0,\qquad
 q'\le\Delta(T)\left(1+\frac{\sum_u Z_{P_n-u}}{D(T)-D(P_n)}\right).      \tag{5}
```

To compare the two terms uniformly in the tree order, let $`p_i=(\lambda+w_i)^{-1}`$ for the transfer $`A_{ij}=w_j{\bf1}_{i\ne j}`$. From $`Ap=\lambda p`$, $`\sum_iw_i p_i=1`$, and $`\lambda p\le{\bf1}\le(\lambda+M)p`$, we have

```math
 M_j(*)\ge\lambda^j\frac{\lambda}{\lambda+M},\qquad
 z_j\le \lambda^j(1+M/\lambda)\quad(j\ge0).
```

For $`j\ge1`$ the second inequality follows by applying $`A^{j-1}`$ to the upper bound on $`{\bf1}`$ and summing with $`w_i`$; it holds also at $`j=0`$. At every arm merge in (3), the dominant-color term of (1) is therefore at least
$`\lambda^{n-1}(M/(\lambda+M))^3`$, since the three message lengths add to $`n-4`$. Each merge removes exactly one leaf. If $`T`$ has $`L`$ leaves, there are $`L-2`$ merges. The two path components after deleting a vertex have total order $`n-1`$, counting an empty path at an endpoint. Thus (5) gives the more precise, palette-dependent bound

```math
 q'\le\Delta(T)+\frac{\Delta(T)}{L-2}\,n
                   (1+\lambda/M)^3(1+M/\lambda)^2 .                      \tag{6}
```

Since $`\Delta(T)\le L`$, $`L\ge3`$, $`\sqrt M\le\lambda\lt M`$, and $`M\lt 10^{20}`$, this yields

```math
 q'\le n\,[1+24(1+10^{10})^2].
```

For $`n\le10^{270}`$ the last expression is strictly less than $`10^{292}`$. This bounds the number of actual labels at a minimizing palette for a least-order failure. An arbitrary nonstationary palette on the same tree need not satisfy this count.

## 3. The decision procedure

For each $`3\le q\le Q`$ and each nonpath of order $`n\le N`$, form the finite polynomial $`Z_T-Z_{P_n}`$ in $`q`$ real variables using the tree recursion. For the weak problem test whether any of these polynomials is negative at positive coordinates. For the strict problem test whether any is nonpositive at positive coordinates with at least two coordinates unequal. These are finitely many real closed field sentences with integer coefficients, so real quantifier elimination gives a terminating procedure for both. Neither a sign determination for the full list nor a counterexample is supplied by this reduction.

At order $`n`$, the list needs only $`k=\max(2,\lfloor(n-1)/2\rfloor)`$ distinct positive weights. Enumerate their positive integer multiplicities with total at most $`Q`$, then use at most $`k`$ real variables. For $`n=2m`$, fixing $`e_1,\ldots,e_{m-1}`$ leaves a polynomial affine in the remaining elementary symmetric functions except for $`m^2(b_T-1)e_m^2`$. Here $`b_T\le1`$ counts edges splitting the tree into equal halves. This term is concave, which allows one more coefficient to remain free than in the ordinary even-degree bound. The fixed-tree argument also keeps at least three actual colors and can preserve a genuine unequal-weight tie. [Proof and exact-tie argument](weighted-tree-colorings-weight-classes.md)
