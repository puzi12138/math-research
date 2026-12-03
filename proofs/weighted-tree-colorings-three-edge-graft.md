# Moving an outer arm across a three-edge connector

**English** · [简体中文](weighted-tree-colorings-three-edge-graft.zh-CN.md)

Let $`q\ge3`$ and give color $`i`$ a positive weight $`w_i`$. For a tree $`T`$, write

```math
Z_T(w)=\sum_{\sigma\ \mathrm{proper}}\prod_{a\in V(T)}w_{\sigma(a)},
```

where a proper coloring assigns different colors to adjacent vertices. Lengths count edges. A branching vertex has degree at least three. In a tree with exactly two branching vertices, an outer arm at either vertex is a path from that vertex to a leaf that uses no edge of the connector.

**Theorem.** Suppose the only two branching vertices $`u,v`$ of $`T`$ are at distance three, and $`v`$ has a length-one arm ending at a leaf $`z`$. Choose any outer arm at $`u`$. Delete the edge from $`u`$ to the first vertex of that arm, and join that first vertex to $`z`$. The resulting tree $`T'`$ has the same order and one fewer leaf, and $`Z_{T'}(w)\le Z_T(w)`$. The inequality is strict whenever at least two colors have different weights.

The deleted edge separates the chosen arm from the rest of the tree. The added edge reconnects the two components, so $`T'`$ is connected and acyclic. The arm's original leaf stays a leaf, $`z`$ becomes a vertex of degree two, and $`u`$ has degree at least two. Every other vertex keeps its degree.

## 1. Path contributions and the change in $`Z_T`$

Set $`A_{ij}=w_j\mathbf 1_{\{i\ne j\}}`$ and $`M_\ell=A^\ell\mathbf 1`$. With its starting color fixed at $`i`$, an $`\ell`$-edge path contributes $`M_\ell(i)`$, with the starting weight omitted. Order colors so that $`w_1\le\cdots\le w_q`$. At every positive length, $`M_\ell`$ is nonincreasing in this order and strictly decreases across any unequal pair of weights. To see this, for $`w_i\le w_j`$ and a vector $`f`$ use

```math
\begin{aligned}
(Af)_i-(Af)_j
&=w_j f_j-w_i f_i,\\[0pt]
w_j(Af)_j-w_i(Af)_i
&=(w_j-w_i)\sum_{h\ne i,j}w_h f_h+w_iw_j(f_i-f_j).
\end{aligned}
```

Starting with $`f=\mathbf 1`$, inductively these identities give both $`M_\ell(i)\ge M_\ell(j)`$ and $`w_iM_\ell(i)\le w_jM_\ell(j)`$. The weighted comparison is strict when $`w_i<w_j`$ because $`q\ge3`$ and all the entries of $`M_\ell`$ are positive. The first identity then gives strictness of the unweighted comparison at the next length.

Let $`X`$ be the path contribution of the moved arm, $`F`$ the product of the contributions of the arms that stay at $`u`$, and $`Y`$ the product of the contributions of the arms at $`v`$ other than the arm to $`z`$. Vector products are coordinatewise. In particular, $`X,F,Y`$ are positive and nonincreasing in the weight order. Conditioning on the color $`r`$ of $`v`$ gives

**(1)**

```math
\Delta=Z_T(w)-Z_{T'}(w)
=\sum_r w_rY_r\left[M_1(r)(A^3(FX))_r-(AX)_r(A^3F)_r\right].
```

In $`T`$, the moved arm is counted at the end of the three-edge path from $`v`$ to $`u`$. In $`T'`$, it is counted at the endpoint of the edge from $`v`$ to $`z`$.

## 2. Expanding the three-edge transfer

For a set of colors $`J`$, put $`E_J=\sum_{a<b,\ a,b\notin J}w_aw_b`$, and write $`e_2=E_\varnothing`$. Summing the length-three color walks gives $`A^3=e_2A+C`$, where

**(2)**

```math
C_{ii}=2w_i E_{\{i\}},\qquad C_{ij}=w_j E_{\{i,j\}}\quad(i\ne j).
```

For $`i\ne j`$, the two intermediate colors are distinct. They may both be outside $`\{i,j\}`$, exactly one may be outside, or the two may be $`j,i`$ in that order. Consequently

```math
\frac{(A^3)_{ij}}{w_j}
=2 E_{\{i,j\}}+(w_i+w_j)\sum_{h\ne i,j}w_h+w_iw_j
=e_2+E_{\{i,j\}}.
```

When $`i=j`$, each distinct pair of intermediate colors outside $`\{i\}`$ has two possible orders, which gives the diagonal in (2).

The part of (1) obtained by replacing $`A^3`$ by $`e_2 A`$ is

**(3)**

```math
e_2\sum_r w_r Y_r
\sum_{\substack{i\lt j\\i,j\ne r}}w_iw_j(F_i-F_j)(X_i-X_j).
```

All terms are nonnegative by the weight order. If the weights are unequal, choose $`i<j`$ with $`w_i<w_j`$ and take any third color for $`r`$. The moved arm has positive length, and at least one positive-length arm stays at $`u`$. Therefore $`X_i>X_j`$ and $`F_i>F_j`$, so (3) is strictly positive.

To handle the contribution of $`C`$, replace $`A^3`$ by $`C`$ in (1) and expand. For fixed $`r,i`$ the terms are $`w_rY_rC_{ri}F_i\sum_{j\ne r}w_j(X_i-X_j)`$. For the diagonal, sum the terms from roots $`i`$ and $`j`$ for the pair $`i<j`$ to get

**(4)**

```math
2w_iw_j(X_i-X_j)
\left(w_i E_{\{i\}}Y_iF_i-w_j E_{\{j\}}Y_jF_j\right).
```

Use $`E_{\{i\}}=E_{\{i,j\}}+w_j\sum_{h\ne i,j}w_h`$ and its version with $`i,j`$ interchanged. The terms containing $`\sum_{h\ne i,j}w_h`$ are nonnegative because they contain the factor $`Y_iF_i-Y_jF_j\ge0`$. The remaining terms contain $`E_{\{i,j\}}`$.

For the off-diagonal part, keep $`r`$ fixed and pair the two orientations of $`i<j`$ outside $`r`$. Their sum is

**(5)**

```math
w_rw_iw_jY_r(X_i-X_j)
\left(E_{\{r,i\}}F_i-E_{\{r,j\}}F_j\right).
```

Use $`E_{\{r,i\}}=E_{\{r,i,j\}}+w_j\sum_{h\notin\{r,i,j\}}w_h`$ and its version with $`i,j`$ interchanged. The terms involving the common factor $`E_{\{r,i,j\}}`$ are nonnegative because $`F_i-F_j\ge0`$.

## 3. Grouping the remaining terms by four colors

The remaining diagonal terms for $`i,j`$ select two further colors from $`E_{\{i,j\}}`$. The remaining off-diagonal terms for $`i,j`$ select the root $`r`$ and a further color from the sum outside $`\{r,i,j\}`$. Group by the resulting set $`Q`$ of four colors. After taking out the positive factor $`\prod_{h\in Q}w_h`$, the group contributes

**(6)**

```math
\sum_{\substack{i\lt j\\ i,j\in Q}}(X_i-X_j)
\left[
(w_j F_i-w_i F_j)\sum_{r\in Q\setminus\{i,j\}}Y_r
+2(w_iF_iY_i-w_jF_jY_j)
\right].
```

The first term in brackets sums the two available roots in (5). The second is the remainder from (4). For $`q=3`$ there are no such groups.

Relabel the four colors in $`Q`$ by $`1,2,3,4`$ in weight order. Expression (6) is linear in $`Y`$. Every nonnegative nonincreasing vector on these four colors is a nonnegative linear combination of prefix indicators $`Y_i=\mathbf 1_{\{i\le a\}}`$, for $`1\le a\le4`$. Indeed, the coefficients are $`Y_a-Y_{a+1}`$, with $`Y_5=0`$. Consider one prefix indicator.

If $`a=4`$, the bracket in (6) is $`2(w_i+w_j)(F_i-F_j)\ge0`$. For $`a<4`$, a pair with both indices outside the prefix has a nonnegative bracket since $`w_jF_i-w_iF_j\ge0`$. For $`i<j\le a`$, the bracket satisfies

```math
(a-2)(w_jF_i-w_iF_j)+2(w_iF_i-w_jF_j)
\ge -(4-a)(w_j-w_i)F_i.
```

Here $`a\ge2`$, so replacing $`F_j`$ by $`F_i\ge F_j`$ gives the lower bound. A crossing pair $`i\le a<l`$ has bracket

```math
(a-1)(w_lF_i-w_iF_l)+2w_iF_i
\ge (a-1)(w_l-w_i)F_i.
```

Fix $`i\le a`$. For every $`l>a`$, both factors in each product on the left below are nonnegative and bounded by the corresponding factors on the right. There are at most $`a-1`$ choices of $`j`$ on the left, so

```math
\sum_{i\lt j\le a}(w_j-w_i)(X_i-X_j)
\le (a-1)(w_l-w_i)(X_i-X_l).
```

There are $`4-a`$ choices of $`l>a`$. Summing this inequality over those choices shows that the lower bounds for the crossing pairs with fixed $`i`$ offset the lower bounds for the pairs $`i<j\le a`$. Thus every prefix indicator gives a nonnegative value in (6), and the same holds for the original $`Y`$. The entire contribution of $`C`$ is nonnegative. Equation (3) now gives strictness for unequal weights. When all weights equal $`c`$, both trees have the common value $`c^nq(q-1)^{n-1}`$, where $`n=|V(T)|`$.

## 4. Application to four distinct weight values

Fix positive weights taking exactly four distinct values, each with any positive multiplicity. A residual family in the subdivision and arm reductions has a three-edge connector, with all arms of length two at one end and all arms of length one at the other. Applying the theorem to a length-two arm and a length-one recipient leaf yields another tree with at most two branching vertices, the same order, and one fewer leaf. The receiving vertex $`v`$ keeps its degree, so the new tree still has a branching vertex. Its partition function is strictly smaller. Among nonpaths with at most two branching vertices and $`Z_T(w)\le Z_{P_n}(w)`$, a tree minimizing first the order and then the leaf count therefore lies outside this family. [Subdivision and arm reductions, with the four-color certificate](weighted-tree-colorings-fourteen-leaves.md)
