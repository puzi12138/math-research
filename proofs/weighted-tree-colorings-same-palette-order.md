# An absolute order bound for a failure at the original color weights

**English** · [简体中文](weighted-tree-colorings-same-palette-order.zh-CN.md) · [Overview](weighted-tree-colorings.md)

Let $`q\ge3`$ colors have positive real weights $`w_1,\ldots,w_q`$. Let $`Z_T`$ be the sum over all proper colorings of a tree, with a coloring weighted by the product of its vertex weights. Write $`P_n`$ for the path on $`n`$ vertices.

**Theorem.** Fix the entire palette, including its multiplicities. If a tree satisfies $`Z_T\lt Z_{P_{|T|}}`$, then a tree on at most $`10^{270}`$ vertices satisfies the same strict reverse inequality at these weights. If the weights are unequal and a nonpath satisfies $`Z_T\le Z_{P_{|T|}}`$, then a nonpath on at most $`10^{270}`$ vertices satisfies that nonpositive comparison at these weights. The order bound is independent of the number and multiplicities of the colors. The theorem gives a reduction. The resulting comparisons have not been evaluated. The [companion proof](weighted-tree-colorings-unrestricted-decision.md) bounds the number of colors needed to test all palettes.

We invoke the previously established [absolute leaf bound and boundary theorems](weighted-tree-colorings-finite-decision.md). Set

```math
 L=10^{82},\qquad B=10^{20},\qquad \varepsilon _0=10^{-67},\qquad D=10^{186}.
```

If either kind of failure exists, choose one of minimum order at its original palette, and call it $`T`$. The cited results give fewer than $`L`$ leaves. Upon scaling the total of the nondominant weights to one, the largest weight is $`M\in(1,B)`$. The remaining weights $`s_j`$ satisfy $`\sum_j s_j=1`$ and $`\max_j s_j\lt 1/(1+\varepsilon _0)`$. These are the only prior restrictions needed below. Scaling every weight multiplies the tree and its comparison path by the same constant to the power $`n`$.

## 1. The longest segment in a minimum witness

A segment is a maximal path whose internal vertices have degree two and whose endpoints have other degrees. If one segment has length $`d`$ and all the other edges number $`e`$, then

```math
 d\le e+1.                                                     \tag{1}
```

This assertion holds at any positive unequal palette for a minimum witness, independently of the boundary estimates. To prove it, divide the weights by the Perron eigenvalue of $`A_{ij}=w_j\mathbf1_{i\ne j}`$, so the transfer has Perron eigenvalue one. Denote the resulting weights by $`v_i`$, and put $`\mu=\sum_i v_i\delta_{v_i}`$. A function of the color weight transforms by

```math
 (Af)(x)=\mu(f)-xf(x).
```

For a rooted tree $`H`$, define $`F_H(x)`$ as the sum with root color of weight $`x`$ fixed, excluding its root weight. Initially $`F_{\{r\}}=1`$. At a vertex with child trees $`U`$, multiply the factors $`AF_U`$. Thus $`F_H`$ is a polynomial of degree $`|E(H)|`$ with leading coefficient $`(-1)^{|E(H)|}`$. Let $`M_a=A^a1`$.

The segment joins two rooted pieces with functions $`F,G`$ and edge counts $`a,b`$, where $`a+b=e`$. The gap for a segment of length $`d`$ at normalized weights equals

```math
 \Delta_d=\langle F,A^dG\rangle_\mu-\langle M_a,A^d M_b\rangle_\mu.
```

For polynomials define

```math
 Qf(h)=f(h)+\int\frac{f(x)-f(h)}{x-h}\,d\mu(x),
```

where the diagonal value of the difference quotient is $`f'(h)`$. Since $`Q(xf)=\mu(f)+hQf`$, we have $`Q(Af)=-hQf`$ and $`QM_a(h)=(-h)^a`$. The leading coefficients of $`QF,QG`$ agree with those of $`F,G`$. In particular

```math
 b_0(h)=QF(h)QG(h)-(-h)^{a+b}
```

has degree at most $`e-1`$ when it is nonzero. A nonpath has $`e\gt 0`$.

On the space of functions constant within each group of equal colors, $`A`$ is self-adjoint for $`\mu`$. On the full physical color space its symmetric conjugate is $`zz^{\mathsf T}-\mathrm{diag}(v_i)`$, with $`z_i=\sqrt{v_i}`$. It has one positive eigenvalue, every remaining eigenvalue is strictly negative, and their magnitudes sum to one by its zero trace. Indeed it is negative definite on $`z^\perp`$, and its Perron eigenvalue is positive. Each grouped eigenvalue $`-h\lt 0`$ has an eigenfunction proportional to $`(x-h)^{-1}`$, and $`\int (x-h)^{-1}d\mu=1`$. To see this, the eigenvalue equation is $`(x-h)f(x)=\mu(f)`$. An atom at $`h`$ would force $`\mu(f)=0`$ and support confined to this one atom, an impossibility for an eigenfunction. Consequently each grouped eigenvalue is simple and the projection of the constant function onto it is nonzero. The ratio of the projections of $`F`$ and the constant function $`{\bf1}`$ is $`QF(h)`$, by the secular equation. Thus the scalar coefficient of $`(-h)^d`$ in $`\Delta_d`$ has the sign of $`b_0(h)`$. The other color eigenspaces, within groups of equal weights, do not contribute.

Scan the grouped magnitudes $`h`$ in decreasing order and omit zeros of $`b_0`$. With $`j`$ magnitudes already selected, select the current $`h`$ exactly when $`(-1)^{d+j}b_0(h)\lt 0`$. Starting with the second selection, each selection requires a change of sign of $`b_0`$ since the preceding selection. Consequently at most $`\deg b_0+1\le e`$ magnitudes are selected. If $`b_0\equiv0`$, select none. Call the selected magnitudes $`t_1,\ldots,t_k`$, and put

```math
 p(z)=(z-1)\prod_{i=1}^k(z+t_i)=z^r-\sum_{j=1}^{r}c_jz^{r-j},\qquad r=k+1\le e+1.
```

Write $`E_j`$ for the elementary symmetric functions of the selected magnitudes, with $`E_0=1,E_{k+1}=0`$. Then $`c_j=E_{j-1}-E_j\ge0`$, since $`\sum t_i\le1`$ gives $`jE_j\le E_{j-1}\sum t_i`$. In particular $`c_r=E_k\gt 0`$, also for $`k=0`$. At an unselected $`h`$ with $`j`$ selected magnitudes above it, the sign of $`(-h)^{d-r}p(-h)`$ is $`(-1)^{d+j}`$. At selected modes and at the Perron eigenvalue the polynomial vanishes. By construction, for $`d\ge r`$, summing the spectral contributions gives the exact inequality

```math
 \Delta_d\ \ge\ \sum_{j=1}^{r}c_j\Delta_{d-j}.               \tag{2}
```

If $`d\ge e+2`$, every shorter segment on the right has positive length, so its tree is a smaller nonpath with the same suppressed shape. All the gaps are nonnegative in the strict reverse test. In the nonpositive test all are strictly positive, and $`c_r\gt 0`$. Both contradict minimality, proving (1).

## 2. A uniform estimate for a long segment

Use the weights $`w=(M,s_2,\ldots,s_q)`$ with residual sum one and let $`\lambda`$ be their Perron eigenvalue. The symmetric transfer has entries $`H_{ij}=\sqrt{w_iw_j}\mathbf1_{i\ne j}`$. The block consisting of the dominant-to-residual edges has largest eigenvalue $`\sqrt M`$, and the residual block is entrywise nonnegative with operator norm at most one. Thus $`\sqrt M\le\lambda\le1+\sqrt M\le K=1+\sqrt B`$. Write

```math
 v_i=w_i/\lambda,\quad p_i=(1+v_i)^{-1},\quad a_i=v_ip_i,
 \quad J=\sum_i v_i p_i^2,\quad \pi_i=v_i p_i^2/J.
```

The Perron equation gives $`\sum_i a_i=1`$, $`p_i=1-a_i`$ and $`0\lt J\le1`$. The normalized transfer $`A_{ij}=v_j\mathbf1_{i\ne j}`$ has $`Ap=p`$. Its reversible Markov conjugate is $`P_{ij}=a_j/p_i`$ for $`i\ne j`$, $`P_{ii}=0`$, with stationary law $`\pi`$.

For every $`d\ge D`$ we shall use the entrywise estimate

```math
 (1-\xi)\,p_i v_j p_j/J\ \le\ (A^d)_{ij}\ \le\  (1+\xi)\,p_i v_j p_j/J,\qquad \xi=10^{-166L}.               \tag{3}
```

Here are the constants. Put $`\rho=1-\sum_{j\ge2}s_j^2\gt \varepsilon _0/2`$ and $`u_i=\sqrt{w_i}/[(\lambda+w_i)\sqrt{J_0}]`$, where $`J_0=\sum_iw_i/(\lambda+w_i)^2`$. The expression for a three-edge transfer gives $`(H^3)_{ij}\ge(\rho/2)\sqrt{w_iw_j}`$. For two dominant endpoints use an ordered pair of distinct residual colors in the interior. For one dominant endpoint put the dominant color at the other allowed interior site, giving $`M`$. For two residual endpoints use an interior dominant color followed by a residual color different from the final color $`j`$, giving $`M(1-s_j)\ge\rho/2`$. Since $`J_0\lambda^2\ge1/4`$ from the residual weights, $`(H/\lambda)^3\ge\kappa uu^{\mathsf T}`$ entrywise, where $`\kappa=\varepsilon_0/(16K^3)\gt 10^{-100}`$. Equivalently $`P^3_{ij}\ge\kappa\pi_j`$. Removing this stationary part and dividing by $`1-\kappa`$ leaves a stochastic operator. All non-Perron normalized eigenvalues have modulus at most $`\eta=(1-\kappa)^{1/3}`$.

The spectral remainder of $`(H/\lambda)^d`$ at $`i,j`$ has absolute value at most $`\|(H/\lambda)e_i\|\,\|(H/\lambda)e_j\|\eta^{d-2}`$. These squared column norms are at most $`2w_i,2w_j`$, respectively, because $`\lambda^2\ge M`$. Also $`J_0\le2`$. Dividing by $`u_i u_j`$ gives a relative error at most $`C\eta^{d-2}`$, with $`C=4(B+K)^2\lt 10^{42}`$. Similarity gives the same relative error for $`A^d`$ and its Perron projection. At $`D=10^{186}`$, $`(D-2)\kappa/3\gt 10^{85}`$, while $`(166L+42)\log 10\lt 4\cdot10^{84}`$. This proves (3).

## 3. A component with at least two cut ends has a uniform gain

Cut a collection of segments of $`T`$ by removing their edges and internal vertices. Retain the endpoints and place one mark at each endpoint of every cut segment. Marks at the same vertex count with multiplicity. A component $`H'`$ of the remaining forest with $`k`$ marks has the weighted value

```math
 B(H')=\sum_{\sigma\ \mathrm{proper}}\prod_{z\in H'}v_{\sigma(z)}
                      \prod_{r\ \mathrm{marked}}p_{\sigma(r)}.
```

For every component with $`k\ge2`$,

```math
 \frac{B(H')}{J^{k-1}}\ge1+\delta,\qquad
 \delta=\tfrac12 h_0^2 A_0^{L+3} W^{-(4L+3)}\gt 10^{-165L},    \tag{4}
```

where

```math
 W=1+B,\qquad u=\frac{\varepsilon _0}{1+\varepsilon _0},\qquad
 A_0=\frac{u}{K+1},\qquad h_0=\frac{u}{B+K}.
```

Indeed, root $`H'`$ at any vertex, draw its label from $`\pi`$, and draw each child's label from the corresponding row of $`P`$ independently given its parent. For each vertex $`z`$ put $`\alpha_z=\deg_{H'}(z)+\#\{\text{marks at }z\}-2`$. The tree law of a proper labeling is $`J^{-1}\prod_zv_{\sigma(z)}p_{\sigma(z)}^{2-\deg_{H'}(z)}`$, including when the component has just one vertex. Consequently, with $`X=\sum_z\alpha_z\log p_{\sigma(z)}`$,

```math
 \frac{B(H')}{J^{k-1}}
 =\exp\big((k-2)[\mathbb E_\pi\log p-\log J]\big)\,\mathbb E e^{X-\mathbb E X}.
```

The quantity in square brackets is the relative entropy of $`\pi`$ with respect to the law $`a`$, since $`\pi_i/a_i=p_i/J`$, and hence is nonnegative. We show a strict quantitative Jensen gain in the other factor.

There is a vertex $`z`$ with $`\alpha_z\ne0`$. Take any endpoint of a cut segment in $`H'`$. Its original degree is one or at least three, and $`\alpha_z=\deg_T(z)-2`$. In fact the same charge identity holds at every retained vertex. Thus $`\sum_{z\in H'}|\alpha_z|\le2L`$, from the original leaf count and the identity $`\sum_{\deg_T(z)\ge3}(\deg_T(z)-2)=|\{\text{leaves}\}|-2`$. In particular $`|X-\mathbb E X|\le2L\log W`$, since $`W^{-1}\le p_i\le1`$.

Split the residual colors into disjoint sets $`I,J_1`$, each having original weight at least $`u`$. If one residual color has weight at least $`u`$, it has weight at most $`1-u`$ and can be taken alone. Otherwise add colors until $`u`$ is reached, using less than $`2u\le1-u`$. The three sets $`I,J_1,\{1\}`$ each have $`a`$-mass at least $`A_0`$, and hence $`\pi`$-mass at least $`A_0/W`$. For $`j\in J_1`$ the difference $`\log(p_j/p_1)=\log[(\lambda+M)/(\lambda+s_j)]`$ is at least $`(M-s_j)/(\lambda+M)\ge h_0`$.

Let $`d=\deg_{H'}z\le L`$, and let $`E`$ be the event that every neighbor of $`z`$ takes a color in $`I`$. Rooting the stationary chain at $`z`$ shows $`\Pr(E)\ge\pi_1[a(I)/p_1]^d\ge A_0^{L+1}/W`$. Conditional on the labels at all vertices except $`z`$, its distribution is proportional to $`\pi_i p_i^{-d}`$ on colors different from all its neighbors. On $`E`$ both color 1 and every color in $`J_1`$ are available. The normalizing sum is at most $`W^d`$. Thus each of these two disjoint sets has conditional probability at least $`A_0 W^{-(L+1)}`$. The conditional variance of $`\log p_{\sigma(z)}`$ is at least the product of these probabilities times $`h_0^2`$. By total variance and $`|\alpha_z|\ge1`$,

```math
 \mathrm{Var}(X)\ge h_0^2 A_0^{L+3}W^{-(2L+3)}.
```

For $`|t|\le2L\log W`$, Taylor's inequality gives $`e^t\ge1+t+W^{-2L}t^2/2`$. This proves the first inequality in (4). For its numerical bound, $`W\lt 10^{21},\ A_0\gt 10^{-80},\ h_0\gt 10^{-90}`$. The total negative exponent is at most $`164L+484\lt 165L`$.

## 4. Two long segments contradict minimality

Suppose there are at least two segments of length at least $`D`$. Cut all such segments, say $`m\ge2`$. Their components form the vertices of a tree whose $`m`$ edges are the cuts. Every component has at least one mark, and at least one has two or more. There are at most $`2L-3`$ segments since a tree with $`\ell`$ leaves has at most $`\ell-2`$ branching vertices.

For a component $`H'`$ with just one mark, append a fresh path of $`D`$ edges at that mark. The resulting tree is smaller than $`T`$ because at least $`2D`$ edges of $`T`$ are outside $`H'`$. Hence its partition function is at least that of its path of the same order. By (3) its normalized value is at most $`(1+\xi)B(H')/J`$. The path value is at least $`(1-\xi)/J`$ since its length is at least $`D`$ and $`\sum_i v_i p_i=1`$. We have proved

```math
 B(H')\ge\frac{1-\xi}{1+\xi}\qquad(k=1).                      \tag{5}
```

Orient the cut segments from the component nearer any chosen root component toward its child components. Substituting the Perron kernel $`p_i v_j p_j/J`$ for a long transfer counts the child endpoint weight $`v_j`$ and leaves a factor $`p`$ at each marked endpoint. With the original weights in every component counted once, the resulting total is $`J^{-m}\prod_{H'} B(H')`$. All factors are positive. Thus (3) bounds the original normalized partition function below by $`(1-\xi)^m J^{-m}\prod B(H')`$. The normalized comparator of the same total order is at most $`(1+\xi)/J`$. Since $`\sum_{H'}(k(H')-1)=m-1`$, equations (4) and (5) give

```math
 \frac{Z_T}{Z_{P_{|T|}}}\ \ge\ (1+\delta)\frac{(1-\xi)^m}{1+\xi}
       \left(\frac{1-\xi}{1+\xi}\right)^{m+1}\gt 1.
```

For the last step the combined logarithmic cost is at most $`(5m+4)\xi\le12L\xi`$. From $`0\lt \delta\le1`$ and (4), $`\xi\lt \delta/[64(L+1)]`$ and $`\log(1+\delta)\ge\delta/2`$. This contradicts the choice of $`T`$.

At most one segment of $`T`$ can therefore have length at least $`D`$. If there is one, its length is at most one plus the sum of the remaining lengths by (1). The same counting bound holds if there is none, by using any longest segment. Hence

```math
 |T|\le 2+2(2L-4)(D-1)\lt 4\cdot10^{268}\lt 10^{270}.
```

All shorter comparisons in this argument use the same original palette. Equal positive weights give the same value $`q(q-1)^{n-1}w^n`$ on every tree, as follows by rooting the tree and successively coloring its vertices.
