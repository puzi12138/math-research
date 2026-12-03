# Four-point convolution with a distant endpoint and with varying step ratios

**English** · [简体中文](four-point-weight-and-span.zh-CN.md)

We use the normalization

```math
(1+s x^u+t x^v+x^w)B=C,\qquad 0\lt u\lt v\lt w,\quad 0\lt s,t\le1,
```

where $`B`$ is finite, nonnegative and has constant coefficient one. A binary polynomial has all coefficients in $`\{0,1\}`$. The unrestricted question asks whether binary $`C`$ forces both factors to be binary.

## When the inner step ratio is fixed

For every coprime $`p\lt q`$ there is a computable $`K_5(p,q)`$ such that, for $`u=pd,\ v=qd`$ and $`\lfloor w/d\rfloor\ge K_5(p,q)`$, binary $`C`$ implies fairness if $`[\mathbb Q(s,t):\mathbb Q]\le5`$. At $`t\lt 1`$ the [published theorem](four-point-inner-ratio.md) already allows every degree. At $`t=1`$, the remaining 19 degree-five polynomials after the strict modulus test fail the third-row inequality in all 171 cases, checked by two independent exact calculations. The theorem does not give a common numerical cutoff for all ratios. [Proof and reproducible certificate](four-point-unit-end-degree-five.md)

At $`t=1`$, if $`q\gt 3\lfloor p/2\rfloor`$ the same conclusion extends through degree seven. More generally, two explicit closed sectors are forbidden for a conjugate of a weight admitting a ray. These exclude families of unbounded degree passing the earlier modulus test. At the single ratio $`(2,3)`$, the direct bound $`\lfloor w/d\rfloor\lt 88`$ for a fractional $`s`$ holds without any degree restriction. [Sector theorem](four-point-unit-end-sector.md) · [Direct proof for 2:3](four-point-unit-two-three-cutoff.md)

## When the step ratios vary

Suppose $`0\lt s\lt 1`$ and the endpoint has a representation $`w=iv+ju`$ with $`i,j\ge1`$ and $`ju\lt v`$. Then exact realization requires

```math
(1-s)j\lt 8i,\qquad tj\lt 192i .
```

Thus along such representations with $`j/i\to\infty`$ any exact weights must approach $`(1,0)`$, even as the weights vary. For $`s\le1/2`$ the stronger exclusion $`j\ge\lceil7i/2\rceil`$ holds. The proof permits a translated starting index $`a`$ with $`b_a=1`$, and gives a wider window for $`t\gt 1-s+s^2`$. It uses only the physical nonnegative coefficients. [Progression proof](four-point-weighted-semigroup-strip.md)

Two consequences make the distinction between weight restrictions and fairness explicit. First, for $`s=t\lt 1`$, adding the two inequalities gives $`j/i\lt 200`$. Second, under $`ju\lt v`$ and $`j\ge2`$, denote the **individual** degrees of $`s,t`$ by $`m,n`$. Since $`v\gt 2u`$, the radial polygon bound gives $`|\sigma(s)|\lt 6,\ |\sigma(t)|\lt 8`$ for every embedding; each embedding of an individual field extends to the joint field. The nonzero integers $`|N(1-s)|`$ and $`|N(t)|`$ then imply $`1-s\ge7^{1-m}`$ and $`t\ge8^{1-n}`$, respectively. Consequently $`j/i\lt \min\{8\cdot7^{m-1},192\cdot8^{n-1}\}`$. Both degrees must grow on a sequence with unbounded $`j/i`$. This applies to the fractional first weight and also allows $`t=1`$. [Radial polygon proof](four-point-inner-ratio-estimates.md)

For completeness, the constants six and eight follow from the projected lengths $`L_e`$ in the radial proof. Put $`A=|\sigma(s)|`$, $`T=|\sigma(t)|`$, so $`T\lt A+2`$. If $`A\ge6`$, set $`y=A/2`$ and take $`r^{u/2}=1/y`$ in that proof. Its projected triangle inequality requires

```math
A\sqrt{1-\lambda/y^2}-y\sqrt{1-\lambda} \lt (T+1)y^{-(v-u)/u},
\qquad 0\le\lambda\le1 .
```

The left side is at least $`A-y`$: its derivative in $`\lambda`$ is nonnegative because $`A\le y^3`$. As $`v-u\ge u`$, this forces $`A^2/4\lt T+1\lt A+3`$, impossible for $`A\ge6`$. Hence $`A\lt6`$ and $`T\lt8`$.

## A positive error at every exponent choice

For $`2/3\le s\le7/10`$, $`8/9\le t\le1`$, every normalized nonnegative $`B`$ and every binary target $`C`$ have coefficient error at least $`89/8100`$ at some $`0\le n\le2u+v`$. All $`0\lt u\lt v\lt w`$ are included. This follows from the full window inequality on an open weight region. The forward bound requires only $`B(0)=1`$. At equal inner weights, the two five-row tests and endpoint rows can both hold while another coefficient equals $`s(1-s)`$. The local tests alone therefore do not decide the full product. [Error theorem](four-point-weight-window.md) · [Exact scope of the two windows](four-point-weight-window-limits.md)

The case of arbitrary four-point support remains open.
