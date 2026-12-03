# Deciding realization for unequal interior weights

**English** · [简体中文](four-point-unequal-decision.zh-CN.md) · [Fixed-support decision and witness span](four-point-fixed-support-decision.md)

**Theorem 1.**
Fix integers $`0<u<v<w`$ and distinct real algebraic integers $`s,t\in(0,1]`$.
Set $`P=1+s x^u+t x^v+x^w`$. There is an effective procedure to decide whether
a finite polynomial $`B`$ with nonnegative coefficients and $`B(0)=1`$
satisfies $`C=PB`$ with all coefficients in $`\{0,1\}`$.
The procedure allows $`P'(1)/P(1)`$ to be an integer, permits unit-circle roots
in every conjugate polynomial, and places no extra restriction on their number.

The procedure uses reachability in a finite graph of coefficient states.
We prove an effective coefficient bound over all embeddings, uniform over
all finite cofactors. If $`g=\gcd(u,v,w)>1`$, restrict $`B,C`$ to exponents
divisible by $`g`$ and divide those exponents by $`g`$.
Substitution of $`x^g`$ reverses the reduction, so assume $`g=1`$.
For $`w=u+v`$, the contribution of $`b_0=1`$ fills degree $`w`$, forcing
$`b_u=b_v=b_w=0`$. Degree $`u`$ gives $`s=1`$.
The integral recurrence below $`v`$ and comparison at $`v`$ give $`t=1`$.
Henceforth $`w\ne u+v`$.

## Gap observations and unit-circle roots

Write $`b_n=[x^n]B,c_n=[x^n]C`$, extended by zero outside their supports.
Nonnegativity and the constant term give $`b_n\in[0,1]`$.
The recurrence gives $`b_n\in\mathbb{Z}[s,t]`$. Put $`E=\{0,u,v,w\}`$.
At each gap we have

**(1)**

```math
c_n=0\ \Longrightarrow\ b_{n-e}=0\quad(e\in E).
```

Set $`K=\mathbb{Q}(s,t)`$ and $`P_\sigma=\sigma(P)`$ for each embedding $`\sigma`$.
In that embedding use the state $`X_n=(\sigma(b_n),\ldots, \sigma(b_{n-w+1}))^\mathsf{T}`$. The companion matrix $`A=A_\sigma`$
satisfies $`X_n=AX_{n-1}+c_n e_1`$, with eigenvalues the reciprocals of the
roots of $`P_\sigma`$. It is invertible. Since
$`P_\sigma(1)=\sigma(2+s+t)\ne0`$, put

```math
X_*=(I-A)^{-1}e_1,\qquad Y_n=X_n-X_*,\qquad
Y_n=AY_{n-1}+(c_n-1)e_1 .
```

On a generalized eigenspace with $`|\lambda|<1`$, sum forward for $`X_n`$
from the zero left boundary. For $`|\lambda|>1`$, use $`A^{-1}`$ and the
zero right boundary. A polynomial times a decaying geometric sequence
controls each relevant Jordan power. Thus the off-circle part of $`Y_n`$
is uniformly and effectively bounded. All constants below may depend on the
fixed input and on fixed algebraic Jordan coordinates for each embedding.

Let $`O`$ have rows $`e_1^\mathsf{T}A^{-e}`$, $`e\in E`$.
Iterating backward at most $`w`$ steps shows that the row applied to $`X_n`$
differs from $`\sigma(b_{n-e})`$ by a fixed linear combination of bounded inputs.
Consequently $`OY_n`$ is bounded at gaps. Subtracting the bounded off-circle
part leaves a uniform bound on the observation of the unit-modulus part.

For a root $`z`$, use $`v(z)=(1,z,\ldots,z^{w-1})^\mathsf{T}`$. The identity

```math
(A-z^{-1}I)v(z)=-z^{-1}P_\sigma(z)e_1
```

gives $`Ov(z)=(z^e)_{e\in E}`$.
If $`z`$ is double, differentiation gives
$`Av'(z)=z^{-1}v'(z)-z^{-2}v(z)`$ and $`Ov'(z)=(e z^{e-1})_{e\in E}`$.
A root of multiplicity at least three annihilates $`P_\sigma`$ and its first
two logarithmic derivatives. Applying $`(x\partial_x-u)(x\partial_x-v)`$
there gives $`uv+(w-u)(w-v)z^w=0`$. If $`|z|=1`$, this forces $`w=u+v`$.
Thus every unit-circle root has multiplicity at most two.

Each root of unity is simple in every embedding. An inverse embedding extends
to a field containing the root and preserves its multiplicity and finite
order. At a double unit-circle root $`z`$ of the original polynomial, the
root and derivative equations give

```math
(v-u)s z^u=-v+(w-v)z^w,\qquad
(v-u)t z^v=u-(w-u)z^w .
```

Taking moduli and using $`s,t\le1`$ gives
$`|w-2v|,|w-2u|\le v-u`$, again forcing $`w=u+v`$.

**Lemma 1.**
Group roots when their ratio is a root of unity. A class of
infinite-order unit-circle roots has at most two modes counted with
multiplicity, and $`O`$ is injective on its generalized eigenspace.

**Proof.**
First select at most three observation columns, always taking a derivative
column together with its root column. Such columns are independent.
Two columns at a double root are independent by their first coordinates.
If two distinct root columns were dependent, their first coordinates
would make them equal, forcing the $`u,v,w`$ powers of the ratio to be $`1`$.
Since $`\gcd(u,v,w)=1`$, the roots would coincide. Dependence between the
two columns at $`\alpha`$ and the root column at $`\beta`$ would give
$`(\beta/\alpha)^e=1+h e`$ for $`e\in E`$. A nonzero $`h`$ gives three
distinct collinear points on the unit circle at $`u,v,w`$. When $`h=0`$,
the gcd again gives equality of the roots.

For three distinct roots write them as $`\alpha c_i`$ with $`c_1=1`$.
Dependence puts the three distinct points $`(c_i^u,c_i^v,c_i^w)`$ on a
complex affine line $`(1,1,1)+z(h_u,h_v,h_w)`$.
For any varying coordinate, $`\lvert1+z h_e\rvert=1`$ gives a circle in the
parameter plane. Three distinct common points make the circles equal.
Their centers $`-1/h_e`$ then give a common value for all nonzero $`h_e`$.
Subtracting the root equations shows that the varying coordinates'
terms sum to zero and the fixed coordinates' terms sum to $`-1`$.
All three terms are nonzero, so exactly two coordinates vary.
Set $`S=\sigma(s)`$ and $`T=\sigma(t)`$.
If $`u`$ is fixed we get $`S=-\alpha^{-u}`$ and $`T=-\alpha^{w-v}`$.
Then $`S^{w-v}T^u=\pm1`$, contrary to $`s^{w-v}t^u<1`$ under the
inverse embedding. The case of fixed $`v`$ follows by exchanging the
interior indices. If $`w`$ is fixed we get $`\alpha^w=-1`$ and
$`S/T=-\alpha^{v-u}`$. Its positive real conjugate $`s/t`$ must equal $`1`$.
This contradicts the distinct weights.

If one class has at least three modes, choose three columns by the stated
rule and express the roots as $`\alpha c_i`$ with each $`c_i`$ a root of unity.
The selected root and logarithmic derivative equations have kernel vector
$`(1,S\alpha^u,T\alpha^v,\alpha^w)^\mathsf{T}`$. Their matrix has rank three by
transposing the observation columns and scaling rows and columns.
Its entries lie in the cyclotomic field generated by the $`c_i`$.
Normalizing the first coordinate of the kernel vector to $`1`$ places all
its coordinates in that field, in particular $`\alpha^w`$.
The number $`\alpha`$ is an algebraic integer because $`P_\sigma`$ is monic
with algebraic integer coefficients. Complex conjugation commutes with all
automorphisms of a cyclotomic field, so all conjugates of $`\alpha^w`$
have modulus $`1`$. The powers of such an algebraic integer have bounded
minimal polynomial degrees and integer coefficients of bounded size.
They therefore take only finitely many values, giving finite order
for $`\alpha^w`$ and $`\alpha`$. This rules out three modes in an
infinite-order class and completes the proof.

## A bound from the infinite-order coordinates

Choose algebraic Jordan coordinates in each embedding. Define $`R\ge1`$
as the maximum of $`1`$ and the absolute values of all infinite-order unit
coordinates of $`Y_n`$ across all embeddings and indices. It is finite
for any hypothetical finite solution. We first bound all state coordinates
in all embeddings by $`C_0 R`$, with $`C_0`$ independent of the solution.

For each root $`\rho`$, put $`V_\rho(n)=[x^n]C/(1-x/\rho)`$.
The polynomial $`P_\sigma/(1-x/\rho)`$ has degree $`w-1`$, so this
coefficient is its coefficient row applied directly to $`X_n`$.
Evaluation on a generalized eigenvector $`v^{(k)}(z)`$ differentiates that
polynomial $`k`$ times at $`z`$. It therefore annihilates every block
belonging to a different root, which retains its full multiplicity in the
quotient. Hence $`V_\rho(n)=O(R)`$ at off-circle and infinite-order unit roots.
At a root of unity $`V_\rho(n)`$ conversely controls its single coordinate,
since this polynomial has a nonzero value at $`\rho`$.

Use

```math
\frac{xP_\sigma'(x)}{P_\sigma(x)}
 =\sum_\rho m_\rho\bigl(1-(1-x/\rho)^{-1}\bigr).
```

Equation (1) gives $`\sum_\rho m_\rho V_\rho(n)=0`$ at a gap.
Subtracting the bounded terms leaves an $`O(R)`$ bound on the sum over
the roots of unity, all with multiplicity one. In this embedding let
$`a_n=(\rho^n)_\rho`$ over the roots of unity and
$`Z_n=\sum_{0\le k<n,\ c_k=0}a_k`$, for $`n\ge0`$.
The complete geometric prefix $`\sum_{0\le k<n}a_k`$ is uniformly bounded
because $`1`$ is no root. At a gap $`n`$, the sum over the roots of unity
in the identity is $`\langle\sum_{0\le k<n}c_k a_k,a_n\rangle`$,
with the Hermitian inner product linear in its first argument.
Thus $`|\langle Z_n,a_n\rangle|\le C_1 R`$ at gaps.
Only at gaps does $`Z_n`$ take a step, and the possible increments form a
finite set since the coordinates of $`a_n`$ are roots of unity.

We use the following effective geometric fact.
In a real Euclidean space, start a walk at zero and take increments $`v`$
from a fixed finite set $`\mathcal V`$ of algebraic vectors.
Allow a step from $`z`$ only when $`|z\cdot v|\le D`$.
Then all states have norm at most $`C(1+D)`$.
Work in the real span of the directions, with the zero span immediate.
Let $`L_0=\max_{v\in\mathcal V}\|v\|`$.
Choose algebraic unit centers $`q`$ with rational radii $`\epsilon_q\in(0,1)`$
and $`2\epsilon_q L_0<\min_{q\cdot v\ne0}|q\cdot v|`$, whose balls of radii
$`\epsilon_q/4`$ cover the unit sphere. For any sphere point, approximate
within the algebraic subspace preserving its zero inner products.
Its remaining inner products stay away from zero, so such balls cover.
A finite subcover exists by compactness, and enumeration and real
quantifier elimination find one. If a record norm $`M`$ exceeds
$`2D/\min_{q\cdot v\ne0}|q\cdot v|`$ and $`2L_0/\epsilon_q`$ for each chosen
center, truncate at that record and divide every state by the same $`M`$.
Select a center covering the normalized endpoint.
In the final consecutive segment in the $`\epsilon_q`$-ball, every allowed
step is orthogonal to $`q`$. The entry into the ball occurs at normalized
distance at least $`\epsilon_q/2`$ from $`q`$, so its projection is
at most $`1-\epsilon_q^2/8`$. The endpoint projection exceeds
$`1-\epsilon_q^2/32`$. The projection stays constant within the segment,
a contradiction. This proves the bound linear in $`1+D`$.

Apply the fact to the underlying real space of $`Z_n`$ to obtain
$`\|Z_n\|=O(R)`$. The complete geometric prefixes and the bound for $`Z_{n+1}`$
give $`V_\rho(n)=O(R)`$ at each root of unity. For negative $`n`$ these
coefficient prefixes are zero. This proves the all-embedding $`O(R)`$
state estimate. If there are no infinite-order unit modes, or if $`R=1`$,
it already gives the desired uniform bound.

## Long runs of ones

**Lemma 2.**
There is an effective constant $`C_2`$ depending only on the fixed input.
If consecutive gaps $`p<q`$ satisfy $`q-p>C_2\log(2R)`$, then all infinite-order
unit-modulus projections in all embeddings vanish throughout $`p\le n<q`$.

**Proof.**
Take a finite normal number field $`F`$ containing the roots of every
conjugate polynomial. Fix an infinite-order unit-modulus eigenvalue
$`\lambda`$ and its algebraic spectral projector $`\Pi_\lambda`$ in one
embedding. Choose a fixed positive integer $`d_0`$ to clear denominators
in both $`\Pi_\lambda`$ and $`\Pi_\lambda X_*`$.
The vector $`d_0\Pi_\lambda Y_n`$ then has algebraic integer coordinates,
since $`X_n`$ has algebraic integer coordinates.
Under any automorphism $`\tau`$ of $`F/\mathbb{Q}`$, the state becomes the state
at the same index in the embedding $`\tau\circ\sigma`$, and the projector
becomes the projector for $`\tau(\lambda)`$ there.
All coordinates of $`d_0\Pi_\lambda Y_n`$ thus have all conjugates $`O(R)`$.
The eigenvalue $`\lambda`$ is an algebraic integer unit, since $`P_\sigma`$
is monic with constant term $`1`$.
By the bounded-minimal-polynomial argument from Lemma 1,
some $`\tau`$ has $`|\tau(\lambda)|\ne1`$.

Let $`n`$ be an integer midpoint of $`[p,q-1]`$.
Here $`Y_j=AY_{j-1}`$ for $`p<j<q`$.
If $`|\tau(\lambda)|<1`$, evolve the corresponding block forward from $`p`$.
If $`|\tau(\lambda)|>1`$, evolve backward from $`q-1`$.
In both cases the off-circle endpoint block has a uniform bound, and the
geometric Jordan estimate bounds each midpoint coordinate by
$`C_3\theta^{\lfloor(q-p-1)/2\rfloor}`$ for some effective rational $`\theta<1`$.
Multiply this bound by the $`O(R)`$ bounds at all other embeddings.
For $`q-p>C_2\log(2R)`$ the product is less than $`1`$.
The norm of each coordinate of $`d_0\Pi_\lambda Y_n`$ is an integer,
so every coordinate is zero. Homogeneous evolution and invertibility
then give zero throughout $`[p,q-1]`$.
Take the maximum constant over the finitely many choices of embedding
and eigenvalue.

## Finite differences on gaps

**Lemma 3.**
Let $`H\ge1,\ k\ge0`$ be integers and $`N=(8H)^{2^k}`$.
If $`S\subset\{0,\ldots,N-1\}`$ has $`|S|\ge N/(2H)`$, then
some $`a`$ and positive integers $`q_1,\ldots,q_k<N`$ satisfy

```math
a+\sum_{\nu=1}^k\varepsilon_\nu q_\nu\in S
\qquad(\varepsilon_\nu\in\{0,1\}).
```

Some of these positions may coincide.

**Proof.**
For $`U\subset\{0,\ldots,N-1\}`$ with $`|U|\ge2`$, count pairs of
distinct points of $`U`$ by their positive difference:

```math
\sum_{q=1}^{N-1}|U\cap(U-q)|=\binom{|U|}{2}.
```

Thus some positive $`q<N`$ gives an intersection of size at least
$`|U|^2/(4N)`$. Starting with $`S_0=S`$, choose
$`S_i=S_{i-1}\cap(S_{i-1}-q_i)`$ in this way. At every stage

```math
|S_i|\ \ge\ 4^{1-2^i}N/(2H)^{2^i}\ \ge\ 4\qquad(0\le i\le k).
```

Each step is therefore possible. Take $`a\in S_k`$ and expand the
intersections to obtain the asserted positions. If $`k=0`$, any $`a\in S`$
works.

For a fixed infinite-order algebraic number $`\beta`$ with $`|\beta|=1`$,
there are an effective $`c>0`$ and a positive integer $`A_0`$ such that
for all integers $`q\ge1`$,

**(2)**

```math
|\beta^q-1|\ge c q^{-A_0}.
```

Use Matveev's bound for complex logarithms from Corollary 2.3.
With the purely imaginary principal $`\log\beta`$ and $`\log(-1)=\pi i`$,
choose $`j\in\mathbb{Z}`$ so that
$`\Lambda=q\log\beta-2j\log(-1)`$ has imaginary part in $`[-\pi,\pi]`$.
We have $`|j|\le q`$ and $`\Lambda\ne0`$ because $`\beta`$ has infinite order.
The corollary applies to a nonzero linear form with rational integer
coefficients and allows dependencies among the complex logarithms.
The degree and heights are effective for these fixed algebraic numbers
and the coefficient parameter is $`O(q)`$. If $`j=0`$, the single
nonzero logarithm gives a bound directly. Apply
$`|e^{it}-1|\ge2|t|/\pi`$ for $`|t|\le\pi`$ to obtain (2).
[Matveev, Corollary 2.3.](https://www.mathnet.ru/eng/im314)

## A uniform bound on all states

If there are no infinite-order unit modes, or if $`R=1`$, the $`O(R)`$
estimate already bounds every state uniformly. Otherwise take an embedding,
an index $`n_0`$, and an infinite-order unit coordinate attaining $`R`$.
In that embedding let $`y_i`$ be the block of $`Y_{n_0}`$ for the distinct
unit eigenvalue $`\lambda_i`$.
The homogeneous block at $`n_0+j`$ is $`\lambda_i^j(y_i+j b_i)`$, where
$`b_i`$ is the nilpotent part of the block applied to $`y_i`$ and divided
by $`\lambda_i`$. For a simple block $`b_i=0`$.
The actual block differs by the sum of the intervening gap inputs.
Since unit Jordan blocks have size at most two, the error is
$`O((M+1)^2)`$ for $`0\le j\le M`$.
Take $`M=\lfloor R^{1/4}\rfloor`$. The $`O(R)`$ bound at $`n_0`$ and
$`n_0+M`$ shows that $`M\|b_i\|=O(R)`$. Set $`a_i=y_i/R`$.
If $`Q\le M`$, the normalized unit state for $`0\le j<Q`$ is within
$`C_4(Q/M+(M+1)^2/R)`$ of

```math
\sum_i\lambda_i^j a_i .
```

For $`R\ge16`$ this distance is at most $`C_5 Q R^{-1/4}`$.

Group the unit eigenvalues by ratios of finite order. Let $`r`$ be the
number of groups and $`D`$ a common multiple of the orders of all ratios
within groups. Take $`D=1`$ if there are no nontrivial such ratios.
These orders can be found exactly. A root of unity of algebraic degree
$`d_\beta`$ and order $`m`$ has $`\varphi(m)=d_\beta`$. The prime-factor
formula gives $`\varphi(m)^2\ge m/2`$, so it suffices to test $`m\le2d_\beta^2`$.
Set

```math
k=r-1,\quad H=\lceil C_2\log(2R)\rceil+1,\quad
 N=(8H)^{2^k},\quad Q=DN .
```

Since $`Q`$ grows only as a fixed power of $`\log(2R)`$, above a computable
threshold $`Q\le M`$ and the normalized state error is less than $`1/2`$.
The selected infinite-order coordinate then stays of modulus at least
$`R/2`$ throughout $`n_0\le n<n_0+Q`$.
Each length-$`H`$ subinterval contains a gap. Otherwise it lies in a run
of ones whose consecutive gap endpoints have distance greater than
$`C_2\log(2R)`$. Lemma 2 would force the selected coordinate
to vanish there. The endpoints exist because all positions outside the
finite support of $`C`$ are gaps. Since $`Q\ge2H`$, the whole window
contains at least $`Q/(2H)`$ gaps. At those positions the bounded gap
observation gives

```math
\left\|O\sum_i\lambda_i^j a_i\right\|\le \delta=C_6 Q R^{-1/4}
 \qquad(0\le j\lt Q,\ c_{n_0+j}=0).
```

Choose a residue $`b\in\{0,\ldots,D-1\}`$ containing at least $`N/(2H)`$ gaps.
On this residue the observation at $`j=b+D\ell`$ has the form

```math
F(\ell)=\sum_g U_g\alpha_g^\ell,\qquad
 \alpha_g=\lambda_i^D\ (i\in g),\qquad
 U_g=O\sum_{i\in g}\lambda_i^b a_i,\qquad 0\le\ell\lt N ,
```

summing over ratio classes $`g`$. The ratio of $`\alpha_g`$ from different
classes has infinite order. The target class $`g_*`$ contains the chosen
infinite-order coordinate, which has absolute value $`1`$ after normalization.
Class components occupy disjoint blocks, and the unit phases preserve
the absolute values in those blocks. By the injectivity in
Lemma 1, a fixed effective $`c_0>0`$ gives $`\|U_{g_*}\|\ge c_0`$.

Let $`S=\{\ell:0\le\ell<N,\ c_{n_0+b+D\ell}=0\}`$ and apply
Lemma 3 to obtain $`a,q_1,\ldots,q_k`$.
Write $`T`$ for the shift $`TF(\ell)=F(\ell+1)`$.
Assign a distinct step index $`\nu(g)`$ to each $`g\ne g_*`$.
Apply

```math
\prod_{g\ne g_*}\bigl(T^{q_{\nu(g)}}-\alpha_g^{q_{\nu(g)}}\bigr)
```

and evaluate at $`a`$. Its expansion contains $`2^k`$ terms with unit
coefficients at positions in $`S`$, so the result has norm at most
$`2^k\delta`$. All exponential terms except the target are annihilated.
The value is

```math
U_{g_*}\alpha_{g_*}^a
 \prod_{g\ne g_*}\bigl(\alpha_{g_*}^{q_{\nu(g)}}-\alpha_g^{q_{\nu(g)}}\bigr).
```

Choose constants in (2) uniformly for the finite set
of possible ratios. Each factor has modulus at least $`c N^{-A_0}`$,
so the result has norm at least $`c_0 c^k N^{-A_0k}`$.
For $`k=0`$ this is the bound $`c_0`$ with the empty product $`1`$.
It follows that

```math
R^{1/4}\le C_7 N^{A_0 k+1}.
```

For $`J=2^k(A_0 k+1)`$, the right-hand side is
$`O((\log(2R))^J)`$. Use $`\log x\le x^\eta/\eta`$ for $`x\ge1`$
with $`\eta=1/(8J)`$ to give an effective bound for $`R`$. The thresholds
for $`Q\le M`$ and for the state error to drop below $`1/2`$ are
effective by the same estimate. Take the maximum over all possible
embeddings attaining $`R`$.

All $`\sigma(b_n)`$ now have simultaneous effective bounds independent
of the cofactor degree. Choose a $`\mathbb{Q}`$-basis of $`K`$ consisting of
algebraic integers. The traces pairing each $`b_n`$ with those basis
elements are bounded integers. By nondegeneracy of the trace pairing,
enumerating these integers lists a finite set containing every feasible
coefficient. Retain entries whose original real values are in $`[0,1]`$
and include $`0,1`$. Graph vertices record the last $`w`$ coefficients.
The initial vertex fixes $`b_0=1`$ and zeros at negative indices.
Each edge chooses $`c_n\in\{0,1\}`$, computes $`b_n`$ by the recurrence,
and is retained when the result is in the finite set.
A finite factorization gives a path to $`w`$ consecutive zeros.
Conversely any such path extends by zeros to a finite factorization.
Finite reachability proves Theorem 1.

This is an effective decision procedure for fixed weights.
The proof does not enumerate candidate graphs. Together with the finite
candidate superset for fixed support and the equal-weight decision
procedure, it decides whether any given four-point support admits
a counterexample. The fairness question over all four-point supports
remains open.
