# Path minimality with two branching vertices and at most five color-weight values

**English** · [简体中文](weighted-tree-colorings-five-values.zh-CN.md) · [Results on weighted tree colorings](weighted-tree-colorings.md)

Give each of $`q\ge3`$ colors a positive weight $`w_i`$. A proper coloring assigns different colors to adjacent vertices. The partition function $`Z_T`$ sums $`\prod_v w_{\sigma(v)}`$ over all proper colorings $`\sigma`$ of a tree $`T`$. Write $`P_n`$ for the path on $`n`$ vertices. A branching vertex has degree at least three. When there are two, the path joining them is the connector and the paths from either center to the leaves are the external arms. Lengths count edges.

**Theorem.** Suppose the color weights take at most five distinct positive values. For every $`n`$-vertex tree $`T`$ with at most two branching vertices,

```math
Z_T\ge Z_{P_n}.
```

At unequal weights the inequality is strict for each nonpath. Each weight may be assigned to any number of colors. At a common weight $`c`$ every $`n`$-vertex tree has value $`c^n q(q-1)^{n-1}`$.

Set $`A_{ij}=w_j\mathbf1_{\{i\ne j\}}`$, $`M_j=A^j\mathbf1`$, and $`\langle f,g\rangle_w=\sum_i w_if_ig_i`$. Rescale the weights to give $`A`$ Perron eigenvalue one. This scales all same-order partition functions by the same positive factor. The $`j`$-edge path has normalized value $`N_j=\langle\mathbf1,A^j\mathbf1\rangle_w`$. Message products are entrywise.

The proof reduces the theorem to the estimate

```math
\langle M_4^2,A(M_2 M_3)\rangle_w\ge N_4. \tag{1}
```

The left side is the partition function of the tree with two adjacent branching vertices, arms of lengths $`4,4`$ at one end and $`2,3`$ at the other. The right side is the normalized four-edge path moment.

## Path moments and reduced profiles

The matrix $`A`$ is self-adjoint in $`\langle\cdot,\cdot\rangle_w`$. Its symmetric form is $`vv^{\mathsf T}-\operatorname{diag}(w)`$, with $`v_i=\sqrt{w_i}`$, so its Perron eigenvalue is its only nonnegative eigenvalue. Since $`A^2`$ is positive, each negative eigenvalue $`\theta`$ has $`0\lt |\theta|\lt 1`$ in the normalization above. The spectral theorem gives

```math
N_j=C+(-1)^jB_j,\qquad
 B_j=\sum_{\theta\lt 0}c_\theta |\theta|^j ,
```

where $`C,c_\theta`$ are squared norms of the projections of $`\mathbf1`$ on the corresponding eigenspaces. Unequal weights make $`A\mathbf1`$ nonconstant, hence $`B_j>0`$ strictly decreases. The odd moments increase to $`C`$, and the even moments decrease to $`C`$.

Assume unequal weights. Suppose that some nonpath with at most two branching vertices satisfies $`Z_T\le Z_{P_{|V(T)|}}`$. At the fixed weight vector choose such a tree of least order and, among those, with the fewest leaves. A tree with a single branching vertex has strict path comparison by arm joining. The same comparison holds for a tree with two branching vertices at even distance. Both proofs use the strict decrease of $`M_j(i)`$ with $`w_i`$ for $`j\ge1`$, and the strict increase of $`w_iM_j(i)`$ with $`w_i`$ for $`j\ge0`$, across unequal weights. [Path messages, joining identity (1) and even connectors](weighted-tree-colorings-four-values.md#1-path-messages-and-arm-joining)

Let $`s`$ count the distinct weights and $`m_r`$ count the colors with weight $`a_r`$. On group-constant vectors $`A`$ acts by $`B_{rt}=m_t a_t-\mathbf 1_{\{r=t\}}a_r`$. Cayley–Hamilton for this matrix yields $`\Delta_\ell=\sum_{j=1}^s c_j\Delta_{\ell-j}`$ for $`\ell\ge s`$, where $`\Delta_\ell`$ is $`Z_T-Z_{P_{|V(T)|}}`$ as one arm or connector varies in length $`\ell`$. The grouped determinant gives

```math
c_j=\sum_{\substack{J\subseteq\{1,\dots,s\}\\ |J|=j}}
\left(\sum_{r\in J}m_r-1\right)\prod_{r\in J} a_r .
```

Here $`2\le s\le5`$, every $`c_j\ge0`$, and $`c_2>0`$. If $`\ell\ge5`$, every shortened tree has fewer vertices. A zero-length arm is deleted and a zero-length connector is contracted. The shortening by two leaves two branching vertices and gives $`\Delta_{\ell-2}>0`$. All other terms satisfy $`\Delta_{\ell-j}\ge0`$. This excludes every segment longer than four. [Grouped determinant and length recurrence](weighted-tree-colorings-four-values.md#3-shortening-segments-and-reattaching-an-arm)

The remaining connector lengths are one and three. If an external arm matches the connector in length, moving an arm from the opposite center to the matching arm's leaf strictly decreases $`Z_T`$ with the same order and one fewer leaf. If the connector has length three, a length-one arm also permits such a move. Each moved tree has at most two branching vertices. [Same-length move](weighted-tree-colorings-four-values.md#3-shortening-segments-and-reattaching-an-arm) · [Three-edge connector with a length-one arm](weighted-tree-colorings-three-edge-graft.md)

If a length occurs at both centers, delete one arm of that length at each end. This yields a smaller tree, with positive total external length since each center had at least two arms. Restoring the pair strictly increases the ratio of the tree value to its same-order path value. Minimality therefore requires disjoint arm-length supports. [Restoration inequality](weighted-tree-colorings-fourteen-leaves.md#restoring-equal-arms-and-multiplying-arm-counts)

For a connector of length three, only lengths two and four remain. Each occurring length appears at least twice and the total external length is even. The odd-connector theorem gives the strict comparison. The same argument covers a connector of length one when no length-three arm appears. [Repeated arm lengths on odd connectors](weighted-tree-colorings-endpoint-association.md)

It remains to take a connector of length one and arm lengths in $`\{2,3,4\}`$, with length three occurring at one center. If that center has only length-three arms, the comparison follows from the theorem for two allowed even lengths at the opposite center. Otherwise disjoint supports force one center to have $`m\ge2`$ arms of one even length $`a`$. The other center has $`n\ge1`$ arms of the other even length $`c`$ and $`k\ge1`$ arms of length three, with $`\{a,c\}=\{2,4\}`$. [Two even arm lengths against one odd length](weighted-tree-colorings-five-values/two-even-arm-lengths.md)

## Reducing the number of length-three arms

For nonnegative real exponents define

```math
\Phi(x,y,z)=\sum_{i\ne j}w_iw_j M_a(i)^x M_c(j)^y M_3(j)^z .
```

Its logarithm is jointly convex by Hölder's inequality. At nonnegative integers it is the exact partition function in the chosen normalization. If $`k\ge2`$, put $`h=\lceil m/k\rceil`$, $`l=\lceil n/k\rceil`$, $`s=(kh-m)/(k-1)`$, and $`t=(kl-n)/(k-1)`$. Then $`s,t\in[0,1]`$ and

```math
(h,l,1)=(1-1/k)(s,t,0)+(1/k)(m,n,k).
```

The four corners of the $`(s,t)`$-square at $`z=0`$ correspond to odd-edge paths, with zero or one even arm at each center. Hence $`\Phi(s,t,0)\lt C`$. The tree for $`(h,l,1)`$ has smaller order and at most two branching vertices, so minimality gives $`\Phi(h,l,1)\ge N_{4+ha+lc}>C`$. If it is a path the same inequality follows by equality with its own path moment. Logarithmic convexity now gives
$`\Phi(m,n,k)\ge\Phi(h,l,1)^k/\Phi(s,t,0)^{k-1}>\Phi(h,l,1)`$. The comparison with the full-order moment follows from even-moment decrease if the full edge count is even, or from the bound $`N_j\lt C`$ if it is odd. Thus a smallest failure has $`k=1`$.

## Uniform order bounds for the even messages

For $`x=w_i>y=w_j`$, put $`R=\sum_{h\ne i,j}w_h`$, let $`E,F,G`$ be the second, third and fourth elementary symmetric polynomials of the outside weights, and put $`U=x+y`$, $`V=xy`$. Let $`e_l`$ be the elementary symmetric polynomial of degree $`l`$ in all the weights. Define $`K_j=(A^{j+1})_{ij}/y`$ for $`j\ge0`$. Using $`AA^j=A^jA`$ and reversibility gives

```math
M_j(i)=K_j+yK_{j-1},\qquad M_j(j)=K_j+xK_{j-1}\qquad(j\ge1).
```

Invert the diagonal matrix $`\mathrm{diag}(1+z w_h)`$ and apply the rank-one inverse formula to $`I-zA`$. Its off-diagonal entry divided by $`yz`$ equals

```math
\frac{1}{(1+zx)(1+zy)(1-z\sum_h w_h/(1+zw_h))} .
```

Multiplying numerator and denominator by $`\prod_h(1+zw_h)`$ gives

```math
\sum_{j\ge0}K_j z^j=\frac{\prod_{h\ne i,j}(1+w_hz)}{1-\sum_{l=2}^q(l-1)e_l z^l} .
```

Read the coefficients of the first four positive powers, with $`K_0=1`$, to get

```math
K_1=R,\quad K_2=e_2+E,\quad K_3=Re_2+2e_3+F,\quad
 K_4=e_2K_2+2Re_3+3e_4+G. \tag{2}
```

Since $`e_3=VR+UE+F`$, $`2E\le R^2`$, and $`3F\le RE`$, we have $`2e_3+F\le 2Re_2`$. Thus $`K_3\le3Re_2`$ and $`K_4\ge e_2K_2`$. For the other direction, use $`e_2=V+UR+E`$ and $`e_4=VE+UF+G`$ to expand

```math
2K_2K_3-RK_4 = D_1+D_2 ,
```

```math
D_1=R^3(U^2-2V)+4ERU^2+(4E+6R^2)UV+(8E^2+ER^2+3FR)U ,
```

```math
D_2=5RV^2+(8ER+6F)V+2R(E^2-FR-2G)+12EF .
```

Since $`U^2\ge4V`$, the first term of $`D_1`$ is nonnegative.

The polynomial $`E^2-FR-2G`$ has nonnegative coefficients in the outside weights. For four distinct indices the coefficient is $`6-4-2=0`$, and the other monomial types are $`(2,2)`$ and $`(2,1,1)`$ with nonnegative coefficients. It follows that $`RK_4\le 2K_2K_3`$.

For $`\ell_l=\log(M_l(j)/M_l(i))`$, the bounds on $`K_3/K_4`$ relative to $`K_1/K_2`$ give

```math
\tfrac12\,\ell_2\ \le\ \ell_4\ \le\ 3\,\ell_2. \tag{3}
```

Indeed $`\ell_l=\int_y^x K_{l-1}/(K_l+tK_{l-1})\,dt`$, and for $`t\ge0`$ the map $`s\mapsto s/(1+ts)`$ preserves multiplicative bounds by constants at least one. The log differences $`\ell_l`$ are positive across unequal weights by the message order.

For two consecutive lengths $`b,b+1`$, the message identities above give

```math
\frac{xM_b(i)M_{b+1}(i)-yM_b(j)M_{b+1}(j)}{x-y}
=K_b(K_{b+1}-xyK_{b-1}).
```

For $`b\ge1`$, the term in parentheses is positive. In the product $`A^b A^2`$, retain the summand that is at $`j`$ after $`b`$ steps. This gives $`(A^{b+2})_{ij}\ge(A^b)_{ij}(A^2)_{jj}>xy(A^b)_{ij}`$, since a return to $`j`$ in two steps can pass through $`i`$ or a third color.

The product $`w_iM_2(i)^2M_3(i)`$ is also strictly increasing across unequal weights. Write $`P=K_2=V+UR+2E`$ and $`Q=K_3\ge3VR+UR^2`$ using (2). The difference of the products at the two colors, divided by $`x-y`$, is

```math
(P^2-VR^2)Q-2VP^2R-VUR^2P .
```

Here $`P^2-VR^2>0`$. Substituting the lower bound for $`Q`$ gives
$`R[(V+UR)P^2-VURP-VR^2(3V+UR)]`$.
The bracket increases for $`P\ge V+UR`$. Its value at $`P=V+UR`$ equals
$`V^3+2V^2UR+V(2U^2-3V)R^2+U(U^2-V)R^3>0`$, since $`U^2\ge4V`$.

## Shortening the count range when there is one odd arm

Assume $`k=1`$. If $`n=1`$, the product $`w_i M_c(i)M_3(i)`$ is increasing in $`w_i`$ because the lengths are consecutive. The factor transmitted across the edge from the two-arm center is strictly decreasing. Indeed, $`(AJ)_i-(AJ)_j=yJ_j-xJ_i`$ for $`x=w_i>y=w_j`$. By the arm-joining identity, consecutively joining the $`a`$-arms at the opposite center strictly decreases the partition function until a spider remains.

For $`n\ge2`$, fix unequal colors with weights $`x>y`$. Let $`\alpha,\gamma,\beta`$ be the low-weight to high-weight log differences of $`M_a,M_c,M_3`$, and put $`H=\log(x/y)`$. The weighted product orders give $`H-\beta>2\alpha`$ for $`a=2`$ and $`H-\beta>\alpha`$ for $`a=4`$. To join two $`a`$-arms, the test vector in the arm-joining identity is $`M_a^{m-2}A(M_c^n M_3)`$. For any positive vector $`J`$, the ratio of $`(AJ)_i`$ to $`(AJ)_j`$ is $`(L+yJ_j)/(L+xJ_i)`$, where $`L=\sum_{h\ne i,j}w_h J_h`$. The ratio is a convex combination of $`1`$ and $`yJ_j/(xJ_i)`$. Consequently the log ratio of the test vector is at most

```math
\max\{-(m-2)\alpha,\ -H-(m-2)\alpha+n\gamma+\beta\}.
```

By (3), this maximum is strictly negative if $`m\ge3n`$ for $`a=2,c=4`$, or if $`m\ge2n+1`$ for $`a=4,c=2`$. The join strictly decreases $`Z`$, preserves the order, and lowers the leaf count by one.

For the opposite-direction join of two $`c`$-arms the test vector is $`M_c^{n-2}M_3 A(M_a^m)`$. The log ratio is at most

```math
\max\{-(n-2)\gamma-\beta,\ -H-(n-2)\gamma-\beta+m\alpha\}.
```

Since $`H>\gamma`$ by the weighted message order, it is strictly negative when $`n\ge2m+1`$ for $`a=2,c=4`$, or $`n\ge3m+1`$ for $`a=4,c=2`$, again by (3). Each join replaces the two chosen arms by a path with their summed length, keeping at most two branching vertices. The new arm may have length greater than four. Minimality in (order, number of leaves) still applies to the resulting tree, so any smallest failure satisfies

| Arm lengths $`(a,c)`$ | Upper bound on $`m`$ | Upper bound on $`n`$ |
| --- | --- | --- |
| $`(2,4)`$ | $`3n-1`$ | $`2m`$ |
| $`(4,2)`$ | $`2n`$ | $`3m`$ |

## The few estimates at one even arm on the mixed side

With $`n\ge2`$ and $`k=1`$, put $`h=\lceil m/n\rceil`$ and $`t=(nh-m)/(n-1)\in[0,1]`$. Then

```math
(h,1,1)=(1-1/n)(t,0,1)+(1/n)(m,n,1).
```

At $`(t,0,1)`$, logarithmic convexity between the paths at $`t=0,1`$ gives $`\Phi(t,0,1)\le N_4`$, because the other path moment is $`N_{4+a}\lt N_4`$. To prove $`\Phi(m,n,1)\ge N_4`$, it now suffices to prove $`\Phi(h,1,1)\ge N_4`$. The count bounds give $`h=1,2,3`$ for $`(a,c)=(2,4)`$, and $`h=1,2`$ for $`(a,c)=(4,2)`$.

Four of these estimates follow from a common calculation. Because $`w_i M_c(i)M_3(i)`$ increases with $`w_i`$, merging all $`h`$ length-$`a`$ arms into a single arm does not increase $`Z`$. The resulting value is $`\langle M_3 M_c,M_{ah+1}\rangle_w`$. Write $`d=|c-ah-1|`$ and $`s=\min(c,ah+1)`$, so $`d`$ is odd. The lower bound is $`\langle M_3 M_s,A^dM_s\rangle_w`$. Using detailed balance, then positive association of the sorted connector endpoints, gives

```math
\langle M_3 M_s,A^dM_s\rangle_w
 \ge \frac{N_{d+3}\,N_{d+2s}}{N_d}.
```

Specifically, under the endpoint law of the bare bridge this is the covariance inequality between the symmetric factors $`(M_3(i)+M_3(j))/2`$ and $`M_s(i)M_s(j)`$, both nonincreasing in the two sorted weight coordinates. [Association of sorted endpoint colors](weighted-tree-colorings-endpoint-association.md#2-association-of-the-sorted-endpoint-colors)

The numerator of the difference from $`N_4`$, after multiplication by $`N_d`$, is

```math
C(B_{d+3}-B_4+B_d-B_{d+2s})+B_4B_d-B_{d+3}B_{d+2s}.
```

For $`d\le4`$ and $`2s>d-1`$, each negative eigenmode $`t=|\theta|`$ contributes a strictly positive amount to the linear combination in parentheses, by $`t^d(1-t^{2s})>t^4(1-t^{d-1})`$. The product difference is nonnegative by the decrease of $`B_j`$. These conditions hold for $`(d,s)=(1,3),(1,4),(3,4)`$ when $`(a,c)=(2,4)`$ and $`h=1,2,3`$, and for $`(d,s)=(3,2)`$ when $`(a,c)=(4,2)`$ and $`h=1`$. The only estimate still needed in this proof is $`h=2`$ for $`(a,c)=(4,2)`$, exactly (1).

Estimate (1) and Hölder's inequality on the last displayed segment give $`\Phi(m,n,1)\ge N_4`$ in all the remaining cases. The actual path has more than four edges and an even edge count, so its normalized moment is strictly below $`N_4`$. This contradicts minimality. When all weights equal $`c`$, every $`n`$-vertex tree has partition function $`q(q-1)^{n-1}c^n`$.

## Proof of the final estimate

Continue with the normalization $`\lambda=1`$. Merging the two length-four arms in (1) strictly lowers $`Z`$ at unequal weights since $`w_iM_2(i)M_3(i)`$ increases strictly. The resulting spider has arm lengths $`2,3,9`$. To prove (1), it suffices to show that its partition function is at least $`N_4`$.

Use $`w_iM_j(i)=N_j-M_{j+1}(i)`$, which follows from the transfer recurrence. Applying it twice gives the coordinatewise identity

```math
M_2M_3=N_1 M_3+N_0M_4+M_5-N_3M_1-N_4\mathbf1 .
```

By self-adjointness the spider value $`\langle M_2M_3,M_9\rangle_w`$ is $`N_1N_{12}+N_0N_{13}+N_{14}-N_3N_{10}-N_4N_9`$. For each distinct absolute negative eigenvalue $`t`$, denote the projection weight by $`c_t`$. Substitution of the spectral expansion gives the following exact difference from $`N_4`$:

```math
\sum_t c_t\left[C(1-t)(1+t^3)(1+t^9)-t^4(1-t^{10})\right]
 -\sum_{u\lt t}c_uc_t(t^9-u^9)(t+u)(t^3-u^3). \tag{4}
```

Indeed the Perron quadratic terms cancel. The terms linear in the $`c_t`$ factor as displayed, and the quadratic term at $`t=u`$ cancels since all four products of $`B_j`$ have the same sum of indices. Across two distinct spectral values the quadratic terms group by the displayed factorization.

The trace identity $`\mathrm{tr}A=0`$ says that the absolute negative eigenvalues, counted with multiplicity, sum to one. Hence for distinct $`u\lt t`$ one has $`u+t\le1`$. The factor multiplying $`c_uc_t`$ in the second sum of (4) is nonnegative and at most $`t^{12}\le t\le1-u`$. Assign it to the smaller $`u`$. For every $`u\le1/2`$, the coefficient of $`c_u`$ that remains is at least

```math
(C-B_0)(1-u)-u^4. \tag{5}
```

To see that $`C-B_0\ge1/2`$, put $`p_i=w_i/(1+w_i)`$, $`\alpha=\max_i p_i`$. The Perron equation gives $`\sum_i p_i=1`$, and the projection formula gives $`C^{-1}=\sum_i w_i/(1+w_i)^2=1-\sum_i p_i^2`$. Thus $`N_0/C\le(1-\alpha^2)/(1-\alpha)=1+\alpha`$, and $`C-B_0=2C-N_0\ge C(1-\alpha)\ge1/(1+\alpha)>1/2`$. In particular (5) is positive.

Only one mode can have $`t>1/2`$. Its diagonal coefficient in (4) is nonnegative if $`C\ge f(t)`$, where

```math
f(t)=\frac{t^4\sum_{j=0}^9t^j}{(1+t^3)(1+t^9)} .
```

The trace of $`A^2`$ gives $`N_1=\mathrm{tr}A^2=1+\sum_\theta|\theta|^2`$, with the sum over negative eigenvalues counted with multiplicity. Consequently $`C=N_1+B_1\ge1+t^2+t c_t`$. If $`c_t>0`$ and $`C\le f(t)`$, then $`t>9/10`$, since $`f(t)\le1+t^2`$ on $`0\lt t\le9/10`$. After multiplication by the positive denominator, this bound is equivalent to

```math
P(t)=1+t^2+t^3+t^{14}-(t^4+t^6+t^7+t^8+t^{10}+t^{13})\ge0 .
```

Substitution gives $`P(9/10)>0`$. On this interval the only positive term in the derivative of $`P(t)/t^3`$ is $`11t^{10}`$, which is dominated by $`10t^9`$ from the last negative term. Hence $`P(t)/t^3`$ is decreasing and positive there.

The function $`f(t)`$ is increasing on $`(0,1)`$. With $`t=e^{-x}`$, it is

```math
\frac{e^{-5x/2}}{2}\,
 \frac{\displaystyle\sum_{\ell\in\{1/2,3/2,5/2,7/2,9/2\}}\cosh(\ell x)}
      {\cosh(3x/2)\cosh(9x/2)} .
```

Each summand of this expression decreases with $`x`$: its logarithmic derivative is at most $`-5/2`$ because $`\ell\tanh(\ell x)\le(9/2)\tanh(9x/2)`$. In particular $`f(19/20)\lt 217/100`$ by exact substitution, and $`f(t)\lt 5/2`$ for $`t\lt 1`$.

Consider an active mode with $`C\le f(t)`$, including the case of a zero diagonal coefficient, and set $`\varepsilon=1-t`$. Let $`x\ge y`$ be the two largest weights and $`R`$ the sum of the others. Rank-one interlacing gives $`x>t>y`$. The inequalities are strict because $`c_t>0`$. At a pole $`-w_i`$, the eigenvector equation on the coordinates of weight $`w_i`$ forces the weighted coordinate sum to be zero. Every eigenvector at that pole is therefore perpendicular to $`\mathbf1`$. The same interlacing and the trace bound give $`w_j\le\varepsilon`$ for every tail color $`j`$, whose largest weight is at most the second largest absolute negative eigenvalue, itself at most $`\varepsilon`$.

Write $`J_{\mathrm{tail}}`$ for the set of tail color indices. The secular equations at $`1`$ and $`-t`$ yield

```math
1-xy=(1+x)(1+y)\sum_{j\in J_{\mathrm{tail}}}\frac{w_j}{1+w_j},
 \qquad
 t^2-xy=(x-t)(t-y)\sum_{j\in J_{\mathrm{tail}}}\frac{w_j}{t-w_j}.
```

Their difference shows that $`1-t^2\le R(2+t+1/t)`$, hence $`R\ge t\varepsilon/(1+t)`$. In detail, the first tail sum is at most $`R`$, the second at least $`R/t`$, and the coefficient obtained upon subtraction is $`1+t+xy(1+1/t)\le2+t+1/t`$.

Let $`B_{\mathrm{small}}=B_0-c_t`$. The vector left after removing the Perron and $`-t`$ projections of $`\mathbf1`$ has on a tail color of weight $`w_j`$ the coordinate

```math
1-\frac{C}{1+w_j}+\frac{c_t}{t-w_j}
 \ \le\ 1-\frac{1+t^2}{2-t}
      +c_t\left(\frac1{2t-1}-\frac{t}{2-t}\right).
```

Here the eigenvectors at nonpole eigenvalues $`\xi`$ have entries proportional to $`1/(w_i+\xi)`$, and $`\sum_i w_i/(w_i+\xi)=1`$. Thus the projections have precisely the displayed coefficients $`C,c_t`$. Since $`w_j\le\varepsilon`$ and $`C\ge1+t^2+t c_t`$, the bound follows. If the last expression is at most $`-r_0`$ for $`r_0>0`$, the sum of the squares of the residual coordinates with weights $`w_i`$ gives $`B_{\mathrm{small}}\ge Rr_0^2`$.

All terminating decimals in the bounds below are exact.

| Range of $`t`$ | Upper bound on $`c_t`$ | Lower bound on $`r_0`$ | Strict lower bound on $`B_{\mathrm{small}}/\varepsilon`$ | Upper bound on the top deficit divided by $`\varepsilon`$ |
| --- | --- | --- | --- | --- |
| $`(0.90,0.95]`$ | $`2/5`$ | $`26/55`$ | $`0.105`$ | $`0.1116`$ |
| $`(0.95,1)`$ | $`239/380`$ | $`17/25`$ | $`0.225`$ | $`0.376`$ |

The first two bounds on $`c_t`$ use $`c_t\le(f(t)-1-t^2)/t`$, with $`f(t)\le2.17`$ or $`f(t)\le2.5`$. The lower bound on the magnitude of the tail residual uses the left endpoint in $`(1+t^2)/(2-t)-1`$, an increasing function, and in $`1/(2t-1)-t/(2-t)`$, a decreasing function. Multiplying the square of that bound by $`t/(1+t)`$ gives the fourth column. For the final column, the negative part of the top diagonal coefficient times $`c_t`$ is at most

```math
\varepsilon(1+t^3)(1+t^9)\frac{(f(t)-1-t^2)^2}{4t}.
```

This follows by maximizing $`c_t(f(t)-1-t^2-tc_t)`$ as a quadratic in $`c_t`$. In the first interval $`(1+t^3)(1+t^9)\lt 3.1`$ and $`f(t)-1-t^2\le0.36`$. In the second interval use $`4`$ and $`0.5975`$, respectively.

All small modes $`u`$ satisfy $`u\le\varepsilon`$. If $`B_{\mathrm{small}}\ge\varepsilon`$, their combined gain from (5) is at least $`[ (1-\varepsilon)/2-\varepsilon^4 ]\varepsilon`$, which exceeds the top deficit in both intervals. If $`B_{\mathrm{small}}\le\varepsilon`$, then $`C-B_0\ge1+t^2-(c_t+1)\varepsilon`$. In the first interval this is at least $`1.67`$, so (5) is greater than $`1.50`$ per unit of $`c_u`$. In the second interval (5) is greater than $`1.72`$, using $`1+t^2\ge1.9025`$, $`c_t\le239/380`$, and $`\varepsilon\le0.05`$. The small-mode gains are therefore greater than $`1.50\cdot0.105\,\varepsilon`$ or $`1.72\cdot0.225\,\varepsilon`$, respectively, both larger than the tabulated deficit. This gives strict positivity in (4) whenever $`c_t>0`$ and $`C\le f(t)`$ for the top mode. In the other unequal-weight cases, positivity follows from (5) for every active small mode and from the strictly positive top coefficient if it is active. At equal weights all $`c_t=0`$ and (4) vanishes. This establishes (1) for all positive weights.
