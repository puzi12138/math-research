# Path comparison with three different subdivision lengths

**English** · [简体中文](weighted-tree-colorings-three-layers.zh-CN.md) · [Diameter-six theorem](weighted-tree-colorings-diameter-six.md) · [Overview](weighted-tree-colorings.md)

Assign a positive real weight to each of $`q\ge3`$ colors, allowing repeated weights. A proper coloring has weight equal to the product of its vertex-color weights. Write $`Z_T`$ for the sum of these products, and $`P_n`$ for the path on $`n`$ vertices.

**Theorem 1.** Start with a tree whose chosen root is at distance at most three from every vertex. Let $`r,s,t`$ be its numbers of vertices at depths one, two and three. Replace all edges entering the first layer by paths of length $`a`$, those entering the second by paths of length $`b`$, and those entering the third by paths of length $`c`$. For any three positive odd integers $`a,b,c`$, the resulting tree $`T`$ satisfies $`Z_T\ge Z_{P_{\lvert T\rvert }}`$. The comparison is strict at unequal weights on every nonpath. The numbers of children of vertices in a layer can differ.

For any root, choose the lengths independently, using a separate finitely supported law on positive odd integers for each layer. If $`L`$ denotes the sum of all sampled lengths, then $`\mathbb E Z_T\ge\mathbb E Z_{P_{L+1}}`$, strictly under the same hypotheses. The path on the right has the order of the sampled tree. For a path base equality holds for every palette. At common weight $`w`$, each realized tree has value $`q(q-1)^Lw^{L+1}`$. The isolated vertex is immediate.

For an explicit odd-order diameter-seven family, take $`m\ge2`$ neighbors of the root with two leaf children each, plus one more neighbor leading to a vertex at depth two. Give that vertex $`m+2`$ children, and choose lengths $`(1,1,3)`$. The resulting tree has $`6m+9`$ vertices and bipartition sizes $`3m+5,3m+4`$. A leaf in a two-leaf branch and a leaf on a length-three arm are seven edges apart. The branching root is adjacent to branching vertices, so a common subdivision length greater than one is impossible.

**Theorem 2.** Let the successive nonempty distance layers from a root have widths $`r`$ for $`a`$ consecutive layers, $`s`$ for $`b`$ layers and $`t`$ for $`c`$ layers. Suppose $`2\le r\le s\le t`$ and $`a,b,c`$ are positive odd integers. Then the same deterministic strict comparison holds. Inside every constant-width block, vertices may branch or terminate at any depth. There are no restrictions on their degrees beyond the layer counts.

For instance, the widths $`2,\underbrace{3,\ldots,3}_{2m+1},5`$ give order $`6m+11`$ and bipartition sizes $`3m+7,3m+4`$. For $`m\ge3`$ these lie outside the criterion $`4A\ge5B+2`$ for classes $`A\ge B`$. Two vertices can continue on separate branches to the outermost layer, giving diameter $`4m+6`$. Within the width-three block, two continuing branches can at every step have two and one children while the third vertex terminates. This gives examples with unbounded branching counts.

## Three commuting transfers

Divide the weights by their Perron root and write $`A_{ij}=w_j{\bf1}_{i\ne j}`$ for the normalized transfer. Use $`\int f=\sum_iw_i f_i`$, $`p_i=(1+w_i)^{-1}`$, $`Ap=p,\ \int p=1,\ C=1/\int p^2`$. Write $`S_i`$ for three probability mixtures of positive odd powers of $`A`$. They commute and have Perron eigenvalue one. On the group-constant eigenspace of $`A`$ with eigenvalue $`-u,\ 0\lt u\lt 1`$, let the respective eigenvalues be $`-\sigma_i(u)`$, where $`0\lt \sigma_i(u)\lt 1`$. Write $`b_u`$ for the squared norm of the projection of $`{\bf1}`$ onto this space. At unequal weights at least one is positive. The path mass for an ordered list containing $`i,j,k`$ transfers of the three types is

```math
P(i,j,k)=\int S_1^iS_2^jS_3^k{\bf1}
 =C+(-1)^{i+j+k}\sum_u b_u\,\sigma_1(u)^i\sigma_2(u)^j\sigma_3(u)^k .
```

It is below $`C`$ at odd parity and decreases among coordinatewise increasing even-parity triples. The transfer is self-adjoint for the inner product $`\langle f,g\rangle=\int fg`$. [Spectral decomposition and odd transfers](weighted-tree-colorings-diameter-six.md#odd-lengths-on-the-edges)

Put $`x=S_1{\bf1},\ y=S_1S_2{\bf1},\ v=S_1S_2S_3{\bf1},\ Y=v/x`$. Set $`c_0=e_2(w)`$, and let $`\theta=(\mathbb E c_0^{B/2})(\mathbb E c_0^{D/2})`$, where $`B,D`$ have the length laws used in $`S_2,S_3`$. Then $`0\lt \sigma_2(u)\sigma_3(u)\lt \theta\lt 1`$, since $`u^2\lt c_0\lt 1`$. The residual $`R=(v-\theta x)/(1-\theta)`$ is positive and nonincreasing in color weight. Indeed the unnormalized residual averages, over lengths $`l,B,D`$, vectors of the form

```math
A^{l-1}\sum_{j=0}^{m-1}c_0^j A^{2(m-1-j)}(A^3-c_0 A){\bf1},
 \qquad m=(B+D)/2 .
```

The last vector is positive and nonincreasing, and every other power is even and preserves this order on nonnegative vectors. The residual's multiplier on $`-u`$ is $`\rho=\sigma_1(\theta-\sigma_2\sigma_3)/(1-\theta)\gt 0`$, and its Perron multiplier is one. The vectors $`x,y,v`$ are positive mixtures of path messages and strictly decrease across unequal weights.

## Three estimates at integer exponents

For $`j=0,1,2`$ one has

**(1)**

```math
\int x^j y^h Y^z \ \ge\ P(j+h,h+z,z).
```

The ranges used here are $`h,z\ge0`$ at $`j=2`$, $`h\ge1,z\ge1`$ at $`j=1`$, and $`h\ge2,z\ge1`$ at $`j=0`$. At unequal weights (1) is strict for $`j=0`$, for $`j=2`$ if $`h\ge1`$ or $`z\ge3`$, and for $`j=1`$ if $`h\ge2`$ or $`z\ge2`$.

Here are the kernel details needed to apply the radius-three argument with three different transfers. Put $`Q=S_1S_2`$, which is positive semidefinite, and expand $`Y=\theta+(1-\theta)R/x`$ binomially. For every nonnegative reversible kernel $`J`$ with row sum $`J{\bf1}`$,

```math
\int (J{\bf1})fg-\langle f,Jg\rangle
 =\tfrac12\sum_{ij}w_iJ_{ij}(f_i-f_j)(g_i-g_j).
```

This joins arms with ordered remaining factors. Products of the kernels in use commute and their row sums are mixtures of path messages, so the identity can be repeated.

For $`j=2`$ the terms at $`k=0,1,2`$, before their binomial coefficients, are at least $`\langle x,Q^h x\rangle,\ \langle R,Q^h x\rangle,\ \langle R,Q^hR\rangle`$, respectively. Join the ordinary arms, keeping the indicated residuals, and use the square form for the last term. The first inequality is strict if $`h\ge1`$, since the original integral is that of a spider with two $`S_1`$ arms and $`h`$ arms with transfer $`Q`$; it has at least three positive-length arms for every mixture draw.

For $`k\ge3`$, $`\int x^{2-k}y^h R^k\ge C`$. To see the required bounds, let $`J_m=\int y^m R^2,\ L=\int p y R\ge1`$ by association under $`wp`$. The vector $`2Cp-x`$ is nonnegative and nonincreasing. This follows by averaging $`A^{l-1}(2Cp-A{\bf1})`$; the starting vector decreases with color weight and is positive. [Order of the starting vector](weighted-tree-colorings-diameter-five-all.md#paying-for-the-higher-powers) · [Positivity and even-power propagation](weighted-tree-colorings-diameter-six.md#odd-lengths-on-the-edges) With $`H=2Cp-x`$, the identity above gives

```math
\int H y R\ge\langle H,Q R\rangle=2C-\langle S_1^2S_2{\bf1},R\rangle\gt C .
```

The final inner product is below $`C`$ since its two negative-mode multipliers have opposite signs. Hence $`\int xyR\lt CL^2`$, and $`\int xR\lt C`$ for the same spectral reason. For integers $`m\ge2`$, joining the other $`m-2`$ arms with $`(yR)^2`$ retained gives $`J_m\ge\langle yR,Q^{m-2}(yR)\rangle\ge CL^2`$. For $`0\le m\le1`$, $`J_m\ge C`$ by Cauchy–Schwarz, $`\int pR=1`$, and $`C\int p^2/y\le1`$. The last inequality follows directly from the quadratic-form order $`\operatorname{diag}(y)\succeq Q\succeq C\lvert p\rangle\langle p\rvert`$, the first step being the square form. Here the rank-one operator uses the weighted inner product. Fractional exponents follow from Jensen under $`Cw_ip_i^2`$.

If $`h\le k-1`$, take $`m=h/(k-1)`$; Hölder gives $`\int x^{2-k}y^hR^k\ge J_m^{k-1}/(\int xR)^{k-2}\gt C`$. Otherwise put $`m=\lceil h/(k-1)\rceil`$ and $`b=((k-1)m-h)/(k-2)\in[0,1]`$. Use $`J_m^{k-1}/(\int xRy^b)^{k-2}`$, with $`\int xRy^b\lt CL^2`$ by log convexity. This proves the claimed bound. For each mode the low three terms are the order-two Taylor upper bound for $`(\sigma_2\sigma_3)^z`$ expanded about $`\theta`$, multiplied by $`\sigma_1^2(\sigma_1\sigma_2)^h`$. Indeed the three respective coefficients relative to this factor are $`1,-u_0,u_0^2`$ with $`u_0=(\theta-\sigma_2\sigma_3)/(1-\theta)`$. For $`z\lt 2`$ the truncated binomial expansion is exact. The Perron terms sum to $`C`$. This proves (1) at $`j=2`$.

For $`j=1`$, retain the first two terms by arm joining, with bounds $`\langle x,Q^h{\bf1}\rangle,\ \langle R,Q^h{\bf1}\rangle`$. For $`k\ge2`$ set $`m=\lceil h/k\rceil,\ b=(km-h)/(k-1)\in[0,1]`$. The $`k`$-th term is at least $`(\int y^mR)^k/(\int xy^b)^{k-1}\gt C`$: its numerator base is at least $`\langle R,Q^m{\bf1}\rangle\ge C`$, and its denominator base is below $`C`$ using $`\int x,\int xy\lt C`$. On each negative mode the linear Taylor lower bound is multiplied by the negative factor $`-\sigma_1(\sigma_1\sigma_2)^h`$, giving the required direction. A nonpath spider makes the $`k=0`$ bound strict when $`h\ge2`$.

For $`j=0`$ we use $`\int p x/R\le1`$. Each active eigenfunction $`e_u(i)=1/(w_i-u)`$ has $`\int pe_u=0`$. Its positive part occurs above its negative part in color weight. Thus $`\int p e_u/R\ge0`$, since $`1/R`$ is nondecreasing. The coefficient of $`e_u`$ in $`v-x`$ is $`b_u\sigma_1(1-\sigma_2\sigma_3)\gt 0`$, proving the bound. For $`k\ge1,\ h\ge k+2`$, Hölder under $`wp`$ gives $`\int p\,y^{h/2}(R/x)^{k/2}\ge(\int p y^{h/(k+2)})^{1+k/2}/(\int p x/R)^{k/2}\ge1`$; squaring by Cauchy–Schwarz gives the term at least $`C`$. If $`2\le h\le k+1`$, multiply the integrand by one copy of $`xR`$, $`k+1-h`$ copies of $`xy`$ and $`h-2`$ copies of $`x`$. Each auxiliary integral is below $`C`$, and the product becomes $`(yR)^{k+1}`$ with $`\int yR\gt C`$. For $`k=0`$ retain $`\int y^h\ge\int Q^h{\bf1}`$. Its negative-mode contribution after binomial weighting is $`\theta^z(\sigma_1\sigma_2)^h\gt (\sigma_2\sigma_3)^z(\sigma_1\sigma_2)^h`$. This proves strictness.

## Returning to the tree

First suppose $`r,s\ge2,\ t\ge1`$. The other layer counts are treated at the end of this section.

At a second-layer vertex of outdegree $`k`$, row Jensen bounds its contribution at the parent by $`(S_2{\bf1})^{1-k}(S_2S_3{\bf1})^k`$. If the parent has $`m`$ children and $`n`$ grandchildren, its contribution at the root is at least $`x^{1-m}y^{m-n}v^n`$. For $`n\le m`$ apply association and Jensen on an $`S_1`$ row. For $`n\gt m\ge1`$ first use Hölder to move the $`n-m`$ denominator factors to their row averages, then Jensen with $`n/(n-m+1)\ge1`$. For $`m=n=0`$ the factor equals $`x`$. Multiplication gives the full bound $`\int x^{1+d}y^{r-1-d}Y^t`$ with $`d=r-s+t-1`$.

If $`d=0`$, use (1) at $`j=1,\ h=r-1,\ z=t`$. For $`d\ne0`$ put

```math
m=\lvert d\rvert ,\ j=1+\operatorname{sign}(d),\ h=\lceil(r-1)/m\rceil-\operatorname{sign}(d),\ z=\lceil t/m\rceil.
```

 At $`m=1`$ the seed equals the full integral. Otherwise the seed exponent triple is $`1/m`$ times the full triple plus $`1-1/m`$ times $`(1,\eta,\xi)`$ with $`\eta=(mh-r+1+d)/(m-1)`$, $`\xi=(mz-t)/(m-1)`$ in $`[0,1]`$. The four corner integrals are below $`C`$: they are the masses for the odd triples $`(1,0,0),(2,1,0),(1,1,1),(2,2,1)`$. Thus the auxiliary integral is below $`C`$, while the even seed is above $`C`$, and Hölder gives a strict gain. The linear map $`(j,h,z)\mapsto(j+h,h+z,z)`$ sends full exponents to $`(r,s,t)`$ and every auxiliary count is coordinatewise at most $`(2,2,1)\le(r,s,t)`$. The seed's even path moment is consequently at least the target for either parity.

At $`d=0`$ or $`m=1`$, any nonroot branching at greatest depth makes its transfer strict in at least one row: it has two genuine path children, both strictly decreasing messages, and a third color's row sees two unequal weights. At depth two use strict row Jensen. At depth one use strict association or Jensen because its children have at most one child each. A positive coordinate survives propagation and integration. If only the root branches the tree is a spider for each realization of the lengths. Paths and equal palettes give equality. Finally for original weights with Perron root $`\lambda`$, tilt each layer law $`\mu_i(l)`$ to $`\mu_i(l)\lambda^l/\sum_d\mu_i(d)\lambda^d`$ before forming $`S_i`$. Both expected totals acquire the same factor $`\lambda\prod_i(\sum_d\mu_i(d)\lambda^d)^{n_i}`$, $`n_i=r,s,t`$, by conditioning on the original vertices.

If $`s=1,\ t\gt 0`$, only the root and the single depth-two vertex can branch. Their distance is the sum of two odd lengths, hence even; the spider and even-connector theorems apply to each realization. If $`s=t=0`$, every realization is a spider or path. If $`t=0,\ s\gt 0`$, the row estimate is $`\int x^{r-s}y^s`$. When $`s\le r`$, joining the $`r-s`$ arms of type $`S_1`$ and $`s`$ arms of type $`Q`$ gives $`P(r,s,0)`$, strictly when there are at least three arms. With $`r=2`$ a nonpath must branch below the root, making the preceding row Jensen strict. For $`s\gt r`$, put $`m=s-r,\ h=\lceil s/(m+1)\rceil,\ b'=((m+1)h-s)/m`$. Hölder gives the lower bound $`(\int y^h)^{m+1}/(\int xy^{b'})^m\gt P(h,h,0)`$, because $`\int y^h\ge P(h,h,0)\gt C`$ while the denominator base is below $`C`$. Since $`h\le r\le s`$, this exceeds the target or gives a strict gain over it. [Even connectors](weighted-tree-colorings-branch-parity.md)

## A root of degree one and fixed lengths

Use $`M_j=A^j{\bf1}`$ and $`N_j=\int M_j`$, counting path length in edges. Assume the weights are unequal. When the root is a leaf, the first path of length $`a`$ ends at a vertex with $`s`$ outgoing paths of length $`b`$. At their far ends the numbers of $`c`$-arms are $`k_1,\ldots,k_s`$, of total $`t`$. The cases $`s=0`$ and $`t=0`$ give paths or spiders. Otherwise put $`y=M_{b+c}`$ and $`H_u=A^b(M_c^u)`$ for $`u\ge0`$. The tree mass is $`\int M_a\prod_j H_{k_j}`$. Each coordinate of $`H_u`$ is log convex in $`u`$, so replacing two child counts differing by at least two by two closer integers of the same sum decreases or preserves every coordinate of the product.

If $`t\le s`$, integer balancing gives a spider with one arm of length $`a`$, $`s-t`$ arms of length $`b`$ and $`t`$ arms of length $`b+c`$. It is strict when $`s\ge2`$. For $`s=1`$ in this case the original tree is a path.

If $`t\ge2s`$, set $`u=t/s`$. Pointwise log convexity followed by Jensen under $`w_i M_a(i)/N_a`$ gives

```math
Z_T\ \ge\ \int M_aH_u^s\ \ge\ J(u)^s/N_a^{s-1},
 \qquad J(u)=\int M_{a+b}M_c^u .
```

Here $`J(1)=N_{a+b+c}\lt C`$. The three arms $`a+b,c,c`$ give $`J(2)\gt N_{a+b+2c}\gt C`$. Log convexity yields $`J(u)\ge J(2)(J(2)/J(1))^{u-2}`$ for $`u\ge2`$. As $`N_a\lt C`$, this strictly exceeds the required path bound after taking the indicated power: the target has at least $`a+b+2c`$ edges, even moments decrease with their index, and odd moments are below $`C`$.

It remains to consider $`s\lt t\lt 2s`$. Balancing leaves $`\ell=2s-t\ge1`$ arms of length $`b+c`$ and $`k=t-s\ge1`$ branches each consisting of a $`b`$-edge stem ending in two $`c`$-arms. Put $`\Psi(\ell,k)=\int M_a y^\ell H_2^k`$. We first show, for every integer $`h\ge1`$,

**(2)**

```math
\Psi(h,1)\gt N_E,\qquad E=a+b+2c+h(b+c).
```

When $`a\le b`$, shorten only the connector between the two branching vertices from $`b`$ to $`a`$, keeping the lengths of all external arms, including the $`h`$ arms of length $`b+c`$, fixed. The [odd-connector comparison](#increasing-the-length-of-an-odd-connector) shows that the normalized tree-minus-path difference can only decrease under this shortening. Its hypotheses hold because each end has an odd external arm and at least two external arms. On the shortened tree, move one of the two $`c`$-arms from its branching vertex to the free tip of the $`a`$-arm. The old and new factors at the other center compare by

```math
(A^a{\bf1})(A^a M_c^2)\ \ge\ (A^a M_c)^2 .
```

The right side gives a spider with two arms of length $`a+c`$ and $`h`$ of length $`b+c`$. Its strict gain over its own path proves (2).

When $`a\ge b`$, row Cauchy–Schwarz gives $`H_2\ge y^2/M_b`$, strictly in at least one row: $`M_c`$ takes different values at two unequal weights, and a third color sees both in that row. Put $`e=(a-b)/2,\ z=h+2,\ F=y^{z/2}`$. For any nonnegative reversible matrix $`J`$ and any $`g\gt 0`$,

```math
\int (Jg) F^2/g-\langle F,JF\rangle
 =\tfrac12\sum_{ij}w_iJ_{ij}g_i g_j(F_i/g_i-F_j/g_j)^2 .
```

Apply it with $`J=A^{2e}`$ and $`g=M_b`$. Jensen on the normalized rows of $`A^e`$, also valid for $`e=0`$, then gives

```math
\Psi(h,1)\gt \int M_a F^2/M_b
 \ \ge\ \int (A^e F)^2
 \ \ge\ \int M_e^2 (M_{e+b+c}/M_e)^z
 \ \ge\ N_{2e+z(b+c)}=N_E .
```

The last step uses the following reversible-kernel inequality. For an entrywise nonnegative reversible matrix $`J`$ and $`f\gt 0`$, put $`d_i=(Jf)_i/f_i\gt 0`$. The stochastic kernel $`K_{ij}=J_{ij}f_j/(f_i d_i)`$ is stationary under $`\pi_i=w_i f_i^2d_i/\int f^2d`$, by detailed balance. For its stationary chain $`X_0,\ldots,X_z`$, the product of transition probabilities cancels all intermediate $`f`$-factors. Consequently

```math
\langle f,J^zf\rangle
 =\left(\int f^2d\right)\mathbb E_\pi\prod_{i=1}^{z-1}d(X_i)
 \le \int f^2d^z .
```

For $`z\gt 1`$ the inequality is Hölder with $`z-1`$ equal exponents and the common marginal $`\pi`$; $`z=1`$ gives equality. Apply it with $`J=A^{b+c}`$ and $`f=M_e`$.

For $`k=1`$ this proves the desired comparison. For $`k\ge2`$, take $`h=\lceil\ell/k\rceil`$, $`\eta=(kh-\ell)/(k-1)\in[0,1]`$. Log convexity gives $`\Psi(\eta,0)\le\max(N_a,N_{a+b+c})\lt C`$. By Hölder,

```math
\Psi(\ell,k)\ge\frac{\Psi(h,1)^k}{\Psi(\eta,0)^{k-1}}\gt N_E .
```

Indeed $`E`$ is even, $`N_E\gt C`$, and $`E\le a+\ell(b+c)+k(b+2c)`$. This covers both parities of the full target. The argument compares fixed lengths within each layer.

## A root of degree one and three independent length laws

Condition on the single first length $`a`$ under its tilted law. Write $`B=S_2,\ D=S_3,\ f=D{\bf1},\ Q=BD,\ U=Q{\bf1}`$. With the earlier counts the exact mass is $`\int M_a\prod_{j=1}^s B(f^{k_j})`$. Integer balancing still applies. For $`t\le s`$ the balanced mass is an average of spider or path masses. For $`t\ge2s`$ use $`J(v)=\int (B M_a)f^v`$: $`J(1)\lt C`$, and $`J(2)`$ strictly exceeds the even path mass with one middle edge and two last edges, by averaging the three-arm spiders. The same log-convex extrapolation works because the full path has $`s\ge1,\ t\ge2`$. Here and below the path uses the count of each transfer separately. In particular its conditional moment is $`\langle M_a,B^sD^t{\bf1}\rangle`$.

In the intermediate case the single-fork integral is $`\int M_a U^h B(f^2)`$, $`h\ge1`$. Condition on the middle length $`b`$ of this fork alone. Its comparison path has mass

**(3)**

```math
\int A^{a+b}Q^hD^2{\bf1}.
```

If $`h=1`$, the anchor has exactly two degree-three centers, whatever the sampled lengths. The [two-center proof](weighted-tree-colorings-odd-bridge.md) and the even-connector case give strictness for every draw. If $`b\ge a`$, keep all realized exterior lengths fixed and shorten the bridge to $`a`$ as in (2). The two last arms may have different lengths $`c_1,c_2`$: the messages $`M_{c_1},M_{c_2}`$ have nonnegative covariance on each $`A^a`$ row. Moving one of them gives a strict spider comparison. This proves the conditional bound in both cases.

Suppose $`h\ge2`$ and $`b\lt a`$. Put $`g=M_b,\ V=A^bf,\ \theta=c_0^{(a-b)/2},\ R=(M_a-\theta g)/(1-\theta)`$. The even-power factorization used above shows that $`R`$ is positive and nonincreasing. Its Perron multiplier is one and its multiplier on $`-u`$ is $`\rho_u=u^b(\theta-u^{a-b})/(1-\theta)\gt 0`$. Row Cauchy–Schwarz gives $`A^b(f^2)\ge V^2/g`$, so the conditional anchor has lower bound

**(4)**

```math
\theta\int U^h V^2+(1-\theta)I,\qquad
 I=\int (R/g)U^hV^2\ \ge\
 \frac{(\int R V U^{h/2})^2}{\int gR}.
```

For each integer $`n\ge0`$, joining the $`n`$ even-transfer arms $`U`$ and the even-transfer arm $`V`$, with $`R`$ retained, gives

```math
J_n=\int R V U^n\ge\langle R,Q^n A^bD{\bf1}\rangle\ge C .
```

For the joining step one can condition on the sampled lengths of these arms, then apply the reversible difference identity to their nonincreasing products and $`R`$. The last inequality follows from the common sign of the non-Perron multipliers after averaging. Set $`\Delta=C-\int gR`$ and $`X=J_0-C`$. Spectral expansion gives

```math
\Delta=\sum_u b_u\rho_u u^b,\qquad
 X=\sum_u b_u\rho_u u^b\sigma_3(u),\qquad 0\lt X\lt \Delta\lt C .
```

If $`h`$ is even, (4) gives $`I\gt C`$. If $`h=2n+1`$ with $`n\ge1`$, the tangent inequality $`z^{n+1/2}\ge(1+1/(2n))z^n-1/(2n)`$ for $`z\gt 0`$ gives $`\int RV U^{h/2}\ge C-X/(2n)\gt C-\Delta/2`$. Consequently

```math
I\gt \frac{(C-\Delta/2)^2}{C-\Delta}
               =C+\frac{\Delta^2}{4(C-\Delta)}\gt C .
```

The first term of (4) uses a spider with $`h`$ arms of transfer $`Q`$ and two of transfer $`A^bD`$. Write $`K_u=(\sigma_2(u)\sigma_3(u))^h(u^b\sigma_3(u))^2`$. The integral $`\int U^hV^2`$ is at least $`C+\sum_u b_u K_u`$, whereas (3) equals $`C+\sum_u b_u u^{a-b}K_u`$. Since $`\theta\gt u^{a-b}`$, (4) proves the strict conditional comparison.

Average over $`b`$ to obtain the seed path mass with counts $`(1,h+1,h+2)`$, still conditional on $`a`$. In the earlier rounding the auxiliary integral $`\int M_a U^\eta`$ is below $`C`$, by its odd endpoints at $`\eta=0,1`$. The middle and last counts $`h+1,h+2`$ are at most $`\ell+k,\ell+2k`$ on the original tree. Thus the same extrapolation works at either parity. Finally average over the first length and restore the common scale factor. This proves Theorem 1 for all three independent layer laws and every choice of root.

## Constant-width intervals with arbitrary internal branching

For Theorem 2 write $`F_v`$ for the conditional message at $`v`$ excluding its own weight, and $`G_j`$ for the coordinatewise geometric mean of the $`F_v`$ at depth $`j`$. If the widths are $`w_j,w_{j+1}`$, multiplying the tree recursions and applying row Hölder gives $`G_j\ge(AG_{j+1})^{w_{j+1}/w_j}`$, including leaves within a layer. Take $`w_0=1`$. On a constant-width interval the exponent is one. With $`u=t/s\ge1,\ v_*=s/r\ge1`$ the root message is therefore at least $`[A^a((A^b((M_c)^u))^{v_*})]^r`$, where $`A^a`$ acts on the entire powered inner vector. Row Jensen followed by the same denominator Hölder estimate, now with $`uv_*\ge1+(u-1)v_*`$, gives $`x^{r-s}y^{s-t}v^t`$ at the root with $`S_1=A^a,\ S_2=A^b,\ S_3=A^c`$. Apply (1) and the same rounding. The only exceptional seed needing strictness here has $`r=s=t=2`$: indeed $`d=r-1+t-s\ge1`$, and at $`d=1,\ h=0,z\le2`$ all three widths equal two. In this case a nonpath has a deepest nonroot branching vertex, with two genuine path children; the other vertex in its layer is a leaf. Their messages are nonproportional. Row Hölder at the preceding layer is strict in a third-color row containing two distinct weights. This survives to the root, proving Theorem 2.

The same proof permits independent subdivision of each physical edge, with a separate finitely supported law for the edges entering each individual depth. The lengths may be any positive integers provided that the sum along a path through each of the three blocks is odd almost surely. At depth $`j`$ use its length-tilted kernel $`K_j`$, a mixture of powers of $`A`$. The product within each block is a mixture $`S_i`$ of positive odd powers. Each $`K_j`$ occurs with multiplicity $`w_j`$ on the comparison path, giving exactly $`S_1^r S_2^s S_3^t`$. At constant width two, the two descendant path messages at the deepest fork remain mixtures of positive-length path messages and strictly ordered across unequal weights. Each $`K_j`$ has positive off-diagonal entries, so the same third-color row proves strictness. Multiplying both sides by $`\lambda\prod_j(\mathbb E_{\mu_j}\lambda^\ell)^{w_j}`$ gives the comparison in expectation with the path of the sampled order.

## Increasing the length of an odd connector

Take two branching vertices joined by a path of odd length $`d`$. At each end fix at least two exterior arms, including at least one odd-length arm. Their respective total lengths are $`S_F,S_G`$, and $`S=S_F+S_G`$. The following proof uses the original transfer $`A`$ with Perron root $`\lambda`$. Its inner product is $`\langle f,g\rangle_w=\sum_iw_if_ig_i`$. Let $`F,G`$ be the products of the arm messages $`M_\ell=A^\ell{\bf1}`$ at the two ends, and write $`L_r=\langle{\bf1},A^r{\bf1}\rangle_w`$. Thus $`Z_{T_d}=\langle F,A^dG\rangle_w`$ and $`L_{d+S}`$ is its same-order path mass. At unequal weights we prove that $`\lambda^{-d-S}(Z_{T_d}-L_{d+S})`$ increases strictly as $`d`$ runs through the positive odd integers.

Let the distinct weight values be $`u_1\lt \cdots\lt u_s`$. The eigenvector equation for $`-\beta`$ is $`(w_i-\beta)e_i=\sum_j w_j e_j`$. If $`\beta=u_r`$, it forces the weighted sum to be zero and the eigenvector to be supported on the equal-weight group with weight $`u_r`$. Every arm product is constant within that group, so this eigenspace contributes zero here. Otherwise the eigenspace is spanned by $`e_i=(w_i-\beta)^{-1}`$, and the eigenvalue equation is

**(5)**

```math
\sum_i \frac{w_i}{w_i-\beta}=1.
```

The left-hand side is strictly increasing between consecutive poles. On each $`(u_r,u_{r+1})`$ its endpoint limits are $`-\infty,+\infty`$, giving exactly one root. For $`0\lt \beta\lt u_1`$, the sum exceeds one, and for $`\beta\gt u_s`$ it is negative. In particular, for every nonpole negative eigenvalue there are nonempty sets $`J=\{i:w_i\lt \beta\}`$ and $`H=\{i:w_i\gt \beta\}`$, and $`\langle \mathbf1,e\rangle_w=1`$.

For $`i\in J`$ and $`\ell\ge1`$ we claim $`M_\ell(i)\gt \beta^\ell`$. If $`H`$ has at least two colors, a walk alternating between two such colors from the first step proves the claim. Otherwise write $`x`$ for the weight of the only color in $`H`$ and $`R=\sum_{i\in J}w_i`$. The symmetric-form eigenvector $`z_i=\sqrt{w_i}e_i`$ has one positive coordinate at $`H`$ and negative coordinates on $`J`$. The quadratic form on the $`J`$ block is positive because $`\lvert J\rvert \ge2`$ and the off-diagonal entries there are positive. Its cross-block term is bounded below by

```math
-2\sqrt{xR}\,\lvert z_H\rvert \lVert z_J\rVert_2\ge -\sqrt{xR}\lVert z\rVert_2^2.
```

Consequently $`\beta\lt \sqrt{xR}`$. Starting at a color in $`J`$, the walks alternating between the color in $`H`$ and an arbitrary color in $`J`$ contribute $`(xR)^p`$ at length $`2p`$ and $`x(xR)^p`$ at length $`2p+1`$. These quantities exceed $`\beta^\ell`$ for $`\ell\ge1`$.

Write $`F=M_a D`$ with $`a`$ odd and the other factors in $`D`$, and let $`S_F`$ be the total length on that end. The vector $`D`$ is positive and nonincreasing in the weight order. Set $`h_J=\min_{i\in J}D_i`$. For the eigenvector in (5), each summand in $`\langle M_a(D-h_J),e\rangle_w`$ is nonpositive. Thus

```math
\langle F,e\rangle_w\le h_J\langle M_a,e\rangle_w
 =-h_J\beta^a\lt -\beta^{S_F}.
```

The middle identity uses self-adjointness and $`\langle\mathbf1,e\rangle_w=1`$. The last step holds because there is at least one other arm and its message is strictly greater than $`\beta^{\ell}`$ on $`J`$. Apply the same argument to $`G`$, with total length $`S_G`$. For each nonpole negative eigenvalue set $`t_\beta=\beta/\lambda`$, $`D_F=-\lambda^{-S_F}\langle F,e\rangle_w`$, $`D_G=-\lambda^{-S_G}\langle G,e\rangle_w`$, and $`c_\beta=\lVert e\rVert_w^{-2}`$. By (5), $`c_\beta`$ is the squared norm of the projection of $`{\bf1}`$ onto this eigenspace. For odd $`d`$, expansion of both terms gives

**(6)**

```math
\frac{Z_{T_d}-L_{d+S}}{\lambda^{d+S}}
 = C_0-\sum_{\beta} c_\beta t_\beta^d
             \left(D_FD_G-(-1)^S t_\beta^S\right),
```

where $`C_0`$ is the difference of the Perron contributions and is independent of $`d`$. The sum ranges over nonpole negative eigenvalues. Each parenthesis is positive since $`D_FD_G\gt t_\beta^{S_F+S_G}=t_\beta^S`$. At unequal weights the sum has at least one term with $`c_\beta\gt 0`$, and $`0\lt t_\beta\lt 1`$. Increasing $`d`$ by two therefore gives strict growth, as claimed.
