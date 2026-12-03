# A distant endpoint with two fixed inner steps

**English** · [简体中文](four-point-inner-ray.zh-CN.md)

**Theorem.** Fix relatively prime integers $`0\lt p\lt q`$ and real algebraic integers $`0\lt s\le1`$, $`0\lt t\lt 1`$. There is a computable $`K=K(p,q,s,t)`$ such that

```math
(1+s x^{pd}+t x^{qd}+x^w) B=C,
```

```math
B(0)=1,\qquad B\in\mathbb R_{\ge0}[x],
```

```math
C\in\{0,1\}[x]\quad\Longrightarrow\quad\lfloor w/d\rfloor\lt K.
```

for every integer $`d\ge1`$ and $`w\gt qd`$. The sum $`s+t`$, the residue of $`w`$ modulo $`d`$, the degree of $`B`$, and the presence or multiplicity of conjugate roots on the unit circle impose no further conditions. The threshold uses the fixed inner weights.

Set $`L=\mathbb Q(s,t)`$ and $`H=1+s z^p+t z^q`$. We first prove that a certain infinite binary output on the nonnegative integers cannot occur. We then turn this obstruction into an effective bound on finite products.

## An admissible infinite output

Let $`F(z)=\sum_{n\ge0}f_nz^n`$, with $`f_0=1`$ and each $`f_n`$ zero or one. Write $`Z=F/H=\sum_{n\ge0}z_nz^n`$ formally and extend both coefficient sequences by zero at negative indices. The $`z_n`$ are algebraic integers in $`L`$ by the recurrence with constant coefficient one. We impose two conditions.

1. Every physical coefficient $`z_n`$ is in $`[0,1]`$.
2. For every embedding $`\sigma:L\hookrightarrow\mathbb C`$, the analytic binary series $`F`$ vanishes to the full multiplicity of each root of $`H_\sigma=1+\sigma(s)z^p+\sigma(t)z^q`$ in the open unit disk.

The second condition makes the series $`\sum_n\sigma(z_n)z^n=F/H_\sigma`$ holomorphic in that disk. We show that no $`F`$ satisfies both conditions.

**Backward uniqueness.** Suppose two physical sequences with values in $`[0,1]`$ have binary outputs under convolution with $`H`$. If the sequences agree at $`i,\ldots,i+q-1`$, their output difference in row $`i+q-1`$ equals $`t`$ times their coefficient difference at $`i-1`$. Its absolute value is at most $`t\lt 1`$. The outputs are integers, so the outputs and the two coefficients agree there. Induction gives agreement at every earlier coefficient. Consequently a normalized sequence with a zero negative half-line cannot acquire a periodic tail. Indeed the bilateral extension of that tail stays in $`[0,1]`$ and has binary output, by periodicity. Backward uniqueness would identify it with the entire sequence. Its zero negative half-line then forces it to vanish at zero as well.

### Infinitely many missing digits

Fix $`\sigma`$, write $`a=\sigma(s)`$, $`b=\sigma(t)`$, and let $`A`$ be the invertible $`q`$-dimensional companion matrix whose first row has entries $`-a`$ at position $`p`$, $`-b`$ at position $`q`$, and zero elsewhere, with ones on the subdiagonal. Put $`e_1=(1,0,\ldots,0)^T`$. The state

```math
X_n=\bigl(\sigma(z_{n-i})\bigr)_{0\le i\lt q},
```

```math
X_n=A X_{n-1}+e_1 f_n.
```

The eigenvalues of $`A`$ are the inverses of the roots of $`H_\sigma`$. Let $`\Pi_\lt ,\Pi_\gt ,\Pi_c`$ denote its spectral projections for moduli less than, greater than, and equal to one. The parts off the circle are uniformly bounded in $`n`$, since

```math
\Pi_\lt X_n=\sum_{j\ge0} A^j\Pi_\lt  e_1 f_{n-j},
```

```math
\Pi_\gt X_n=-\sum_{j\ge1} A^{-j}\Pi_\gt  e_1 f_{n+j}.
```

The first identity uses the zero past. In the second, forward iteration leaves $`A^{-m}\Pi_\gt  X_{n+m}`$, which tends to zero as $`m\to\infty`$. Holomorphy in the open disk bounds the exponential growth rate of $`X_n`$ by one. Both displayed kernels are absolutely summable, including for repeated eigenvalues.

At a missing digit $`f_n=0`$, physical nonnegativity gives $`z_n=z_{n-p}=z_{n-q}=0`$. These equalities survive every embedding. For $`e\in\{0,p,q\}`$, backward iteration gives

```math
\begin{aligned}e_1^T A^{-e}X_n&=e_1^T X_{n-e}\\&\quad+\sum_{j=0}^{e-1} e_1^T A^{j-e}e_1 f_{n-j}.\end{aligned}
```

The first term is zero and the sum is bounded by a constant depending only on $`A,e`$. Subtracting the bounded off-circle parts bounds the three evaluations $`e_1^TA^{-e}\Pi_c X_n`$.

The map $`v\mapsto(e_1^T A^{-e}v)_{e=0,p,q}`$ is injective on the unit spectral subspace. For a unit root $`\zeta`$ of $`H_\sigma`$, the point $`a\zeta^p`$ lies on the two circles of radii $`|a|,|b|`$ centered at $`0,-1`$. These circles meet in at most two points. The pair $`(\zeta^p,\zeta^q)`$ determines $`\zeta`$ since $`\gcd(p,q)=1`$. Two distinct simple roots therefore give independent columns $`(1,\zeta^p,\zeta^q)^T`$. At a multiple root,

```math
a\zeta^p=-q/(q-p),\qquad b\zeta^q=p/(q-p).
```

The circles are tangent, so there is no other unit root. The second logarithmic derivative $`(z\,d/dz)^2H_\sigma(\zeta)=pq`$ is nonzero. This root has multiplicity two. Its two homogeneous scalar modes have the form $`\lambda^n`$ and $`n\lambda^n`$, with $`\lambda=1/\zeta`$. Evaluating at $`n=0,-p,-q`$ gives independent columns as well. Injectivity in finite dimension bounds the entire unit part of the state at each missing digit.

All embeddings thus bound every coordinate of the state at missing digits by constants independent of $`n`$. The algebraic integers in a fixed number field with bounded images under all embeddings form a finite set. For example, their monic characteristic polynomials over $`\mathbb Q`$ have bounded integer coefficients. Hence only finitely many physical $`q`$-coordinate states occur at missing digits. Two of those digits, say $`n_1\lt n_2`$, have the same complete state. Keep the sequence through $`n_1`$ and repeat the block from $`n_1+1`$ through $`n_2`$ indefinitely. Equality of the states makes all recurrences hold across each join. All cofactor coefficients stay in $`[0,1]`$ and all outputs stay binary. This eventually periodic sequence contradicts backward uniqueness. The proof needs bounds only at the missing digits.

### Finitely many missing digits

In this case $`Q=(1-z)F`$ is an integer polynomial. If $`\rho`$ is a root of $`H`$ at which $`Q`$ does not cancel the full multiplicity, every conjugate of $`\rho`$ has modulus at least one. Indeed, extend a given embedding of $`\mathbb Q(\rho)`$ to a splitting field containing $`L`$. Multiplicities in $`H`$ transfer to those in the conjugate $`H_\sigma`$, and multiplicities in the rational polynomial $`Q`$ are unchanged. An image inside the disk contradicts condition 2. Also $`H(1)\gt 0`$.

The inverse of $`\rho`$ is an algebraic integer by the monic reciprocal equation of $`H`$. Its conjugates all have modulus at most one, so it is a root of unity. To see this, the monic integer characteristic polynomials of its positive powers have fixed degree and bounded coefficients. The powers thus lie in a finite set, and two coincide. Every pole of the physical rational function $`Z=Q/((1-z)H)`$ is consequently a root of unity. Each pole is simple because $`|Z(r\eta)|\le(1-r)^{-1}`$ for $`0\lt r\lt 1`$, $`|\eta|=1`$, by condition 1. After polynomial division, its proper rational part has denominator dividing $`1-z^M`$ for some $`M`$. Its coefficients are eventually periodic. Backward uniqueness again contradicts $`z_0=1`$. This completes the infinite-output proof.

## An effective threshold for finite products

Write $`w=kd+b`$, $`0\le b\lt d`$. For a finite witness, extend $`\sigma`$ coefficientwise to the cofactor by the recursion $`B=C/P`$. Form the residue polynomials $`B_i(z)=\sum_{j\ge0}\sigma(b_{i+jd})z^j`$ and $`C_i(z)=\sum_{j\ge0}c_{i+jd}z^j`$, $`0\le i\lt d`$. On $`|z|=r\lt 1`$ put $`m_r=\min_{|z|=r}|H_\sigma(z)|\gt 0`$, choosing $`r`$ to avoid root moduli. The row equations are

```math
C_i=H_\sigma B_i+z^{\,k+\mathbf1_{i\lt b}} B_{(i-b)\bmod d}.
```

Since $`\|C_i\|_r\le1/(1-r)`$, a row of largest $`\|B_i\|_r`$ gives $`\max_i\|B_i\|_r\le2/((1-r)m_r)`$ whenever $`r^k\le m_r/2`$. Here $`\|\cdot\|_r`$ denotes the supremum on the circle. If $`\zeta`$ is an interior root, choose $`|\zeta|\lt r\lt 1`$. For each $`j`$ below its multiplicity, Cauchy's derivative estimate gives

```math
\frac{|C_0^{(j)}(\zeta)|}{j!}
 \le \frac{2 r^k}{(1-r)m_r(r-|\zeta|)^j}.\qquad\text{(1)}
```

Both $`r`$ and a positive rational lower bound for $`m_r`$ can be found by algebraic root isolation. This estimate has no dependence on $`d`$ or on $`\deg B`$. The coefficients of the *physical* quotient $`C_0/H`$ at indices $`0,\ldots,k-1`$ are precisely the corresponding $`b_{jd}`$.

Here is a terminating procedure. At each depth enumerate all binary prefixes starting at one. Discard a prefix if physical formal division has produced a coefficient outside $`[0,1]`$, using exact algebraic comparisons. Also discard a prefix if it certifies a positive lower bound for $`|F^{(j)}(\zeta)|/j!`$ for every binary completion, for some interior conjugate root $`\zeta`$ and order $`j`$ below its multiplicity. With last specified index $`N\ge j`$, the error in the prefix derivative divided by $`j!`$ is at most

```math
\sum_{n\gt N}\binom n j|\zeta|^{n-j}.
```

This is an effectively computable algebraic quantity tending to zero. A strict comparison with the absolute prefix derivative certifies the desired lower bound. If arbitrarily deep prefixes survived, a finitely branching tree would supply an infinite word satisfying both conditions. Any nonzero derivative would eventually pass the strict test, and any bad physical coefficient has a finite index. The infinite-output proof excludes this word, hence all prefixes are discarded by some finite depth.

For a finite witness, take its actual zero-residue output $`C_0`$ extended by zeros. Choose $`K`$ larger than the successful tree depth and large enough that (1) is smaller than each recorded positive derivative lower bound when $`k\ge K`$. Include the finitely many constraints $`r^k\le m_r/2`$. These choices terminate and exclude every $`k\ge K`$. If the tree used only physical exclusions, taking $`K`$ larger than its depth suffices. This procedure gives a computable bound without assuming a bound on the cofactor or enumerating candidate spans.

[Weight-independent theorem](four-point-inner-ratio.md)
