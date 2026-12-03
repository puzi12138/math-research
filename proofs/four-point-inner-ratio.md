# A weight-independent bound on a distant fourth exponent

**English** · [简体中文](four-point-inner-ratio.zh-CN.md)

**Theorem.** For each pair of coprime positive integers $`p\lt q`$ there is an effectively computable integer $`K(p,q)`$ with the following property. Let $`d\ge1`$, $`w\gt qd`$, $`0\lt s\le1`$ and $`0\lt t\lt 1`$. If

```math
P=1+s x^{pd}+t x^{qd}+x^w,
```

```math
PB=C,\qquad B(0)=1,
```

```math
B\in\mathbb R_{\ge0}[x],\qquad C\in\{0,1\}[x],
```

then $`\lfloor w/d\rfloor\lt K(p,q)`$. This holds for all real weights in the stated intervals, all residues of $`w`$ modulo $`d`$, and arbitrary finite cofactor span. Exactness makes the weights algebraic integers. There is no degree bound. The theorem covers both $`s+t\le1`$ and $`s+t\gt1`$.

For $`(p,q)=(1,2)`$ the existing gap theorem gives $`K=10^9`$ even if $`t=1`$ and $`s\lt 1`$. Its independent proof uses two rows of coefficients and a Fourier estimate. The argument below covers $`q\ne 2p`$. [Proof for the ratio 1:2](four-point-inner-ratio-one-two.md)

## Two reductions

Both factors are monic, since each coefficient is at most one and the two leading coefficients multiply to one. Thus the coefficients of $`P`$ are algebraic integers by the root description, and those of $`B`$ belong to $`\mathbb Z[s,t]`$ by division at zero. Work in a finite normal extension containing all roots and coefficients under consideration. Write $`g`$ for a uniformly sampled automorphism. The images of each individual number are its distinct conjugates with equal frequencies.

Put $`k=\lfloor w/d\rfloor`$, $`H(z)=1+sz^p+tz^q`$ and $`D(X)=X^q+sX^{q-p}+t`$. A previously proved radial bound supplies a computable $`M=M(p,q)\gt 1`$ with $`|g s|,|g t|\le M`$ for every realization. In detail one can use $`u=pd`$, $`v=qd`$ and $`\xi=2^{-(q-p)/p}`$ to bound $`|g s|\lt (3\xi+\sqrt{9\xi^2+4})/(1-\xi)`$ and $`|g t|\lt |g s|+2`$. All conjugates of each root of the monic $`D`$ consequently have modulus at most $`R=1+M`$, taking a larger rational constant if necessary. Each such root is a nonzero algebraic integer. [Radial inequality](four-point-inner-ratio-estimates.md)

We will reduce the weights to an effective finite list whenever $`k`$ exceeds a threshold depending only on $`p,q`$. At each fixed pair on that list with $`0\lt t\lt 1`$, the companion ray theorem gives an effective upper bound on $`k`$, with no restriction on $`s+t`$. Taking the maximum handles the list. [Fixed-weight ray theorem](four-point-inner-ray.md)

## Concentration of conjugates near the circle

**Lemma.** Given $`0\lt \delta,\beta\lt 1`$, one can compute $`k_0,D_0`$ from $`p,q,\delta,\beta`$ such that, if $`k\ge k_0`$, every root $`\lambda`$ of $`D`$ of absolute degree exceeding $`D_0`$ satisfies

```math
\Pr_g\bigl(1-\delta\le |g\lambda|\le1+\delta\bigr)\gt 1-\beta.
```

First fix $`\eta\gt 0`$. The zero-residue output $`f(z)=\sum_{j\ge0}c_{jd}z^j`$ is a binary polynomial with constant term one, the same for all embeddings. If $`|g\lambda|\ge1+\eta`$, set $`\zeta=1/(g\lambda)`$ and $`r_0=(1+\eta)^{-1}`$. We claim that $`|f(\zeta)|`$ tends to zero effectively and uniformly as $`k`$ grows. To see this, choose $`q+1`$ distinct rational radii strictly between $`r_0`$ and a fixed $`r_1\lt 1`$. At least one radius $`r`$ is separated from every root modulus of $`gH`$ by a uniform positive distance $`\tau`$ smaller than half the minimum spacing of the radii. On $`|z|=r`$, each factor $`1-(g\lambda_i)z`$ is bounded below by $`\min(1/2,\tau/2)`$: use the triangle inequality for $`|g\lambda_i|\le1/2`$, and the modulus separation otherwise. Thus $`|gH|\ge m\gt 0`$ there uniformly.

Write $`w=kd+b`$, $`0\le b\lt d`$. Set $`U_i=\sum_j g(b_{i+jd})z^j`$, $`V_i=\sum_j c_{i+jd}z^j`$ for $`0\le i\lt d`$, with $`j\ge0`$ and $`b_n=[x^n]B`$. Then

```math
V_i=(gH)U_i+z^{k+\mathbf1_{i\lt b}}U_{(i-b)\bmod d}.
```

At the selected circle, taking the maximum over the rows gives $`\max_i|U_i|\le2/[(1-r_1)m]`$ once $`r_1^k\le m/2`$. The same bound holds inside by the maximum principle. At $`\zeta`$ the first term vanishes, and hence $`|f(\zeta)|\le 2r_1^k/[(1-r_1)m]`$. No estimate depends on the number of residue classes.

For clarity, here is a uniform covering bound for these small values of $`f`$. Choose $`r_0\lt a\lt b'\lt 1`$, set $`L=(1-b')^{-1}`$, $`h=(a+r_0)/(a-r_0)`$ and $`m_0=\lceil\log L/\log(b'/a)\rceil`$. For all binary $`f(0)=1`$, all $`0\lt \rho\le1`$ and all $`|z|\le r_0`$, the following holds.

If $`|f(z)|\lt L^{1-h}(\rho/2)^{m_0}`$, then some zero $`\xi`$ of $`f`$ satisfies $`|\xi|\lt a`$ and $`|z-\xi|\lt\rho`$.

Indeed divide $`f`$ by the factors $`b'(z-\xi)/(b'^2-\bar\xi z)`$ for all these zeros, with multiplicity. Each factor has modulus one at $`|z|=b'`$. The quotient has modulus at most $`L`$ on that disk, and at zero it has modulus at least $`(b'/a)^m`$ if $`m`$ zeros were removed. Thus $`m\le m_0`$. Inside $`|z|\lt a`$ the quotient is zero-free. Harnack's inequality for the nonnegative harmonic function $`\log(L/|\text{quotient}|)`$ gives quotient modulus at least $`L^{1-h}`$ on $`|z|\le r_0`$. Outside the stated disks, each removed factor has modulus at least $`\rho/2`$. This proves the covering bound.

Since $`|\zeta|\ge1/R`$, choosing $`\rho\lt 1/(2R)`$ ensures that relevant centers satisfy $`|\xi|\ge1/(2R)`$. Reciprocation thus places every $`g\lambda`$ with $`|g\lambda|\ge1+\eta`$ in at most $`m_0`$ disks of radius $`2R^2\rho`$ once $`k`$ is large enough. These disks may depend on the output, but their number and radius bounds do not.

To control their masses, let $`D'`$ be the degree of a root and $`U=\max(2,2R)`$. All distances between conjugates are at most $`U`$. If at least $`\gamma D'`$ distinct conjugates belong to a union of $`m_0`$ disks of radius $`r'`$, assign each point to a single disk. At least $`\gamma^2D'^2/m_0-D'`$ ordered pairs of distinct conjugates then lie within distance $`2r'`$ by Cauchy–Schwarz. The minimal polynomial is monic integral with nonzero integral discriminant. Write $`J=\gamma^2(D')^2/m_0-D'`$ and $`W=\log(U/(2r'))`$. Then

```math
\begin{aligned}0&\le\log|\mathrm{disc}|\\ &\le D'(D'-1)\log U-JW.\end{aligned}
```

First choose $`r'`$ so small that the quadratic coefficient on the right is negative. This bounds $`D'`$ effectively. Choosing $`\rho`$ smaller still and $`k`$ large enough proves that, above a computable degree, the outer exceptional proportion is less than $`\gamma`$.

Finally the integer norm gives $`\mathbb E_g\log|g\lambda|\ge0`$. Thus the proportion with $`|g\lambda|\lt 1-\delta`$ is at most

```math
\frac{\log(1+\eta)+\gamma\log R}{-\log(1-\delta)} .
```

Take $`\eta\lt \delta`$ and $`\gamma`$ successively small enough that this bound plus $`\gamma`$ is below $`\beta`$. This proves the lemma. The order of choices is independent of the weights and of $`d`$.

## Reduction to finitely many weight pairs

For a monic polynomial $`V(X)=\sum_{j=0}^m v_jX^j`$ with all roots on the unit circle, one has $`|v_0|=1`$ and $`v_j=v_0\overline{v_{m-j}}`$. When all root moduli lie in $`[1-\delta,1+\delta]`$, these equalities hold to a uniformly computable error tending to zero with $`\delta`$ for $`m\le q`$. Replace each root by its radial projection onto the circle and compare elementary symmetric polynomials. Each coefficient error is bounded by $`2^q q(1+\delta)^{q-1}\delta`$, which also bounds the errors in the relations up to a computable factor depending only on $`q`$.

We repeatedly use the following norm test. A nonzero algebraic integer with all conjugates bounded by $`V\ge1`$ cannot have modulus at most $`\epsilon`$ on a proportion $`\nu\gt 0`$ of embeddings if $`\epsilon^\nu V^{1-\nu}\lt 1`$. A degree bound and a house bound give an effective finite list of algebraic integers by enumerating the integer coefficients of their monic minimal polynomials.

Suppose first that all $`q`$ root slots of $`D`$ have high degree. Apply the lemma with $`\beta\lt 1/(2q)`$ and take the union bound over the slots. On at least half the embeddings all roots are in the chosen thin annulus. The coefficient at $`X^p`$ vanishes, while the coefficient at $`X^{q-p}`$ is $`g s`$. Near reciprocity forces $`|g s|`$ uniformly small there. Choose $`\delta`$ using the norm test for $`s\ne0`$, with house $`M`$ and proportion $`1/2`$. The contradiction proves that above a threshold on $`k`$, one root $`\alpha`$ belongs to an effective finite list. Only now do we choose sharper thresholds for the remaining slots.

If $`\alpha`$ is repeated, $`D'(\alpha)=0`$ fixes $`s`$ and then $`D(\alpha)=0`$ fixes $`t`$. If a second distinct root belongs to any given finite list, the two equations fix $`s,t`$. In fact equality of the two $`(q-p)`$-th powers would force equality of their $`q`$-th powers as well, so their ratio is one by coprimality. A nonreal $`\alpha`$ gives such a second root by complex conjugation in the physical polynomial.

Fix a remaining real $`\alpha\ne0`$ from the first list. Restrict attention to the proportion $`1/[\mathbb Q(\alpha):\mathbb Q]`$ of embeddings fixing it. Given any $`\delta\gt 0`$, apply the lemma anew with $`\beta\lt 1/(2q[\mathbb Q(\alpha):\mathbb Q])`$. Unless a second root now has bounded degree, at least $`1/(2[\mathbb Q(\alpha):\mathbb Q])`$ of all embeddings fix $`\alpha`$ and send every other root into the thin annulus. A second low-degree root would be on a new effective finite list and has already been accounted for. If $`|\alpha|=1`$, the missing-coefficient argument applies to the full polynomial on these embeddings. Otherwise put $`S=g s`$, and on this set of embeddings write

```math
V(X)=\frac{gD(X)}{X-\alpha},
```

```math
b=v_0=-g(t)/\alpha.
```

As $`\delta`$ decreases, $`|b|`$ is uniformly close to one and $`v_1`$ is uniformly close to $`b\overline{v_{q-2}}`$. The following exhausts $`q\ne2p`$.

* If $`p\ge2`$ and $`q-p\ge2`$, then $`v_{q-2}=\alpha`$ and $`\alpha v_1=b`$. Thus $`|b(1-\alpha^2)|`$ would be arbitrarily small despite $`|\alpha|\ne1`$. Choose a sufficiently small $`\delta`$ to exclude this case.
* If $`p=1`$ and $`q\ge3`$, then $`v_{q-2}=\alpha+S`$ and $`\alpha v_1=b`$. Thus $`|\alpha(\alpha+S)-1|`$ is small. The algebraic integer $`\alpha(\alpha+s)-1`$ has uniformly bounded conjugates. The norm test on the stated proportion forces exact equality for a sufficiently small $`\delta`$, fixing $`s`$ and then $`t`$.
* If $`p\ge2`$ and $`q-p=1`$, then $`v_{q-2}=\alpha`$, $`\alpha v_1=b-S`$ and $`b=\alpha^{q-1}+S`$. Hence $`|\alpha^2S-(1-\alpha^2)\alpha^{q-1}|`$ is small. The same norm test forces this algebraic integer to vanish in the physical embedding. Again both weights are fixed.

All bounds in these three tests can be chosen by rational enclosures, since $`\alpha`$ is fixed at this stage, nonzero, and $`|\alpha|\ne1`$. We obtain a finite list of algebraic pairs above a computable threshold on $`k`$. Discard any pair outside the stated physical range or for which either weight fails to be an algebraic integer. The latter test checks whether each monic minimal polynomial over $`\mathbb Q`$ has integer coefficients. Every realized pair survives. Applying the fixed-weight theorem to this filtered list completes the proof.

At the boundary $`t=1`$, the case $`p=1`$ and $`0\lt s\lt 1`$ is impossible for every $`w\gt qd`$. For $`1\le j\lt q`$, induction gives $`b_{jd}=1-s b_{(j-1)d}\gt 0`$, starting from $`b_0=1`$. Indeed the positive incoming term forces the binary target to be one. At degree $`qd`$, the contribution from $`t b_0`$ alone is one, and the additional term $`s b_{(q-1)d}`$ is positive. For $`t=1`$ and $`p\ge2`$ the finite-list reduction still holds, but the fixed-weight ray argument uses $`t\lt 1`$. The theorem leaves the scale $`d`$ unrestricted. Realizability at smaller $`w/d`$ and general four-point fairness remain open.

For example, this excludes every sufficiently large $`d`$ in the primitive family $`\{0,3d,5d,d^2+1\}`$ throughout the stated weight range. For $`(p,q)=(2,3)`$ and $`s+t\le1`$, a separate proof gives the explicit sufficient cutoff $`128`$. The general proof does not evaluate or optimize $`K(p,q)`$. [Proof of the cutoff 128](four-point-inner-ratio-estimates.md)
