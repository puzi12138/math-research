# A computable distant-endpoint bound through degree five

**English** · [简体中文](four-point-unit-end-degree-five.zh-CN.md)

Fix coprime positive integers $`p\lt q`$. There is a computable $`K_5(p,q)`$ with the following property. Suppose that $`d\ge1`$, $`w\gt qd`$, $`0\lt s,t\le1`$, and

```math
(1+s x^{pd}+t x^{qd}+x^w)B(x)=C(x),
```

where $`B`$ is a finite nonnegative polynomial, $`B(0)=1`$, and every coefficient of $`C`$ is zero or one. If $`[\mathbb Q(s,t):\mathbb Q]\le5`$ and $`\lfloor w/d\rfloor\ge K_5(p,q)`$, both factors are binary. The bound is uniform in the weights, in $`d`$, in $`w\bmod d`$, and in the length of $`B`$. The ratio $`p:q`$ is fixed. The proof gives an algorithm for $`K_5`$, without a numerical value for a general ratio.

The [fixed-ratio theorem for $`t\lt 1`$](four-point-inner-ratio.md) already allows unbounded degree. Here we prove that when $`t=1`$ and $`0\lt s\lt 1`$, **no admissible ray exists in degrees four or five**. This includes the weights passing the earlier strict $`4/3`$ bound on all conjugate moduli.

## The geometric alternatives

For $`H(z)=1+s z^p+z^q`$, a ray means a binary series $`F`$ with $`F(0)=1`$, all coefficients of $`F/H`$ in $`[0,1]`$, and cancellation by $`F`$ of every open-disk root of every conjugate of $`H`$, with multiplicity. Earlier strip results show that an admissible ray has $`s\lt 1/2`$, all conjugates of $`s`$ of modulus $`\lt 4/3`$, and largest strip width $`k=3`$ or $`4`$. The shape of a strip is read from the physical nonnegative coefficients, before choosing an embedding. [One-sided strip theorem](four-point-unit-end-strip.md) · [Strict modulus bound](four-point-unit-end-large-conjugate.md)

Choose a widest strip. Denote by $`v\le k`$ the preceding **strip width**, and take any conjugate $`\lambda`$ with $`R=|\lambda|\gt 1`$. Write $`x=R^2`$ and put

```math
A=k+2(x-1),\qquad L_3=5x^2+8x-1,\qquad L_4=6x^2+16x .
```

These are the first and third coefficients of $`[1+(x-1)y+(x-1)y^2+y^3]^2(1-y)^{-k}`$. The terminal third row gives

```math
R^k|L_k+A\alpha-\beta|\lt U(x),\qquad
U(x)=\sqrt{\tfrac78(211x^3+38x^2-107x+542)}
       +\max\{1,2(x-1)\}.
```

Indeed the Fourier calculation bounds the squared norm by the product of a factor $`\lt 7/2`$ and the energy $`(211x^3+38x^2-107x+542)/4`$. The remaining row correction is $`-2(x-1)\eta_{-2}+\eta_{-3}`$ with binary $`\eta_i`$. [Energy computation](four-point-unit-end-strip.md) · [Baravelli, Lemma 3, §4 and Appendix A](https://hexagonmath.org/pdf/2611.00674v2)

* For entry depth two, $`\alpha=(-\lambda)^v`$ and $`\beta=-v\alpha`$. Take $`D=|L_k+(A+v)(-\lambda)^v|`$.
* At depth at least three, the new row two is below the preceding strip. Its corrected difference is the binary cofactor digit plus the corresponding binary output digit minus one divided by $`\lambda`$, i.e. $`\alpha=b+(c-1)/\lambda`$. If $`b=1`$, then $`c=1`$. Thus $`\alpha\in\{0,1,-1/\lambda\}`$. At depth three $`|\beta|=R^v`$; at larger depth $`|\beta|\le1`$. Taking the real part supplies the lower bound $`D=L_k-A\max(0,\operatorname{Re}\lambda/x)-R^k`$.

In both cases $`R^k D\lt U(x)`$ is necessary. For fixed geometry this must hold for **every** expanding conjugate. To contradict it one can choose a different conjugate for each geometry. Width three gives four cases (three preceding widths at depth two and one combined deep case). Width four gives five.

## Exact arithmetic

The minimal polynomial of $`s`$ is monic and integral. Write $`n`$ for its degree. Its nonzero absolute norm is $`\lt (1/2)(4/3)^{n-1}`$, excluding $`n\le3`$. In degrees four and five the norm has absolute value one. Consequently $`s\gt (3/4)^{n-1}`$ and there cannot be a second root of modulus at most $`1/2`$. The minimal polynomial changes sign between $`(3/4)^{n-1}`$ and $`1/2`$. The bounds on its middle coefficients, in descending order, are $`(5,10,9)`$ for quartics and $`(6,17,23,15)`$ for quintics, by elementary symmetric functions; the constant is $`\pm1`$.

Enumerate these integer boxes. Test the two signs, then apply the real Schur recursion to $`3^n f(4z/3)`$. For a row $`(a_0,\ldots,a_m)`$ in descending order require $`|a_m|\lt |a_0|`$ and replace it by $`(a_0a_i-a_m a_{m-i})_{0\le i\lt m}`$. This step is necessary by Rouché on the unit circle applied to the polynomial and its reverse: after subtraction the new numerator has a zero at zero, which is removed. No quartics remain. There are 19 quintics, 18 with constant $`-1`$ and one with constant $`+1`$.

For each quintic the accompanying text file lists Gaussian rational centers $`c`$, in units of $`10^{-5}`$. The verifier certifies a root in $`|z-c|\lt 2\cdot10^{-5}`$ by showing the linear Taylor term dominates the constant and all higher terms on that circle. The conjugate used in a case belongs to the minimal polynomial of the hypothetical $`s`$. The test does not require finding every expanding root.

For each root disk, evaluate a rational lower bound for $`R^kD/U(x)`$. At depth two the variation of $`(-z)^v`$ from its central value is at most $`vR_{\rm hi}^{v-1}|z-c|`$; the remaining factors are enclosed by monotonicity and elementary interval bounds. For each of the $`19(4+5)=171`$ cases at least one disk proves the ratio **strictly greater than $`21/20`$**. Thus all candidates contradict the third row. The integer grid used to locate the centers affects only the size of the certificate. All root inclusions and decisions use rational arithmetic. A second computation used the Cayley–Hurwitz determinants and independently isolated real and complex roots. [Full verifier](../code/verify_quintic_strip.py) · [Root disks](../code/quintic-strip-root-centers.txt) · [Independent audit](../code/verify_quintic_phase_by_root_isolation.py)

The second implementation first runs [Cayley–Hurwitz enumeration](../code/verify_unit_weight_low_degree_hurwitz.py) to produce the [19 candidates](../code/unit-weight-quintic-candidates.json), then uses SymPy 1.13.3 for rational root isolation. Its [171 certified margins](../code/unit-weight-quintic-phase-independent.json) give a smallest lower bound of 1.622084 for the additive difference.

## Returning to a finite product

Any coefficient $`s`$ in such a finite product is an algebraic integer because its monic factor has roots among those of $`C`$. Every conjugate satisfies $`|\sigma(s)|\le3`$ when $`t=1`$: let $`D_0=\{\sigma(b_n):n\in\mathbb Z\}`$, extending by zero. For $`b_n\gt 0`$ row $`n+pd`$ has target one, so $`1-\sigma(s)\sigma(b_n)`$ lies in $`D_0+D_0+D_0`$. The same inclusion holds for $`b_n=0`$ using $`1,0,0`$. Since $`D_0`$ contains zero and one, taking diameters proves the bound. For degree at most five, elementary symmetric functions now give a finite computable list for all physical $`s`$, even before passing to rays.

For each listed $`0\lt s\lt 1`$, grow the binary prefix tree. A prefix is discarded upon a failure of physical nonnegativity or the upper bound one, or a certified nonzero derivative at an interior root for all continuations. The tree terminates in the absence of a ray. The residue-class circle estimate converts its depth and the strict derivative lower bounds into a computable cutoff uniform in $`d`$ and $`\deg B`$. This last implication does not require $`t\lt 1`$. Take the maximum over the finite list. For $`s=t=1`$ integral division and coefficientwise nonnegativity give a binary $`B`$. This proves the theorem. The universal four-point assertion, including arbitrary normalized spans at each ratio, remains open. [Prefix-tree cutoff and residue estimate](four-point-inner-ray.md)
