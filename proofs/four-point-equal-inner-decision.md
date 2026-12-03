# Deciding realization when the two internal weights are equal

**English** · [简体中文](four-point-equal-inner-decision.zh-CN.md) · [Fixed-support decision and witness span](four-point-fixed-support-decision.md)

**Theorem.** Fix integers $`0<u<v<w`$ and a real algebraic integer $`0<a\le1`$. For $`P=1+a(x^u+x^v)+x^w`$, there is an algorithm deciding whether a finite polynomial $`B`$ with nonnegative real coefficients and $`B(0)=1`$ exists such that every coefficient of $`C=PB`$ belongs to $`\{0,1\}`$. The algorithm has no input bound on the degree of $`B`$. When the answer is yes, an accepting path gives such a polynomial.

**Consequence for dice.** Suppose independent, finitely supported integer-valued $`X,Y`$ have a sum uniform on its support, and $`X`$ has support $`\{0,u,v,w\}`$. Dividing each generating polynomial by its own constant coefficient after translating its minimum to zero gives a product $`C`$ as above. Both leading coefficients are 1: the coefficients of the factors lie in $`[0,1]`$ by the unit constant terms, and their leading coefficients multiply to 1. The internal coefficients of the first factor are algebraic integers since its roots are roots of the monic integer polynomial $`C`$. Conversely, a realized pair of factors gives these distributions by normalization at $`x=1`$.

For each fixed support we can decide whether there is an unfair example with the two internal probabilities of $`X`$ equal. Intersect the effective finite candidate list for that support with the diagonal $`\{(a,a):0<a<1\}`$, discard non-integral algebraic candidates, and run the theorem on each remaining entry. At $`a=1`$ the recurrence gives integral cofactor coefficients in $`[0,1]`$, hence both distributions are uniform. This procedure for each given support does not determine a common answer across all supports. [Finite candidate theorem](four-point-finite-candidates.md)

## One embedding at a time

The case $`u+v=w`$ is direct. The contribution from $`x^w B(0)`$ already fills the product coefficient at $`w`$. Hence $`b_u=b_v=0`$, where $`b_n=[x^n]B`$ is extended by zero outside the support. At $`u`$ this forces $`a=1`$, for which $`B=1`$ works. Henceforth let $`d=w-u-v\ne0`$. No gcd reduction is needed.

Put $`K=\mathbb Q(a)`$. Every $`b_n`$ belongs to $`\mathbb Z[a]`$ by the coefficient recurrence

```math
b_n+a b_{n-u}+a b_{n-v}+b_{n-w}=c_n,\qquad c_n=[x^n]C.
```

If $`c_n=0`$, all four $`b`$'s in this equation are zero by nonnegativity and $`a>0`$. Each of those four identities holds in every embedding. Fix one embedding $`\sigma:K\to\mathbb C`$, write $`A=\sigma(a)`$ and $`P_A=1+A(x^u+x^v)+x^w`$. It suffices to find an effective bound for every $`|\sigma(b_n)|`$, independent of $`B`$. All arguments that extract bounds below assume a solution exists.

### The unit-circle roots

Let $`D=\gcd(1+x^w,x^u+x^v)`$ be monic. It belongs to $`\mathbb Z[x]`$ and its roots are simple roots of unity. It divides every $`P_A`$. Since $`D`$ is monic and $`C`$ integral, $`W=C/D`$ is an integer polynomial. In the original real embedding, $`W=(P/D)B`$ gives

```math
\sup_n |[x^n]W|\le\sum_j |[x^j](P/D)|.
```

In particular, for each root $`\eta`$ of $`D`$, the coefficients of $`C/(1-x/\eta)=(D/(1-x/\eta))W`$ have an effective bound. This bound works in the chosen complex embedding as $`W`$ is the same integer polynomial.

Every root $`\eta`$ of $`D`$ is simple in each $`P_A`$. In fact $`\eta^w=-1`$ and $`\eta^v=-\eta^u`$. A vanishing derivative would give $`(u-v)A\eta^u=w`$. Pull back along an extension of $`\sigma^{-1}`$ to a field containing $`\eta`$. Its image remains a root of unity, hence this implies $`a=w/(v-u)>1`$ on taking absolute values, a contradiction.

Write $`P_A^*(x)=x^w\overline{P_A(1/\bar x)}`$. In Laurent polynomials,

```math
P_A-P_A^*=(x^u+x^v)(A-\bar A x^d).
```

A unit-circle root $`\rho`$ of $`P_A`$ has the same multiplicity in $`P_A^*`$. If it is outside $`D`$, it cannot annul the first factor of the difference. Hence $`\rho^d=A/\bar A`$. It is simple: the second factor of the difference has a simple zero there since $`d\ne0`$ and $`A\ne0`$. In particular any two such roots differ by a $`|d|`$-th root of unity. Also $`P_A(1)=\sigma(2+2a)\ne0`$. These facts hold when $`d<0`$ as well.

### An observation at each missing coefficient

For a root $`\rho`$ of $`P_A`$ let $`m_\rho`$ be its multiplicity and put

```math
V_\rho(n)=[x^n]\frac{C(x)}{1-x/\rho}
 =\sum_{0\le k\le n} c_k\rho^{k-n}\quad(n\ge0).
```

For $`|\rho|>1`$ the geometric series gives $`|V_\rho(n)|\le(1-|\rho|^{-1})^{-1}`$. For $`|\rho|<1`$, use $`C(\rho)=0`$ to write the sum as $`-\sum_{k>n}c_k\rho^{k-n}`$ and bound it by $`|\rho|/(1-|\rho|)`$. The common roots of $`D`$ have already been bounded individually.

At a gap $`c_n=0`$, all four shifted cofactor coefficients vanish after applying $`\sigma`$. In particular $`[x^n](xP'_A)\sigma(B)=0`$. The logarithmic derivative identity

```math
\frac{xP'_A}{P_A}=\sum_\rho m_\rho\left(1-\frac1{1-x/\rho}\right)
```

therefore gives $`\sum_\rho m_\rho V_\rho(n)=0`$. Let $`U`$ be the set of unit-circle roots outside $`D`$. They are all simple. The bounds for the remaining roots yield a computable rational $`H\ge0`$ such that

```math
\left|\sum_{\rho\in U}V_\rho(n)\right|\le H \quad\text{whenever }c_n=0.
```

This is a bound on the modulus of a complex sum, a fact used below.

## A bound for walks with directions on finitely many complex lines

Let $`v_n`$ be a sequence in a finite-dimensional complex inner-product space, with Hermitian product linear in the first entry. Suppose $`v_n=\omega_n h_{j(n)}`$ where $`|\omega_n|=1`$ and the nonzero $`h_j`$ belong to a fixed finite set of algebraic vectors. Work in their complex span, so this list spans the ambient space. Suppose the norm of the sum of the $`v_n`$ over **every consecutive finite interval** is at most $`M`$. Given digits $`c_n\in\{0,1\}`$, start at $`z_0=0`$ and set $`z_{n+1}=z_n+c_n v_n`$. If

```math
|\langle z_n,v_n\rangle|\le H \quad\text{at every skipped step }c_n=0,
```

then every $`\|z_n\|`$ has an effective upper bound depending only on the finite list and rational upper bounds for $`M,H`$.

**Proof.** Work in the complex span of the list, omitting zero vectors. An empty list gives the zero walk. Let $`L=\max_j\|h_j\|>0`$. For each algebraic unit vector $`g`$ in this span put

```math
\gamma_g=\min_{\langle g,h_j\rangle\ne0}|\langle g,h_j\rangle|.
```

This is positive since the list spans. Use caps $`\|y-g\|<\sqrt{\eta/2}`$ on its unit sphere with rational $`0<\eta<1`$ satisfying $`L\sqrt{2\eta}<\gamma_g/4`$. These caps cover the sphere. Indeed, at an arbitrary unit vector $`y`$ first choose $`\eta`$ with $`L\sqrt{2\eta}<\gamma_y/8`$. In the subspace cut out by the equations $`\langle g,h_j\rangle=0`$ for those $`h_j`$ orthogonal to $`y`$, take an algebraic unit vector arbitrarily near $`y`$. Such vectors are dense by algebraic linear algebra and normalization. For sufficiently close $`g`$ the other inner products stay above $`\gamma_y/2`$, so the cap is eligible and contains $`y`$. By compactness a finite subcover exists. Enumerate algebraic centers and rational $`\eta`$ and test coverage by real quantifier elimination to find one.

Take a record $`R=\|z_N\|=\max_{0\le j\le N}\|z_j\|>0`$, and choose a cap containing $`z_N/R`$. Its center $`g`$ gives $`\mathop{\mathrm{Re}}\nolimits\langle z_N,g\rangle>(1-\eta/4)R`$. Let $`i`$ start the last consecutive block ending at $`N`$ on which $`\mathop{\mathrm{Re}}\nolimits\langle z_j,g\rangle>(1-\eta)R`$. Since $`z_0=0`$, $`i\ge1`$. Throughout this block $`\|z_j/R-g\|<\sqrt{2\eta}`$. If $`h_{j(n)}`$ is not orthogonal to $`g`$, then for every step $`i\le n<N`$ of that type

```math
|\langle z_n,v_n\rangle|\ge R(\gamma_g-L\sqrt{2\eta})>3R\gamma_g/4 .
```

When $`R>4H/(3\gamma_g)`$ such steps must all be taken. A step on a complex line orthogonal to $`g`$ contributes zero to its projection for every phase $`\omega_n`$, whether taken or skipped. Thus the real projection of $`z_N-z_i`$ on $`g`$ equals that of $`\sum_{n=i}^{N-1}v_n`$ and is at most $`M`$. At entry its value at $`z_i`$ is at most $`(1-\eta)R+L`$. Consequently $`3\eta R/4<L+M`$ for records above the first threshold. Taking rational upper bounds over the finite cover proves the assertion.

### Application to the remaining circle roots

If $`U`$ is nonempty take $`v_n=(\rho^n)_{\rho\in U}`$ and $`z_n=\sum_{k<n,\,k\ge0}c_kv_k`$. Since all $`\rho^d`$ coincide, $`v_n`$ is a unit scalar times one of $`v_0,\ldots,v_{|d|-1}`$. For every consecutive interval, the $`\rho`$ coordinate sum has modulus at most $`2/|1-\rho|`$, so one may take
$`M=\left(\sum_{\rho\in U}4/|1-\rho|^2\right)^{1/2}`$, since $`\rho\ne1`$. At a gap, $`\langle z_n,v_n\rangle=\sum_{\rho\in U}V_\rho(n)`$, and the preceding observation applies. The phase factors do not affect the walk lemma. In a fixed residue class modulo $`|d|`$, $`v_n`$ is a unit scalar times one fixed algebraic vector, so $`|\langle g,v_n\rangle|`$ is independent of $`n`$ in that class. The lemma bounds $`z_n`$. Since $`V_\rho(n)=\rho^{-n}(z_{n+1})_\rho`$, every needed root contribution is uniformly bounded. An empty $`U`$ requires no walk estimate.

Expand $`1/P_A`$ in partial fractions. All unit-circle poles are simple, and their terms after multiplication by $`C`$ have just been bounded. For a term $`(1-x/\rho)^{-j}`$ off the circle, its absolutely summable Laurent expansion on $`|x|=1`$ has norm at most $`(|\rho|/\big||\rho|-1\big|)^j`$. This follows by multiplying $`j`$ geometric series, choosing nonnegative powers for $`|\rho|>1`$ and negative powers for $`|\rho|<1`$. Convolution with $`C`$ bounds the coefficients of $`C/(1-x/\rho)^j`$ by this norm. The quotient is a polynomial because $`P_A`$ divides $`C`$. Including the partial fraction constants now gives the asserted bound for $`\sigma(b_n)`$. The roots, their multiplicities and the comparisons used to compute rational upper bounds are all effective over algebraic numbers.

## The finite decision

Choose an integral basis $`\omega_1,\ldots,\omega_m`$ of the number field $`K`$. Each $`b_n`$ is integral, so $`\mathop{\mathrm{Tr}}\nolimits_{K/\mathbb Q}(b_n\omega_j)`$ is an integer for every $`j`$. The bounds in all embeddings give finite ranges for these integers. Inverting the nonsingular trace matrix enumerates a finite alphabet containing every possible $`b_n`$. Retain values in $`[0,1]`$ in the original real embedding.

Initialize the last $`w`$ cofactor coefficients with $`b_0=1`$ and zero at all negative indices. Subsequently choose either binary digit $`c_n`$, compute $`b_n`$ by the recurrence, and keep the transition if $`b_n`$ belongs to the alphabet. The accepting state has $`w`$ consecutive zero cofactor coefficients. Every finite solution reaches it. Every path reaching it extends with zeros forever and supplies finite polynomials with exactly the required properties. The graph is finite and all comparisons are exact, proving the theorem.

## A test that also applies to unequal internal weights

Let $`P=1+s x^u+t x^v+x^w`$ for fixed real algebraic integers $`0<s,t\le1`$. The same walk argument gives the following sufficient realization test. At each embedding of $`\mathbb Q(s,t)`$, suppose every unit-circle root of $`P_\sigma`$ is simple. Set aside any of these roots $`\rho`$ that is also a root of the physical polynomial $`P`$: the coefficients of $`C/(1-x/\rho)=(P/(1-x/\rho))B`$ are bounded directly by the physical coefficient bound. Partition the remaining roots into classes $`H_j`$ by the equivalence relation that their quotient is a root of unity.

For every such class require the existence of a polynomial $`R_j`$ with algebraic coefficients supported on a subset of $`\{0,u,v,w\}`$ satisfying

```math
R_j(\rho)=-\rho P_\sigma'(\rho)\quad(\rho\in H_j),\qquad
R_j(\rho)=0\quad(\rho\text{ in any other remaining class}).
```

There are no conditions on $`R_j`$ at the roots set aside. These are finite linear systems over algebraic numbers. Recognizing a root of unity is effective, for instance by testing orders up to twice the square of its algebraic degree (the prime-factor formula gives $`\varphi(h)^2\ge h/2`$).

Check these systems in addition to root simplicity. They have at most four unknown coefficients and may have more equations than unknowns.

If the hypotheses hold in every embedding, the fixed pair has an exact finite realization test. Indeed, at a gap $`[x^n](R_j\sigma(B))=0`$ by the four zero cofactor entries. In the partial fractions of $`R_j/P_\sigma`$, the coefficient of $`(1-x/\rho)^{-1}`$ is $`-R_j(\rho)/(\rho P_\sigma'(\rho))`$ at a simple root. This gives 1 on $`H_j`$ and 0 on the other remaining roots. After multiplication by $`C`$, all off-circle terms and all terms set aside are bounded. The polynomial part of $`R_j/P_\sigma`$ is constant because the numerator has degree at most $`w`$ and the denominator has degree $`w`$, and its product with $`C`$ has coefficients bounded by the binary coefficient bound. Thus at gaps $`|\sum_{\rho\in H_j}V_\rho(n)|`$ is bounded separately for every class. For the vectors $`(\rho^n)_{\rho\in H_j}`$ use as period of the complex lines the least common multiple of the orders of ratios to any one member. Each coordinate has bounded interval sums since $`P_\sigma(1)=\sigma(2+s+t)\ne0`$. Applying the walk bound to each class and then the trace and graph arguments proves the test. The argument establishes a conditional test for unequal weights; whether the test covers all otherwise viable unequal candidates remains open.

## An input with a unit-circle root of infinite order

Let $`t`$ be the real root of $`T^3-4T-1`$ between $`2`$ and $`17/8`$, let $`\lambda>1`$ satisfy $`\lambda+\lambda^{-1}=t`$, and put $`x_0=-1/\lambda`$. Define

```math
a=-\frac{1+x_0^7}{x_0+x_0^3}
  =\frac{1-\lambda^{-7}}{\lambda^{-1}+\lambda^{-3}}.
```

Here $`0<a<1`$: the right denominator exceeds $`7/10+(7/10)^3>1`$ since $`t<17/8<10/7+7/10`$ gives $`\lambda<10/7`$. Both $`t`$ and $`x_0`$ are algebraic integer units, the latter by $`x_0^2+t x_0+1=0`$. The denominator $`x_0(1+x_0^2)=-t x_0^2`$ is therefore a unit and $`a`$ is integral.

The cubic is irreducible by the rational root test, and has a root in $`(-1,0)`$. Extend the corresponding embedding of $`\mathbb Q(t)`$ to $`\mathbb Q(t,x_0)`$. The image $`\rho`$ of $`x_0`$ has modulus 1 by its quadratic equation with this new real coefficient. It cannot be a root of unity, since its conjugate $`x_0`$ has modulus less than 1. With $`A`$ the image of $`a`$, we obtain $`1+A(\rho+\rho^3)+\rho^7=0`$. This root is outside $`D`$; in fact $`\rho^3=A/\bar A`$ shows that $`A`$ is nonreal.

This particular input has a short negative certificate. In support $`\{0,1,3,7\}`$, degree 1 gives $`b_1=1-a>0`$ and degree 3 gives $`b_3\le1-a`$. At degree 4 the positive term $`ab_1`$ forces $`c_4=1`$, hence $`b_4=1-a(b_1+b_3)\ge1-2a(1-a)>0`$. At degree 7 the term $`b_0=1`$ forces $`b_4=0`$. This contradiction works at every span.

Finite graphs for binary polynomial multiples without unit-circle roots have a precedent in the work of Drungilas, Jankauskas and Šiurys. The argument here controls the circle modes in every embedding for this equal-weight family and enforces the cofactor's nonnegativity. [On Newman and Littlewood multiples of Borwein polynomials](https://arxiv.org/abs/1609.07295)
