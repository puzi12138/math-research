# A reflection criterion for non-totally-real weights

**English** · [简体中文](four-point-complex-reflection-filter.zh-CN.md) · [Totally real theorem](four-point-totally-real-reflection.md)

Let $`P,B`$ be finite polynomials with nonnegative coefficients and with leading and constant coefficients equal to $`1`$. Suppose that $`C=PB`$ has coefficients in $`\{0,1\}`$. Put $`K=\mathbb Q([x^j]P:j\ge0)`$, $`d=[K:\mathbb Q]`$, and $`P^*(x)=x^wP(1/x)`$, where $`w=\deg P`$. For each embedding $`\sigma:K\hookrightarrow\mathbb C`$, define


```math
R_\sigma(x)=\frac{P_\sigma^*(x)}{P_\sigma(x)}.
```


Suppose that $`R_\sigma`$, after cancellation, has no pole on the unit circle for each nonreal embedding. Write its Laurent expansion around that circle as $`R_\sigma=\sum_{j\in\mathbb Z}r_{\sigma,j}x^j`$ and set


```math
L_\sigma=\sum_{j\in\mathbb Z}|\mathop{\mathrm{Im}}\nolimits r_{\sigma,j}|.
```


**Theorem.** If $`\sum_{\sigma\ {\rm nonreal}}L_\sigma^2\le d`$, then every coefficient of $`P`$ and $`B`$ belongs to $`\{0,1\}`$. The sum counts both embeddings in each complex conjugate pair. The criterion allows arbitrary finite supports and arbitrary cofactor degree.

## Proof

The monic divisor $`P`$ of the monic integer polynomial $`C`$ has algebraic integer roots and coefficients. Since $`P(0)=1`$, coefficient recursion puts $`B`$ in $`\mathcal O_K[x]`$. Set $`Q=P^*B=\sum_nq_nx^n`$, so $`q_n\in\mathcal O_K`$. Reflection preserves $`P(1)`$ and gives the Laurent polynomial identity $`Q(x)Q(1/x)=C(x)C(1/x)`$. Taking its constant coefficient and evaluating the polynomials at $`1`$ yield


```math
\sum_n q_n^2=\sum_n c_n^2=\sum_n c_n=\sum_n q_n,
\qquad
\sum_n\mathop{\mathrm{Tr}}\nolimits_{K/\mathbb Q}(q_n^2-q_n)=0 .
```


Take $`q\in\mathcal O_K\setminus\{0,1\}`$. The norms of $`q`$ and $`q-1`$ are nonzero integers, so the arithmetic–geometric mean inequality gives


```math
\sum_\sigma|\sigma(q)|^2\ge d,\qquad
\sum_\sigma|\sigma(q-1)|^2\ge d .
```


Equality in both would require $`|q|=|q-1|=1`$ at the original real embedding, which is impossible. The imaginary parts in the trace cancel in conjugate pairs, giving


```math
\mathop{\mathrm{Tr}}\nolimits_{K/\mathbb Q}(q^2-q)
=\frac{\sum_\sigma|\sigma(q)|^2+\sum_\sigma|\sigma(q-1)|^2-d}{2}
 -2\sum_\sigma(\mathop{\mathrm{Im}}\nolimits\sigma(q))^2
>\frac d2-2\sum_\sigma(\mathop{\mathrm{Im}}\nolimits\sigma(q))^2 .
```


For a nonreal embedding, the canceled $`R_\sigma`$ is analytic on an annulus containing the unit circle. Cauchy estimates on one inner and one outer circle give absolute summability of the Laurent coefficients. Since $`P_\sigma(1)\ne0`$, $`R_\sigma(1)=1`$, so the imaginary parts of the Laurent coefficients sum to zero. By $`Q_\sigma=R_\sigma C`$,


```math
\mathop{\mathrm{Im}}\nolimits\sigma(q_n)=\sum_j(\mathop{\mathrm{Im}}\nolimits r_{\sigma,j})c_{n-j},
\qquad
|\mathop{\mathrm{Im}}\nolimits\sigma(q_n)|\le \frac{L_\sigma}{2}.
```


The binary sequence selects a subset of the imaginary parts. The positive and negative parts each have absolute mass $`L_\sigma/2`$. Every real embedding contributes zero. The hypothesis on the sum of the $`L_\sigma^2`$ now implies $`\mathop{\mathrm{Tr}}\nolimits(q_n^2-q_n)>0`$ at each $`q_n\notin\{0,1\}`$, contradicting the zero total trace. More generally, if there are $`f>0`$ nonbinary coefficients, a realization must satisfy


```math
\sum_{\sigma,n}(\mathop{\mathrm{Im}}\nolimits\sigma(q_n))^2>\frac{df}{4}.
```


Thus $`Q`$ is binary. The leading term times $`b_0=1`$ already fills degree $`w`$ in both $`PB`$ and $`P^*B`$. It follows that $`b_j=0`$ for each positive $`j`$ in $`\mathop{\mathrm{supp}}\nolimits P\cup\mathop{\mathrm{supp}}\nolimits P^*`$. If $`p_j`$ is the first fractional coefficient of $`P`$, recurrence in $`PB=C`$ shows that every $`b_i`$ for $`i<j`$ is integral. The coefficient at $`j`$ then equals $`p_j`$ plus an integer, since $`b_j=0`$. This contradicts binary $`C`$. Hence $`P`$ is binary, and recurrence gives the same for $`B`$.

## An infinite four-point family over a cubic field with a nonreal conjugate pair

Take an odd integer $`m\ge5`$, an integer $`M\ge3m`$, and an integer $`h\ge2M+3`$. Let $`\alpha`$ be the unique real root of


```math
F_M(y)=y(y+M)^2-1
```


and set


```math
(u,v,w)=(h+1,\,2h+1,\,mh),\qquad
P=1+\alpha x^u+\alpha x^v+x^w .
```


For $`y\le0`$, $`F_M(y)<0`$. The function $`y(y+M)^2`$ is strictly increasing on the positive real axis and exceeds $`1`$ at $`y=1`$, so $`0<\alpha<1`$. The rational root test leaves only $`\pm1`$, neither of which is a root, so $`F_M`$ is irreducible. Its constant coefficient is $`-1`$, making $`\alpha`$ an algebraic integer unit. The coefficient field has degree $`3`$ and one pair of nonreal embeddings. For either nonreal conjugate $`A`$,


```math
|A|^2=\alpha^{-1}=(M+\alpha)^2,\qquad |A|=M+\alpha>M.
```


In every embedding, $`P_\sigma`$ and $`P_\sigma^*`$ share $`1+x^h`$. Put


```math
H(x)=\frac{1+x^{mh}}{1+x^h}=\sum_{j=0}^{m-1}(-x^h)^j.
```


Here $`H`$ is reciprocal of degree $`(m-1)h`$ and its coefficient absolute sum is $`m`$. At the nonreal embedding $`A`$, the denominator $`H+A x^u`$ after cancellation is nonzero on the unit circle since $`|A|>m`$. Write $`e=(m-1)h-2u`$ and $`E(x)=A^{-1}x^{-u}H(x)`$. Then


```math
R_\sigma(x)=x^e+(1-x^e)\frac{E(x)}{1+E(x)},
\qquad
L_\sigma\le\frac{2m}{|A|-m}<1.
```


Indeed, $`\|E\|_1=m/|A|<1`$, so the geometric expansion converges absolutely in the Laurent coefficient norm. The monomial $`x^e`$ has real coefficients, so only the second summand contributes to the bound. The two nonreal embeddings give a sum of squared bounds less than $`2<3=[K:\mathbb Q]`$. The theorem excludes every member of the family.

The support is primitive because $`\gcd(u,v)=\gcd(h+1,2h+1)=1`$. The two reflected interior exponents differ by $`h`$ and are both congruent to $`-1\bmod h`$, so they too are coprime. In both orientations the interior exponents exceed $`h`$ and are congruent to $`1`$ or to $`-1\bmod h`$, respectively. A representation of $`mh`$ as a nonnegative integer combination of these exponents would have a positive number of summands divisible by $`h`$. The number would also be less than $`m<h`$. Thus both orientations pass the endpoint semigroup condition. Neither interior point is a midpoint, and the support is asymmetric. Also $`\gcd(v,w)\le m`$ and $`\gcd(w,w-u)\le m`$, since both $`u`$ and $`v`$ are coprime to $`h`$.

In each embedding, the interior weights coincide and are nonzero, so every coefficient modulus is strictly less than the sum of the other three. The physical polynomial is positive at positive real $`x`$. At a nonreal embedding its imaginary part is $`(\mathop{\mathrm{Im}}\nolimits A)x^u(1+x^h)`$, which is nonzero for positive $`x`$. In every embedding the positive exponents of both the original and reversed polynomials are at least $`h`$. On $`|x|\le1/2`$, the sum of the moduli of their nonconstant terms is at most


```math
\frac{2M+3}{2^h}\le\frac h{2^h}<1 .
```


Thus all conjugate roots lie in $`1/2<|x|<2`$. Every $`P_\sigma`$ still contains the roots of unity from $`1+x^h`$. The theorem uses the ratio after this factor has been canceled.
