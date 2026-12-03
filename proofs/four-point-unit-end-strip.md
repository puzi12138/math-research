# A one-sided trinomial strip test at a unit inner weight

[简体中文](four-point-unit-end-strip.zh-CN.md)

Let $`p\lt q`$ be coprime positive integers, let $`0\lt s\lt 1`$ be a real algebraic integer, and put $`H=1+sz^p+z^q`$. An **admissible ray** consists of binary digits $`f_n`$ and numbers $`0\le b_n\le1`$, zero for negative $`n`$ and with $`b_0=f_0=1`$, such that

```math
b_n+b_{n-q}+s b_{n-p}=f_n.
```

For every embedding $`\sigma`$ of $`\mathbb Q(s)`$ require also that $`F=\sum_{n\ge0} f_nz^n`$ vanish to full multiplicity at every root of $`H_\sigma`$ inside the open unit disk. This latter condition is necessary in a limit of exact finite products when the fourth exponent recedes. A physical nonnegative ray alone imposes no such conjugate condition by definition.

**Theorem.** There is no admissible ray if $`q\gt 4\lfloor p/2\rfloor`$, or if $`\mathbb Q(s)`$ is a non-totally-real cubic field, for any $`p\lt q`$. In any admissible ray one must have $`s\lt 1/2`$ and $`|\sigma(s)|\lt 8/5`$ at every embedding. If $`q\gt 3\lfloor p/2\rfloor`$, one even needs $`|\sigma(s)|\lt 13/10`$ at every embedding. The first exclusion includes $`q=2p-1`$ for all odd $`p`$. No upper support endpoint or periodic tail classification is assumed.

The Fourier estimate used below is due to Baravelli. His finite-factor theorem is for polynomials. The transfer to a half-line requires a separate argument for bounded conjugate arrays and for orientation. [Baravelli, version 2, §§1–4 and Appendix A](https://hexagonmath.org/pdf/2611.00674v2)

## Bounded conjugate arrays on a half-line

If $`q=2p`$, the physical row at $`p`$ gives $`b_p=1-s\gt 0`$ and the row at $`2p`$ already has the full contribution $`b_0=1`$ and the positive contribution $`s b_p`$. Hence assume $`q\ne2p`$.

Fix $`\sigma`$ and write $`\lambda=\sigma(s)`$. The coefficient series of the conjugate sequence is $`F/H_\sigma`$, holomorphic in the open disk by hypothesis. Its forward companion matrix acts on $`(\sigma b_n,\ldots,\sigma b_{n-q+1})`$. The state has exponential growth rate at most one. The components with eigenvalue modulus less than one are bounded by forward convolution of the binary inputs from the zero past. For components with modulus greater than one, iterate from $`n`$ to $`n+m`$ and multiply back by the inverse matrix on that subspace. Its reciprocal powers decay exponentially, so the future boundary term tends to zero and the resulting absolute sum is bounded.

There are at most two unit-circle roots of $`H_\sigma`$. Indeed $`\lambda z^p`$ belongs to circles centered at $`0,-1`$ with radii $`|\lambda|,1`$, and the two powers $`z^p,z^q`$ determine $`z`$. A multiple unit root would satisfy $`\lambda z^p=-q/(q-p)`$ and $`z^q=p/(q-p)`$, impossible for $`q\ne2p`$. The unit subspace is therefore diagonalizable. At a missing digit $`f_n=0`$, the three actual entries $`b_n,b_{n-p},b_{n-q}`$ all vanish. Evaluating the homogeneous state backwards at steps $`0,p,q`$ differs from these values only by bounded finite sums of inputs. The columns for unit roots $`\zeta`$ are $`(1,\zeta^p,\zeta^q)^T`$, which are independent for the at most two distinct roots. Together with the bounds off the circle, this bounds the entire state at each missing digit in the chosen embedding.

On any consecutive ones after a missing digit, subtract the constant state with every coordinate $`1/(2+\lambda)`$. The denominator is nonzero since $`2+s\ne0`$. The difference now evolves homogeneously and the unit part has uniformly bounded forward powers. The preceding missing digit may lie on the negative half-line. This proves boundedness at **all** positions, including after a last missing digit, with no hypothesis on how often missing digits occur. [Companion-state identities and the unit-root evaluation](four-point-inner-ray.md)

## Transferring the lower strip and identifying the orientation

Write $`b_{i,j}=b_{iq+jp}`$ and similarly for $`f`$. Every column has an occupied site. Starting at $`b_{0,0}=1`$, a positive value at $`(i,j-1)`$ forces a positive value at $`(i,j)`$ or $`(i-1,j)`$, since the binary target receives a contribution strictly between zero and one. This reaches all nonnegative columns, and $`b_{i,j+q}=b_{i+p,j}`$ covers the others. Every occupied column has a least occupied row $`h_j`$ because of the zero negative half-line. Thus $`h_j\le h_{j-1}`$ and $`h_{j+q}=h_j-p`$.

At a drop of depth $`d=h_{j-1}-h_j`$, the $`d`$ entries newly exposed below the preceding bottom have no left input. Their adjacent sums are binary, so these entries form a binary word with first entry one. Its last entry is zero, since it otherwise fills the row of the preceding bottom in addition to the positive left input. Hence $`d\ge2`$. The drops sum to $`p`$ in $`q`$ columns. With $`m`$ drops we have $`1\le m\le\lfloor p/2\rfloor`$, and the maximum width $`k`$ between successive drops satisfies $`q\le km`$. In particular $`p=1`$ is impossible, and otherwise $`k\ge3`$.

In any strip use row zero for its bottom and column zero for its first drop. The initial bottom two cofactor values are $`1,0`$. Across the strip the row immediately below row zero is zero, including in the terminal column where it is the last new drop digit. The two lowest cofactor rows obey $`a_j=1-sa_{j-1}`$ and $`c_j=s(a_{j-1}-c_{j-1})`$ as long as the first row-one inputs force ones. In particular $`c_2=s(1-2s)\ge0`$ on a strip of width at least two. Since a rational algebraic integer cannot equal $`1/2`$, we have $`s\lt 1/2`$. Thereafter $`a_j\ge1-s`$ and $`0\lt c_j\le s`$ for $`j\ge1`$. Row two receives positive input and its cofactor coefficient is at least $`1-2s\gt 0`$. This forces row-three output too. Thus every strip has the four binary output rows needed in the local recurrence.

Choose any conjugate $`\lambda`$ with $`R=|\lambda|\gt 1`$. Such a conjugate exists by the nonzero integer norm. The set $`D=\{\sigma(b_n):n\in\mathbb Z\}`$ is bounded and contains $`0,1`$. At a positive physical coefficient the row $`n+p`$ gives $`1-\lambda\sigma(b_n)\in D+D`$. When $`b_n=0`$, use $`1=1+0`$. Diameters give $`R\le2`$. The lifted conjugate differences are now bounded on the whole integer plane and binary output differences have absolute value at most one. This is exactly the hypothesis for convolution with the absolutely summable kernel in Baravelli's Proposition 4. The local strip calculation in his Lemmas 2–3 uses the bottom four rows, the depth of the starting drop, and the preceding strip. The boundary correction in §4 comes from **below** the bottom at the terminal column. No highest row is needed for any of these steps.

Baravelli's reversal of the two finite polynomials in §1 serves to arrange $`q\gt 2p`$ and hence a widest strip of width at least five. Reversal of an infinite ray would instead give support unbounded to the left. We therefore keep its original orientation. For an actual $`k\ge5`$, all hypotheses of his widest-strip contradiction in §4, inequalities (7)–(9), were verified above. Thus $`k\le4`$, proving the first exclusion. The inequality $`q\le4\lfloor p/2\rfloor`$ is what the one-sided argument supplies. [Original strip proof, pp. 2–5](https://hexagonmath.org/pdf/2611.00674v2)

## The two remaining widths

Put $`x=R^2`$. We retain the dependence on $`x`$ in the weighted Cauchy–Schwarz proof of Proposition 4 in Baravelli's Appendix A. Its kernel norm is at most $`\sqrt{S E}`$. The reciprocal-weight sum uses $`\ell=j+1/2`$ for $`j\ge0`$, and is the sum of $`1/[\ell(\ell^2+16+m^2)]`$ over those $`j`$ and over $`m\in\mathbb Z`$. Integrating the reciprocal on each unit interval centered at $`m`$, with $`16`$ decreased by $`1/12`$, bounds the sum by $`\pi\sum_j[\ell\sqrt{\ell^2+16-1/12}]^{-1}`$ by convexity. Use $`4`$ for the square-root lower bound on $`j=0,1,2`$ and $`\ell`$ thereafter. The tail starting at $`3`$ is at most $`\sum_{j\ge3}(1/j-1/(j+1))=1/3`$. Hence $`S\le\pi[(2+2/3+2/5)/4+1/3]=11\pi/10\lt 7/2`$.

The energy $`E`$ from the column moments of Appendix A, Lemma 5, is the angular average of

```math
\omega^2\bigl(65M/4+3hx(h+x)\bigr)
 +2\omega(\omega-h)M+\tfrac32\omega^3(3h^2+x^2),
```

where $`h=(T+T^{-1})^2`$ for $`|T|=1`$, $`\omega=4-h`$, and $`M=(h+x)(h-x)^2/2`$. The integrand is a polynomial of degree at most five in $`h`$. Its angular average is thus its average at the twelve equally spaced $`T`$, since every nonconstant Laurent monomial has absolute degree at most ten. Equivalently evaluate at $`h=0,1,3,4`$ with weights $`1/6,1/3,1/3,1/6`$. Expansion yields $`4E=211x^3+38x^2-107x+542`$. Dividing $`SE`$ by $`R^6=x^3`$ gives the strict norm bound $`C(x)R^3`$ with

```math
C(x)^2=\frac78\left(211+\frac{38}{x}-\frac{107}{x^2}
                            +\frac{542}{x^3}\right).
```

Here are the row inequalities also needed below. Put $`v`$ for the width of the preceding strip, so $`1\le v\le k`$. Let $`A_k,B_k,L_k`$ be the coefficients of $`y,y^2,y^3`$ in

```math
[1+(x-1)y+(x-1)y^2+y^3]^2(1-y)^{-k}.
```

Baravelli's column-difference formula in Lemma 3 gives parameters $`\alpha,\beta`$ with $`|\alpha|\le R^v`$, $`|\beta|\le vR^v`$. At starting depth two they are $`\alpha=(-\lambda)^v,\ \beta=-v\alpha`$. At depth three one has $`|\alpha|\le1,\ \beta=(-\lambda)^v`$, and at larger depths both moduli are at most one. The bottom contribution to the filtered rows two and three has moduli $`R^k|B_k+\alpha|`$ and $`R^k|L_k+A_k\alpha-\beta|`$. The missing lower terms are binary digits $`\eta_i`$ of the terminal drop, extended by zeros below it, with $`\eta_{-1}=0`$. The two boundary corrections are

```math
E_2=(x^2-1)\eta_{-2}-2(x-1)\eta_{-3}+\eta_{-4},
 \qquad E_3=-2(x-1)\eta_{-2}+\eta_{-3}.
```

The positive and negative contributions separately have modulus at most $`x^2`$. Hence

**Equation (1)**

```math
\max\{|B_k+\alpha|,\ |L_k+A_k\alpha-\beta|\}
 \lt  C(x)R^{3-k}+x^2R^{-k}.
```

For $`k=4`$ we have $`B_4=x^2+8x+1`$, while $`|\alpha|\le x^2`$. Formula (1) gives $`8R^3\lt C(x)`$. If $`R\ge13/10`$ then $`x\gt 5/3`$ and $`C(x)^2\lt (7/8)[211+38(3/5)+542(3/5)^3]\lt (7/8)351`$. But $`[8(13/10)^3]^2\gt (7/8)351`$. Thus $`R\lt 13/10`$.

For $`k=3`$, the second-row coefficient is $`B_3=x^2+6x-1`$. As $`|\alpha|\le R^3`$, (1) implies

```math
R^4-R^3+6R^2-R-1\lt C(x).
```

The left side increases on $`R\ge1`$. At $`R=8/5`$ it equals $`9511/625\gt 76/5`$. For $`R\ge8/5`$ we have $`x\gt 5/2`$ and $`C(x)^2\lt (7/8)[211+38(2/5)+542(2/5)^3]\lt (76/5)^2`$. This proves $`R\lt 8/5`$. Nonexpanding conjugates satisfy either stated bound automatically.

## Cubic fields with a complex pair

Let $`s,\lambda,\bar\lambda`$ be the three conjugates. Their product $`sR^2`$ is a positive integer, less than $`(1/2)(8/5)^2\lt 2`$. It equals one, and consequently $`25/64\lt s\lt 1/2`$ and $`R\gt \sqrt2`$. Width four is already excluded by the preceding bound. Write the minimal polynomial as $`X^3+aX^2+bX-1`$. The trace gives $`-3\le a\le2`$. For each of these six $`a`$, the expression $`b=1/s-s^2-as`$ strictly decreases on $`[25/64,1/2]`$. The integers between its values at the endpoints yield precisely the four candidate pairs in the table.

At width three, $`A_3=1+2x`$ and $`L_3=5x^2+8x-1`$. The right side of (1) is $`C(x)+R\lt 17`$. Indeed the rational function in parentheses defining $`C(x)^2`$ decreases for $`x\ge2`$ because $`38x^2-214x+1626\gt 0`$. Its value at two is $`271`$, and $`(7/8)271\lt (77/5)^2`$. Since $`R\lt 8/5`$, the assertion follows.

For a starting depth at least three, the third-row modulus is at least $`L_3-A_3-R^3\gt 25`$, using $`x\gt 2`$ and $`R^3\lt 5`$. It remains to consider a starting depth of two. The square of the third-row modulus is then

```math
T_v=L_3^2+(A_3+v)^2x^v+2L_3(A_3+v)m_v,\qquad
 m_v=\operatorname{Re}((-\lambda)^v),\quad 1\le v\le3.
```

The table gives exact integer lower bounds for these squares. In each row $`h/10^5\lt s\lt (h+1)/10^5`$.

| $`a`$ | $`b`$ | $`h`$ | $`T_1`$ | $`T_2`$ | $`T_3`$ |
|---|---|---:|---:|---:|---:|
| $`-2`$ | $`3`$ | 43015 | 1627 | 1561 | 5663 |
| $`0`$ | $`2`$ | 45339 | 1888 | 668 | 1435 |
| $`1`$ | $`2`$ | 39264 | 3323 | 1786 | 309 |
| $`2`$ | $`1`$ | 46557 | 2234 | 2296 | 1929 |

To reproduce the integers, substitute the interval endpoints into the cubic, obtaining opposite signs. On $`[25/64,1/2]`$ the admissible value is unique since $`1/s-s^2-as`$ strictly decreases. In closed rational interval arithmetic take $`x=1/s`$, $`A_3=1+2x`$, $`L_3=5x^2+8x-1`$, $`m_0=1`$, $`m_1=(a+s)/2`$, and $`m_j=2m_1m_{j-1}-x m_{j-2}`$ for $`j=2,3`$. Evaluate the displayed $`T_v`$ and round its lower endpoint down. The recursion follows from $`|-\lambda|^2=x`$ and $`\operatorname{Re}(-\lambda)=(a+s)/2`$. Every entry exceeds $`17^2=289`$, contradicting (1). [Exact interval and kernel-energy certificate](../code/verify_unit_end_strip.py)

## Consequence for finite four-point products

Let $`d\ge1,\ w\gt qd`$ and $`P=H(x^d)+x^w`$. If $`PB`$ is binary with $`B(0)=1`$ and $`B`$ finite nonnegative, the [binary-prefix tree and residue-circle estimate](four-point-inner-ray.md) give an effective bound on $`\lfloor w/d\rfloor`$ whenever an admissible ray is impossible. That implication only uses the definition of the ray, regardless of the short endpoint weight. The [finite weight reduction](four-point-inner-ratio.md) retains $`t=1`$ for $`q\ne2p`$. Above a computable threshold it places $`s`$ on a finite computable list depending only on $`p,q`$. The exceptional $`q=2p`$ has already been excluded at degree $`qd`$. Taking the maximum of the fixed-weight thresholds therefore yields a single computable bound for all weights in either range of the theorem, including all non-totally-real cubic weights across that fixed ratio. The scale $`d`$, residue of $`w`$, and cofactor length remain unrestricted. The argument leaves admissible rays of higher degree in the complementary ratio range open.

## Consequence for both summands

For every fixed coprime $`p\lt q`$ there is a computable $`K(p,q)`$ such that if $`w\ge K(p,q)d`$ and the joint field of the normalized inner weights $`s,t`$ has degree at most three, a uniform sum forces both summands to be uniform. Here $`0\lt s,t\le1`$, including $`t=1`$. If $`q\gt 4\lfloor p/2\rfloor`$, the same holds with no degree restriction. Indeed, for $`t\lt 1`$ use the [weight-independent theorem](four-point-inner-ratio.md). For $`t=1`$ and $`s\lt 1`$, a real coefficient field of degree at most three is either totally real or is a cubic field with a complex pair. Apply [totally real fairness](four-point-totally-real-reflection.md) in the first case and the strip theorem above in the second. For $`s=t=1`$, division by the monic-at-zero integer polynomial gives nonnegative integer cofactor coefficients, all at most one.

Combining the [whole-period strip argument](four-point-unit-end-large-conjugate.md) with the [fourteen-digit proof for the exceptional ratio](four-point-unit-two-three-cutoff.md) shows that every conjugate of a weight admitting a ray must in fact have modulus strictly below $`4/3`$. Thus the cubic exclusion also follows directly from the positive integer norm $`s|\lambda|^2`$ and $`s\lt 1/2`$, without the twelve-entry check. In the unit-weight case $`(p,q)=(2,3)`$ the explicit cutoff is $`88`$.
