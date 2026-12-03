# What the two five-row windows determine

[中文](four-point-weight-window-limits.zh-CN.md) · [The five-row inequalities](four-point-weight-window.md)

Consider $`P=1+s x^u+t x^v+x^w`$, $`0\lt u\lt v\lt w`$, with $`0\lt s,t\lt 1`$. In a finite normalized nonnegative factorization $`PB=C`$ with $`C`$ binary, each factor has endpoint coefficients one and all its coefficients lie in $`[0,1]`$. Write

```math
L(s)=1-s+s^2,\qquad M(s)=1-2s+3s^2 .
```

The forward window comprises all rows below $`u`$, the five rows $`u,v,2u,u+v,2u+v`$, and row $`w`$. The reverse window applies the same definition to the reversed factors and output. This note determines the weight restriction obtainable from these selected rows when the exponents can vary. Intermediate rows outside the windows remain relevant to a genuine product.

## A complete test for the local data

Define $`\mathcal A(s,t)`$ by existence of $`i\in\{0,1\}`$ with

```math
L(s)-t i\ge0,\qquad L(s)-tM(s)+t^2i\ge0.
```

**Theorem.** Suppose only the forward and reverse windows are required to have binary output, with normalized endpoint coefficients, and all cofactor coefficients are required to be in $`[0,1]`$. For some integer support $`0\lt u\lt v\lt w`$ and a finite cofactor these conditions hold if and only if both $`\mathcal A(s,t)`$ and $`\mathcal A(t,s)`$ hold. One fixed support $`(u,v,w)=(10,13,28)`$ serves for every admitted pair, with cofactor of degree $`100`$.

**Necessity.** For $`0\le n\lt u`$, one has $`b_n=c_n\in\{0,1\}`$. Use zeros for negative indices. Row $`u`$ gives $`b_u=1-s\gt 0`$ and row $`v`$ gives $`b_v\le1-t`$. The rows $`2u`$ and $`u+v`$ receive positive contributions from $`b_u`$, so their targets are one. The respective endpoint inputs $`b_{2u-w},b_{u+v-w}`$ have index below $`u`$ and must vanish, as they are binary. With $`i=b_{2u-v}`$ this gives

```math
b_{2u}=L(s)-ti,\qquad b_{u+v}=1-t(1-s)-s b_v .
```

The row at $`2u+v`$ bounds $`t b_{2u}+s b_{u+v}`$ by one, yielding the second inequality. At $`2u=v`$ one has $`i=b_0=1`$; the two contributions still correspond to different terms of $`P`$. At $`w=2u`$ or $`w=u+v`$, one of the forced vanishing endpoint inputs would be $`b_0=1`$, giving an immediate contradiction. The argument also holds if another displayed row happens to be $`w`$. Apply it to the reversed factors to get the other condition.

**Sufficiency for the windows.** For $`p=10`$ or $`15`$, and $`i`$ as in $`\mathcal A(s,t)`$, form the polynomial

```math
\begin{aligned}
D_p(s,t;i)={}&1+i x^{p-3}+(1-s)x^p+(1-t)x^{p+3}
\\ &+[L(s)-ti]x^{2p}+[1-s-t+2st]x^{2p+3}
\\ &+[L(s)-tM(s)+t^2i]x^{3p+3}.
\end{aligned}
```

Its coefficients lie in $`[0,1]`$. Indeed $`J=1-s-t+2st=(1-s)(1-t)+st\in[0,1]`$, $`0\le L(s)-ti\le L(s)\le1`$, and the last coefficient is the nonnegative quantity $`1-t[L(s)-ti]-sJ\le1`$. For $`P_p=1+s x^p+t x^{p+3}+x^{28}`$ the product $`P_pD_p`$ is binary below $`p`$. Direct coefficient comparison gives one at $`p,p+3,2p,2p+3,3p+3`$ and $`28`$ for each of $`p=10,15`$. At $`28`$ the only contribution is the unit from $`D_p(0)`$.

Choose $`i`$ for $`\mathcal A(s,t)`$ and $`i'`$ for $`\mathcal A(t,s)`$. For the forward polynomial $`P_{10}`$ set

```math
B=D_{10}(s,t;i)+x^{100}D_{15}(t,s;i')(1/x).
```

The second block starts at degree $`52`$, above the highest selected forward row $`33`$. Reversing $`P_{10}`$ gives $`1+t x^{15}+s x^{18}+x^{28}`$. Reversing $`B`$ puts $`D_{15}(t,s;i')`$ first, and the other block starts at $`67`$, beyond its highest selected row $`48`$. Both windows therefore meet their full requirements, including exact saturation at the endpoint of each main factor. Nevertheless $`[x^{26}](P_{10}B)=t(1-t)\in(0,1)`$. This constructs local data for all permitted weight pairs and explicitly exhibits a row where their product fails to be binary.

## Consequences for equal weights

For every $`s=t=a\in(0,1)`$, the bit $`i=i'=1`$ works: the two defining quantities become $`(1-a)^2`$ and $`(1-a)(1-a+3a^2)`$. In particular, requiring algebraic-integral weights on the diagonal cannot repair this local obstruction. It even persists for non-totally-real units: if $`\alpha`$ is the real root of $`z^3+z-1`$, take $`a=\alpha^j`$, $`j\ge1`$. The cubic is irreducible and has just one real root, and $`\alpha`$ is a unit in $`(0,1)`$. None of its positive powers is rational: a rational integral unit has modulus one. Thus every such power still generates the non-totally-real cubic field.

There is a support restriction on the upper part of the diagonal. Let $`\rho`$ be the unique real root of $`3z^3-3z^2+2z-1`$ (approximately $`0.718057`$). Its derivative is strictly positive. For $`\rho\lt a\lt 1`$ one has $`aM(a)\gt L(a)`$, forcing $`i=i'=1`$ at the two ends of every genuine realization. In particular,

```math
v\le2u,\qquad w-u\le2(w-v).
```

The cofactor contains a unit entry at $`2u-v`$ and its reversal contains a unit entry at $`2(w-v)-(w-u)`$. Coincidence with the index zero is permitted. These statements concern exact products. The construction above proves that the two local windows alone cannot exclude an interval of equal weights simultaneously for all exponent triples.
