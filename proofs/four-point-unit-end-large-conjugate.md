# Every conjugate has modulus below 4/3 at the unit-weight boundary

**English** · [简体中文](four-point-unit-end-large-conjugate.zh-CN.md)

Fix coprime positive integers $`p\lt q`$ and $`0\lt s\lt 1`$. Suppose $`s`$ is an algebraic integer and the trinomial $`H=1+s z^p+z^q`$ has an admissible one-sided output. This means $`F=HB`$ has binary Taylor coefficients, the coefficients of $`B`$ are in $`[0,1]`$, $`B(0)=1`$, and $`F`$ cancels each open-unit-disk root of every conjugate of $`H`$ to full multiplicity. If some conjugate $`\lambda`$ of $`s`$ has modulus $`R\ge4/3`$, then

```math
(p,q)=(2,3),\qquad \operatorname{Re}(\lambda^3)\gt 0.
```

The [fourteen-digit cancellation argument](four-point-unit-two-three-cutoff.md) rules out the ratio $`(2,3)`$ for every $`0\lt s\lt 1`$. Thus **every conjugate of a weight admitting such a ray has modulus strictly below $`4/3`$**. In particular no weight generating a non-totally-real cubic field can admit one: its norm would be a positive integer strictly less than $`(1/2)(4/3)^2=8/9`$, since the strip bound gives $`s\lt 1/2`$. This proof of the cubic exclusion needs no enumeration.

**Proof.** We use the [one-sided strip theorem](four-point-unit-end-strip.md). The bottom boundary of the lifted support has finitely many strips per period. Their widths sum to $`q`$ and their drop depths sum to $`p`$. Its maximum width is three or four. If it were four, all conjugates would have modulus less than $`13/10`$. Thus the largest width here is three, and $`R\lt 8/5`$.

Take **any** strip of width three. Its predecessor has width $`v\le3`$. Put $`x=R^2`$. In the notation of Baravelli's third filtered row, $`A=1+2x`$ and $`L=5x^2+8x-1`$. The local parameters are $`\alpha,\beta`$. The estimate at the terminal column is

```math
|L+A\alpha-\beta|\lt C_*(x)+R,\qquad
C_*^2(x)=\frac{121}{140}\left(211+\frac{38}{x}
-\frac{107}{x^2}+\frac{542}{x^3}\right).
```

Indeed the Fourier bound before rounding has $`S\le11\pi/10\lt 121/35`$ and $`4E=211x^3+38x^2-107x+542`$. Divide $`\sqrt{SE}`$ and the absolute boundary bound $`x^2`$ by $`R^3`$. This estimate uses only the column under examination and its predecessor. [Original column-difference formula and Fourier estimate, §§2–4 and Appendix A](https://hexagonmath.org/pdf/2611.00674v2)

If the entry drop has depth two and $`v\le2`$, then $`\alpha=(-\lambda)^v`$ and $`\beta=-v\alpha`$. Hence $`|A\alpha-\beta|\le(A+2)R^2`$. If the drop has depth at least three, then $`|\alpha|\le1`$ and $`|\beta|\le R^3`$, and $`A+R^3\le(A+2)R^2`$ since $`1\lt R\lt 2`$. In either case,

```math
|L+A\alpha-\beta|\ge L-(A+2)x=3x^2+5x-1 .
```

For $`R\ge4/3`$ the last quantity exceeds $`C_*(x)+R`$. Indeed $`3R^4+5R^2-1-R`$ is positive and increasing, whereas $`C_*(R^2)`$ decreases: the derivative of its squared bracket has numerator $`-38x^2+214x-1626\lt 0`$. At $`R=4/3`$ the square of the former expression exceeds $`C_*^2(16/9)`$ by $`467407537/209018880`$. This contradicts the row estimate.

Consequently each width-three strip is entered by a drop of depth two and is preceded by another width-three strip. Following predecessors around the single period visits all strips. If there are $`m`$ strips, then $`q=3m`$ and $`p=2m`$; coprimality gives the asserted ratio. For each entry one now has $`v=3`$, $`\alpha=-\lambda^3`$ and $`\beta=-3\alpha`$. The same estimate therefore gives

```math
|5x^2+8x-1-(4+2x)\lambda^3|\lt C_*(x)+R .
```

The right side is less than $`3x^2+5x-1\lt L`$, so the open disk in this inequality lies in the half-plane $`\operatorname{Re}(\lambda^3)\gt 0`$.

**Finite products.** For any fixed coprime ratio there is a computable bound on $`\lfloor w/d\rfloor`$ common to all finite nonnegative normalized realizations of $`(1+s x^{pd}+x^{qd}+x^w)B=C`$ with any conjugate $`|\lambda|\ge4/3`$. For $`(2,3)`$ the direct fourteen-digit proof gives the sufficient cutoff $`88`$ for every $`0\lt s\lt 1`$. For all other ratios with $`q\ne2p`$, above an effective initial threshold the [finite list of weights](four-point-inner-ratio.md) applies at $`t=1`$. The hypotheses on the conjugates are decidable on that list. For weights meeting them the [finite-prefix tree](four-point-inner-ray.md) terminates by the ray obstruction proved here. In the remaining coprime case $`(1,2)`$ the unit term at $`2d`$ gives an immediate contradiction. The argument gives no uniform bound over varying coprime ratios.
