# An unfair four-point factor of a repeated word already factors one cell

**English** · [简体中文](four-point-exact-repetition.zh-CN.md)

Let $`F`$ be a polynomial with coefficients in $`\{0,1\}`$, constant term one and degree $`f`$. For integers $`m\gt f`$ and $`\ell\ge1`$, the polynomial $`F G_\ell`$, where $`G_\ell=\sum_{j=0}^{\ell-1}x^{jm}`$, consists of $`\ell`$ disjoint copies of $`F`$. Fix a four-point factor with normalized weights

```math
P=1+s x^u+t x^v+x^w,\qquad 0\lt u\lt v\lt w,\qquad 0\lt s,t\le1.
```

**Theorem.** Suppose at least one of $`s,t`$ is less than one. There exists a polynomial $`B`$ with nonnegative real coefficients satisfying $`PB=F G_\ell`$ if and only if there exists such a $`B_0`$ satisfying $`PB_0=F`$. In every realization $`B=B_0G_\ell`$. Thus for the same fixed $`P,F`$, one successful period and repeat count give a realization at every $`m\gt f`$ and every $`\ell\ge1`$. The two inner weights may coincide, and the exponents may have a common divisor.

In probabilistic terms, divide each factor's probabilities by the probability of its least support point and shift that point to zero. A uniform sum gives the binary polynomial $`C=PB`$. The normalized factors have unit endpoint coefficients. A fractional weight makes the four-point factor nonuniform.

## A common period for all roots of unity of the factor

Suppose $`PB`$ is binary in a finite nonnegative realization. The roots of $`P`$ are algebraic integers because they are roots of the monic integral polynomial $`PB`$. Since $`P`$ is monic, its coefficients are algebraic integers as well. The field $`K=\mathbb Q(s,t)`$ must have a nonreal embedding. Otherwise the totally real weight theorem would force both factors to be binary. [Proof of the totally real weight theorem](four-point-totally-real-reflection.md)

Put $`d=v-u`$ and let $`\zeta`$ be a root of unity with $`P(\zeta)=0`$. Dividing the root equation by $`\zeta^u`$ and taking its complex conjugate gives

```math
s+t\zeta^d=-\zeta^{-u}(1+\zeta^w),\qquad
s+t\zeta^{-d}=-\zeta^u(1+\zeta^{-w}).
```

If $`\zeta^d\ne\zeta^{-d}`$, these equations determine both $`s`$ and $`t`$ in $`\mathbb Q(\zeta)\cap\mathbb R`$. Every subfield of this real cyclotomic field is totally real, contradicting the condition on $`K`$. Therefore $`\zeta^d=\pm1`$.

- For $`s\ne t`$, both signs give $`s+t\zeta^d\ne0`$. Equating the two right sides and cancelling $`1+\zeta^w`$ gives $`\zeta^{w-2u}=1`$. Set $`h=\gcd(2d,|w-2u|)`$. If $`w\ne2u`$, then $`h\le |w-2u|\lt w`$. If $`w=2u`$, then $`h=2(v-u)\lt w`$ because $`v\lt2u`$.
- For $`s=t`$, the positive sign would give $`2s=-\zeta^{-u}(1+\zeta^w)`$. Then $`K=\mathbb Q(s)`$ would be a subfield of the same real cyclotomic field. Thus $`\zeta^d=\zeta^w=-1`$. Set $`h=\gcd(2d,w-d)`$. Both $`\zeta^{2d}`$ and $`\zeta^{w-d}`$ are one, and $`1\le h\le w-d\lt w`$.

In either case a single integer $`0\lt h\lt w`$ satisfies $`\zeta^h=1`$ for every root of unity of $`P`$. The same choice works if $`P`$ has no roots of unity.

## The terminal zeros force the cofactor to repeat

Set $`M=m\ell`$. Pad the coefficient sequence $`b_n`$ of $`B`$ with zeros up to index $`M-1`$, then extend it periodically. Since $`\deg(PB)=f+(\ell-1)m\lt M`$, convolution by $`P`$ on $`\mathbb Z/M\mathbb Z`$ gives exactly the repeated output. Its invariance under translation by $`m`$ gives $`P*Y=0`$ for the cyclic difference $`Y_n=b_n-b_{n-m}`$.

The finite Fourier transform diagonalizes cyclic convolution. A nonzero Fourier coefficient of $`Y`$ can occur only at a character whose value at one (or its inverse, according to convention) is a root of $`P`$. Its order divides both $`M`$ and $`h`$. Thus $`\gcd(M,h)`$ is a period of $`Y`$, regardless of the multiplicities of the roots of $`P`$.

The degree of the cofactor is $`f+(\ell-1)m-w`$, so its final string of zeros on the cycle has length

```math
M-1-\deg B=w+m-1-f\ge w.
```

On this string $`Y_n=-b_{n-m}\le0`$. Its length covers a full period of $`Y`$, so $`Y_n\le0`$ everywhere. The sum of a cyclic difference is zero, forcing $`Y=0`$. Consequently $`b`$ repeats in blocks of length $`m`$. Taking $`B_0=\sum_{n=0}^{m-1}b_nx^n`$ gives the ordinary polynomial identity $`B=B_0G_\ell`$. Cancelling $`G_\ell`$ yields $`PB_0=F`$ with $`B_0\ge0`$ coefficientwise. Conversely, multiplying a single-cell cofactor by $`G_\ell`$ gives the required realization.

If $`H`$ is the reduced denominator of $`F/[P(1-x^m)]`$, the test $`H\mid 1-x^{m\ell}`$ is equivalent to polynomial divisibility $`P\mid F G_\ell`$. This follows by writing $`G_\ell=(1-x^{m\ell})/(1-x^m)`$. The theorem gives a necessary and sufficient test for a finite **nonnegative** cofactor by division on one cell. It requires $`P\mid F`$ and every coefficient of $`F/P`$ to be nonnegative. [Earlier finite decision for repeated words](four-point-repeated-cells.md)

The fractional-weight hypothesis is necessary. Take $`F=1+x`$, $`m=2`$ and $`\ell=6`$. Then $`FG_6=(1+x^3+x^6+x^9)(1+x+x^2)`$. The displayed four-point factor is fair and its degree exceeds $`\deg F`$.

## Deleting cells when one run is isolated

Let $`J`$ be a nonempty finite set of nonnegative integers, with $`\min J=0`$ after translation, and put $`C_J=F\sum_{j\in J}x^{jm}`$. Select a maximal run $`a,a+1,\ldots,a+r-1`$ of $`J`$. Suppose every occupied site of this run is at distance greater than $`w`$ from every occupied site belonging to another run. An outer side with no other run satisfies this condition automatically.

Under this hypothesis $`PB=C_J`$ has a finite nonnegative solution exactly when $`PB_0=F`$ does, and its cofactor is $`B=B_0\sum_{j\in J}x^{jm}`$. Write $`E=\{0,u,v,w\}`$. Each positive coefficient $`b_i`$ contributes a translate $`i+E`$ of diameter $`w`$, entirely contained in the output support by nonnegativity. A translate meeting the selected run therefore lies wholly in it. Collect those coefficients. Their least index is $`am`$ since $`\min E=0`$ and the run begins at $`am`$. Shifting down by $`am`$ gives a nonnegative cofactor for $`F G_r`$, whose constant term forces the cofactor's constant term to be one. The theorem gives $`PB_0=F`$. Multiplying by the position sum now gives a cofactor for all of $`C_J`$, unique by cancellation of $`P`$.

If $`w\lt 2m-f`$, every deleted cell puts adjacent surviving runs at distance at least $`2m-f\gt w`$. The conclusion then holds for **every** choice of the surviving cells. At $`w=2m-f`$ the distance estimate permits a translate of diameter $`w`$ to meet both runs.

**Cells with at most thirteen occupied sites.** Every finite binary product with an unfair four-point factor has at least fourteen occupied sites. If $`F(1)\le13`$, applying that bound to $`PB_0=F`$ excludes an unfair four-point factor of any full repetition and of any deletion pattern satisfying the isolation hypothesis above. This corollary concerns factorizations with a four-point factor. The general fairness question for arbitrary four-point inputs remains open. [Fourteen-site bound and residue coverage](four-point-output-residues.md)
