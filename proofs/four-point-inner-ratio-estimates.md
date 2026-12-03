# Conjugate weight bounds and the cutoff 128 for inner steps two and three

**English** · [简体中文](four-point-inner-ratio-estimates.zh-CN.md)

Let $`p,q,d,w`$ be positive integers with $`p\lt q`$ and $`qd\lt w`$. Put $`u=pd,\ v=qd`$ and take $`s,t\gt0`$. Consider the polynomial

```math
P(x)=1+s x^u+t x^v+x^w.
```

Assume that $`B`$ is a polynomial with nonnegative real coefficients, $`B(0)=1`$, and $`C=PB`$ has only zero and one as coefficients.

The constant terms give $`0\lt s,t\le1`$ and $`0\le b_j\le1`$ for every coefficient of $`B`$. The monic polynomial $`P`$ divides the monic integer polynomial $`C`$, so its roots, and hence its coefficients, are algebraic integers. Division at zero gives $`B\in\mathbb Z[s,t][x]`$.

## A bound for all conjugate weights

Write $`\xi=2^{-(q-p)/p}`$ and let $`\sigma:\mathbb Q(s,t)\to\mathbb C`$ be any embedding. Then

```math
\begin{aligned}
 |\sigma(s)|&\lt\frac{3\xi+\sqrt{9\xi^2+4}}{1-\xi},\\
 |\sigma(t)|&\lt|\sigma(s)|+2 .
\end{aligned}
```

Thus a common bound on the houses of the weights is

```math
M(p,q)=2+\frac{3\xi+\sqrt{9\xi^2+4}}{1-\xi}.
```

The house of an algebraic number is the largest modulus of its conjugates. Every embedding of either individual weight field extends to the joint field.

For $`e\in\{0,u,v,w\}`$ let $`V_e=x^e\sigma(B)`$. Put the inner product $`\langle f,g\rangle_r=\sum_n r^n f_n\overline{g_n}`$ on coefficient vectors, with $`0\lt r\le1`$. At every index $`j`$ with $`b_j\gt0`$, the physical product coefficient $`c_{j+e}`$ equals one. Zero cofactor coefficients remain zero under $`\sigma`$. Consequently

```math
\begin{aligned}
 \langle V_e,C\rangle_r&=r^e\sigma(B)(r),\\
 \|V_e\|_r^2&=r^e\|\sigma(B)\|_r^2,\\
 \|C\|_r^2&=C(r).
\end{aligned}
```

Set $`\lambda=|\sigma(B)(r)|^2/(\|\sigma(B)\|_r^2C(r))`$. Cauchy–Schwarz at $`e=0`$ gives $`0\le\lambda\le1`$. Project each shift orthogonally off $`C`$ and divide its projected length by $`\|\sigma(B)\|_r`$. The resulting lengths are $`L_e=\sqrt{r^e-\lambda r^{2e}}`$. The four original shifts are linearly independent, since multiplication by $`\sigma(B)\ne0`$ is injective. Their projections span three dimensions, and none vanishes, because $`C=\sum_e\sigma([x^e]P)V_e`$ uses all four with nonzero coefficients. The projected relation therefore gives strict polygon inequalities. Equality in a triangle inequality would put the three summands on one real ray and all four projected vectors on a complex line.

Put $`A=|\sigma(s)|,\ T=|\sigma(t)|`$. At $`r=1`$ all four positive lengths coincide, giving $`T\lt A+2`$. For the radial bound take $`r^u=1/4`$, so $`r^{v/2}=\xi/2`$. In particular $`L_v,L_w\le\xi/2`$. The inequality $`A L_u\lt L_0+T L_v+L_w`$ gives

```math
A(L_u-L_v)\lt\sqrt{1-\lambda}+3\xi/2 .
```

To bound $`L_u-L_v`$, first subtract the squared lengths.

```math
L_u^2-L_v^2=
\frac{1-\xi^2}{4}
\left(1-\frac{\lambda(1+\xi^2)}{4}\right).
```

Divide by $`L_u+L_v\le(1+\xi)/2`$. Since $`1+\xi^2\le2`$, the result is

```math
L_u-L_v\ge\frac{1-\xi}{2}\left(1-\frac{\lambda}{2}\right).
```

With $`y=\sqrt{1-\lambda}`$ this yields $`A(1-\xi)\lt(4y+6\xi)/(1+y^2)`$. The last quotient is the Rayleigh quotient of the symmetric matrix with rows $`(6\xi,2),(2,0)`$ at the vector $`(1,y)`$. Its largest eigenvalue is $`3\xi+\sqrt{9\xi^2+4}`$, proving the claim.

## An explicit exclusion for inner steps two and three

Now assume $`u=2d,\ v=3d`$ and $`s+t\le1`$. We prove that every finite exact product above satisfies $`\lfloor w/d\rfloor\le127`$, with no restriction on the degree of either weight or the cofactor. The bound is sufficient, with no claim of optimality.

**A conjugate root.** The nonzero algebraic integer $`st^2`$ has nonzero integer norm. Some embedding has $`|ST^2|\ge1`$, where $`S=\sigma(s),\ T=\sigma(t)`$ are now the complex conjugate values themselves. Write $`H(z)=1+Sz^2+Tz^3`$. We claim that $`H`$ has a root $`\zeta`$ satisfying $`|\zeta|\le2^{-1/4}`$.

Let $`R`$ be the largest modulus of a root of $`X^3+SX+T`$. For $`R'\gt R`$ the normalized polynomial $`L(z)=z^3+az+h`$, with $`a=S/(R')^2,\ h=T/(R')^3`$, has all its roots strictly inside the unit circle. Thus $`|h|\lt1`$. Put $`L^*(z)=z^3\overline{L(1/\bar z)}`$. For each root $`\beta`$ of $`L`$ and $`|z|\ge1`$, the identity

```math
|z-\beta|^2-|1-\overline{\beta}z|^2=(|z|^2-1)(1-|\beta|^2)
```

gives $`|L^*(z)|\le|L(z)|`$ by multiplication. Hence $`L-hL^*`$ has no zero on or outside that circle. Dividing it by $`z`$ gives the quadratic $`(1-|h|^2)z^2-h\bar a z+a`$. The product of its two root moduli yields $`|a|\le1-|h|^2`$. Therefore

```math
\begin{aligned}
 \frac{|ST^2|}{(R')^8}&=|ah^2|\\
 &\le(1-|h|^2)|h|^2\le\tfrac14 .
\end{aligned}
```

Letting $`R'`$ decrease to $`R`$ shows $`R\ge2^{1/4}`$. The reciprocal of a root with modulus $`R`$ supplies the claimed $`\zeta`$.

**The physical prefix.** Suppose $`k=\lfloor w/d\rfloor\ge128`$. At degrees $`jd`$ for $`0\le j\lt k`$, the distant endpoint contributes zero. If either inner parent has cofactor coefficient strictly between zero and one, then $`s b_{(j-2)d}+t b_{(j-3)d}`$ also lies strictly between zero and one. The output there must equal one, and $`b_{jd}`$ is strictly fractional again. Now $`b_{2d}=1-s`$, while $`c_{3d}=1`$ because of $`t b_0`$. Starting from index two and adding steps two and three reaches four and every higher index. Thus among $`c_0,c_d,\ldots,c_{(k-1)d}`$ only $`c_d`$ can differ from one. The corresponding infinite binary series with a tail of ones is one of

```math
F(z)\in\left\{\frac{1+z}{1-z^2},\,\frac{1+z^3}{1-z^2}\right\}.
```

Here $`2^{-1/4}\lt108/128`$ since $`2\cdot27^4\gt32^4`$. In both cases $`|F(\zeta)|\ge(1-|\zeta|)/2\gt5/64`$.

**The opposite estimate from the finite product.** Write $`w=kd+b`$ with $`0\le b\lt d`$. For $`0\le i\lt d`$ let $`B_i(z)=\sum_{j\ge0}\sigma(b_{i+jd})z^j`$ and $`C_i(z)=\sum_{j\ge0}c_{i+jd}z^j`$. Comparing residue classes gives

```math
C_i=H B_i+z^{\,k+\mathbf1_{i\lt b}}B_{(i-b)\bmod d}.
```

Choose $`r`$ from $`109/128,111/128,113/128`$ at distance at least $`1/128`$ from every root modulus of $`H`$. The distinguished root has modulus below $`108/128`$ and each of the other two moduli rules out at most one of the three radii. On $`|z|=r`$, each root $`\beta`$ with $`|\beta|\le1`$ has $`|1-z/\beta|\ge\bigl||\beta|-r\bigr|/|\beta|`$, and the right-hand side is at least $`1/128`$. For the other roots $`|1-z/\beta|\ge1-r\ge1/128`$. Multiplying the three normalized factors gives $`|H(z)|\ge2^{-21}`$ on the circle.

For $`k\ge128`$ we have $`r^k\lt2^{-22}`$. Indeed $`113^2=12\,769\lt12\,800=(25/32)128^2`$ and $`8\cdot25^4=3\,125\,000\lt3\,145\,728=3\cdot32^4`$, so $`(113/128)^8\lt3/8`$. Now $`3^{16}=43\,046\,721\lt2^{26}`$ yields $`(113/128)^{128}\lt(3/8)^{16}\lt2^{-22}`$. Put $`D_r=\max_i\max_{|z|=r}|B_i(z)|`$. Since all $`C_i`$ are binary, the row equations give

```math
\begin{aligned}
 (2^{-21}-r^k)D_r&\le\frac1{1-r}\le\frac{128}{15}\lt9,\\
 D_r&\lt18\cdot2^{21}.
\end{aligned}
```

The same bound holds on the closed disk by the maximum-modulus principle. At $`z=\zeta`$ the term $`H B_0`$ vanishes, giving $`|C_0(\zeta)|\le|\zeta|^kD_r`$. The binary series $`C_0`$ and $`F`$ agree through degree $`k-1`$. Their tail difference is bounded by $`|\zeta|^k/(1-|\zeta|)\lt7|\zeta|^k`$. Therefore

```math
\begin{aligned}
 |F(\zeta)|&\lt (18\cdot2^{21}+7)\,2^{-32}\\
 &\lt\frac1{64}\lt\frac5{64}.
\end{aligned}
```

Here $`|\zeta|^{128}\le2^{-32}`$. This contradicts the lower bound and proves the cutoff.

[Weight-independent theorem](four-point-inner-ratio.md)
