# Conjugates near the negative axis at the unit inner weight

[简体中文](four-point-unit-end-sector.zh-CN.md)

Let $`0\lt p\lt q`$ be coprime and let $`0\lt s\lt 1`$ be a real algebraic integer. For $`H=1+sz^p+z^q`$, an admissible ray is a formal product $`HB=F`$ where $`B(0)=1`$, the coefficients of $`B`$ lie in $`[0,1]`$, and $`F`$ is binary. For each embedding of $`\mathbb Q(s)`$, the same series $`F`$ must cancel each open-unit-disk root of the conjugate $`H`$ to its full multiplicity. All sequences are zero at negative indices.

**Theorem.** If a ray exists, each conjugate $`\lambda`$ of $`s`$, of modulus $`R`$, avoids both closed sectors

```math
R\ge6/5,\quad |\arg(-\lambda)|\le\pi/4,
 \qquad
 R^2\ge3/2,\quad |\arg(-\lambda)|\le\pi/3 .
```

Angles are measured using the principal argument. In particular $`\operatorname{Re}\lambda\gt -6/5`$ at every embedding. If $`q\gt 3\lfloor p/2\rfloor`$, a stronger phase-independent conclusion is $`R\lt \sqrt5/2`$ for every conjugate. No $`s`$ of degree at most seven admits a ray in this latter range. The sectors exclude weights of arbitrarily large degree which already satisfy the necessary house bound $`R\lt 4/3`$ at every embedding.

## Local rows and their signs

We use the lower boundary of $`b_{i,j}=b_{iq+jp}`$. Reading its drops around a period, the widths of the intervening strips sum to $`q`$, their entry depths sum to $`p`$, and each depth is at least two. The widest strip has width three or four. An admissible ray has $`s\lt 1/2`$ and every conjugate has modulus $`\lt 4/3`$. The latter bound uses the exclusion at the exceptional ratio $`(2,3)`$. [One-sided strip and boundary estimates](four-point-unit-end-strip.md) · [House bound](four-point-unit-end-large-conjugate.md) · [Exceptional ratio](four-point-unit-two-three-cutoff.md)

Fix an expanding $`\lambda`$, put $`x=R^2`$, $`z=-\lambda`$, and define

```math
U(x)=211+38/x-107/x^2+542/x^3,\qquad C_*(x)^2=(121/140)U(x).
```

The function $`U`$ decreases for $`x\ge1`$ since $`38x^2-214x+1626\gt 0`$. For a strip of width $`k=3`$ or $`4`$ let $`v`$ be its predecessor width. Its third terminal filtered row, including the lower-boundary correction, gives

**Equation (1)**

```math
|L_k+A_k\alpha-\beta|\lt C_*(x)R^{3-k}+x^2R^{-k}.
```

Here $`A_3=1+2x,\ L_3=5x^2+8x-1`$ and $`A_4=2+2x,\ L_4=6x^2+16x`$. In the proof below all strips tested are of maximum width, so $`v\le k`$. The normalized square $`C_*^2`$ bounds the squared Fourier norm divided by $`R^6`$ because the reciprocal-weight sum is less than $`121/35`$ and the normalized energy is $`U(x)/4`$. For real output differences and $`c=|\cos(\arg\lambda)|`$, one may replace $`C_*^2`$ by

**Equation (2)**

```math
C_c(x)^2=\left[\frac{121}{140}-\frac7{40}(1-c)\right]U(x).
```

The improvement comes from the reality of the binary output, although the embedded cofactor can be complex. [Real-input Fourier estimate](four-point-real-digit-phase-bound.md)

At an entry drop of depth two, $`\alpha=z^v`$ and $`\beta=-v\alpha`$. If the depth is at least three, we need the exact choices for the new second row. In the original notation the corrected initial column difference, modulo the fourth power of the row variable, is

```math
\Delta_0=(V_0-V_{-1})+(C_0-(1+y+y^2+y^3))/\lambda.
```

Row two is below the preceding column's bottom, so its preceding entry vanishes. Its new physical entry is a binary digit $`\eta`$. If $`\eta=1`$, its current output is one and its corrected difference is one. If $`\eta=0`$, then the corrected difference is $`0`$ or $`-1/\lambda`$. Consequently

```math
\alpha\in\{0,1,1/z\},\qquad |\beta|\le R^k
 \quad\text{at entry depth at least three}.
```

For depth three $`\beta=z^v`$. For depth at least four the same new-digit argument applies to $`\beta`$ as well. In particular $`\operatorname{Re}\alpha\ge0`$ whenever $`\operatorname{Re}z\ge0`$ at entry depth at least three. The terminal lower-boundary correction to row three has modulus at most $`x^2`$, already included in (1). [Baravelli, Lemma 3, its initial-column identity, and §4](https://hexagonmath.org/pdf/2611.00674v2)

## A width-four strip forces its predecessor

Suppose $`R\ge\sqrt5/2`$ and the maximum width is four. At any width-four strip entered at depth two with $`v\le3`$, one has $`|A_4\alpha-\beta|\le(A_4+3)R^3`$. At depth at least three, the bound $`A_4+R^4\le(A_4+3)R^3`$ gives the same inequality. Thus (1) requires $`G_4(R)\lt C_*(R^2)`$, where

```math
G_4(R)=R\,[6R^4+16R^2-(5+2R^2)R^3-1].
```

The expression in brackets is positive and increasing on $`1\le R\le4/3`$. Its value at one is $`14`$ and its derivative is $`R(-10R^3+24R^2-15R+32)\gt 0`$ there. The lower bound $`24+32-20-640/27\gt 0`$ suffices for the last factor. At $`R=\sqrt5/2`$,

```math
G_4(R)=227\sqrt5/16-375/32\gt 20,\qquad
 C_*^2(5/4)=6812663/17500\lt 400 .
```

The first strict comparison follows from $`5\cdot454^2-1015^2=355`$. Since $`C_*`$ decreases, both local cases contradict (1). Each width-four strip must therefore have a predecessor of width four and an entry depth of two. Iterating through the cyclically ordered drops visits every strip. For $`m\ge1`$ strips this would give $`p=2m,\ q=4m`$, which violates coprimality.

Thus any ray having a conjugate with $`R\ge\sqrt5/2`$ must have maximum width three and $`q\le3\lfloor p/2\rfloor`$. If $`q\gt 3\lfloor p/2\rfloor`$, all conjugates have modulus below $`\sqrt5/2`$. For $`[\mathbb Q(s):\mathbb Q]\le7`$, the nonzero integer norm would then have absolute value less than $`(1/2)(\sqrt5/2)^6=125/128\lt 1`$. This proves the degree assertion.

## Width three in the two sectors

Suppose $`\lambda`$ belongs to either sector. In this case $`R\ge6/5\gt \sqrt5/2`$, so the maximum width is three. At a width-three strip of entry depth at least three, $`\operatorname{Re}\alpha\ge0`$ and $`|\beta|\le R^3`$, hence the third-row modulus is at least $`L_3-R^3`$. This already contradicts (1), since

```math
G_3(R)=5R^4+8R^2-1-R^3-R\gt C_*(R^2)\qquad(R\ge6/5).
```

Indeed $`G_3`$ increases on $`R\ge1`$. At $`R=6/5`$ it equals $`449/25`$, and

```math
(449/25)^2-C_*^2(36/25)=2084998459/408240000\gt 0.
```

We can now assume entry depth two. For $`v=1`$ the real part of $`z^v`$ is nonnegative throughout both sectors. The same holds for $`v=2`$ in the narrower sector $`|\arg z|\le\pi/4`$. In these cases the row has modulus at least $`L_3`$ because $`\beta=-v\alpha`$.

It remains to consider $`v=2`$ in the wider sector. Put $`c=\cos(\arg z)\in[1/2,1]`$ and $`x\ge3/2`$. The real part of the third filtered row after subtracting the boundary allowance $`R`$ is

```math
g(x,c)=L_3+(A_3+2)x(2c^2-1)-\sqrt x
       =(3+4c^2)x^2+(5+6c^2)x-1-\sqrt x.
```

We claim $`g(x,c)\gt C_c(x)`$. The left side increases in $`x`$, while the right side decreases. At $`x=3/2`$, use $`\sqrt{3/2}\lt 49/40`$ to bound $`g`$ below by $`481/40+18c^2`$. At $`c=1/2`$, $`U(3/2)=9433/27`$ gives

```math
(661/40)^2-C_{1/2}(3/2)^2
 = (661/40)^2-273557/1008=170323/100800\gt 0.
```

As $`c`$ increases, the derivative of $`(481/40+18c^2)^2`$ exceeds $`2\cdot16\cdot18`$, whereas the derivative of $`C_c(3/2)^2`$ is $`(7/40)U(3/2)\lt 62`$. This proves the claim throughout the region and contradicts (1) with (2).

Every width-three strip would now have an entry of depth two and a predecessor of width three. Going once around gives $`p=2m,\ q=3m`$, hence $`(p,q)=(2,3)`$. That ratio admits no ray, establishing both exclusions. If $`\operatorname{Re}\lambda\le-6/5`$, the house bound $`R\lt 4/3`$ yields $`\cos(\arg(-\lambda))\gt (6/5)/(4/3)=9/10\gt 1/\sqrt2`$. This puts $`\lambda`$ in the first forbidden sector.

## An infinite family passing the house bound

For any integer $`n\ge6`$ put $`N=n-1`$, $`m=\lfloor(5/4)^N\rfloor`$ and $`P_n(X)=X^n+mX-1`$. On the unit circle $`m\ge3`$ and $`mX`$ dominates $`X^n-1`$. By Rouché's theorem there is exactly one root inside and none on the circle. The inside root is real and in $`(0,1/2)`$ by the signs at zero and $`1/2`$. Denote it by $`s_n`$. The polynomial is irreducible over $`\mathbb Q`$. In fact every monic integer factor has constant term $`\pm1`$, while a nonconstant factor omitting $`s_n`$ would have all roots outside the circle and constant term of absolute value greater than one. The degree of $`s_n`$ is therefore precisely $`n`$.

For any root of modulus $`r\ge4/3`$ the polynomial equation would give $`r^N\le m+1/r\le(5/4)^N+3/4`$. This is impossible, since $`(4/3)^N-(5/4)^N\gt 3/4`$ at $`N=5`$ and the difference increases. **All conjugates have modulus strictly below $`4/3`$.**

If $`n`$ is even, the signs at $`-4/3`$ and $`-6/5`$ are respectively positive and negative. For the latter sign use $`m\ge(5/4)^N-1`$ and $`(5/4)^N-(6/5)^N\gt 1/6`$, again valid from $`N=5`$. Thus every even $`n\ge6`$ supplies an excluded negative real conjugate.

For all $`n\ge21`$, including odd $`n`$, choose a root $`z_0`$ of $`z^N=-m`$ closest in argument to the negative real axis. Its angular distance from that axis is at most $`\pi/N`$. Let $`r_0=|z_0|`$. Since $`(4/5)^{20}\lt 1/64`$,

```math
r_0\ge(5/4)\,[1-(4/5)^N]^{1/N}\ge315/256 .
```

In the disk $`|z-z_0|\le r_0/(4N)`$ every point has modulus at least $`(315/256)(79/80)=4977/4096\gt 6/5`$. Its angular distance from the negative real axis is at most $`(\pi+1/2)/N\lt \pi/4`$, since $`|\arg(1+y)|\le2|y|`$ for $`|y|\le1/2`$. On the boundary set $`y=(z-z_0)/z_0`$. The binomial estimate

```math
|(1+y)^N-1|\ge\tfrac14-\sum_{j\ge2}(1/4)^j=\tfrac16
```

gives $`|z(z^N+m)|\ge |z|m/6\gt 1`$, since $`m\ge(5/4)^{20}-1\gt 6`$. Rouché's theorem on this disk gives $`P_n`$ the same number of zeros as $`z(z^N+m)`$, which has the zero $`z_0`$ there. Some conjugate of $`s_n`$ is therefore in the first forbidden sector. When $`n`$ is odd, $`P_n`$ is strictly increasing on the real line, so this conjugate is genuinely nonreal.

Thus arbitrarily large degrees of either parity satisfy the old house bound while the sector theorem rules them out. For each fixed coprime $`p\lt q`$, the [effective finite weight list](four-point-inner-ratio.md) and [finite-prefix obstruction](four-point-inner-ray.md) give a common computable upper bound for $`\lfloor w/d\rfloor`$ in all finite nonnegative normalized binary products with factor $`1+s x^{pd}+x^{qd}+x^w`$ meeting either sector exclusion. The sector tests are exact algebraic comparisons, using the modulus and the real part. The same implication holds for the degree and ratio exclusion above. The statement does not rule out every smaller exponent or all higher-degree weights outside these sectors.
