# Direct bases for two congruence lattices

**English** · [简体中文](cap-lattice-bases.zh-CN.md) · [Four-dimensional cap bounds](affine-caps.md) · [Contents](../../README.md)

For a prime $`p`$ and a surjection $`T:\mathbb F_p^4\to\mathbb F_p^3`$, the integer solutions of its three congruences form the lattice

```math
\Lambda(T)=\{x\in\mathbb Z^4:T(x\bmod p)=0\}.
```

It has index $`p^3`$ in $`\mathbb Z^4`$. The four-dimensional cap constructions use two possible shapes of this lattice. A basis close to the coordinate axes lets one fit the same small grid cap in every coset. A body-centered basis makes every sufficiently short nonzero vector point along one of eight approximate diagonals. The following construction supplies both bases in the original coordinate system.

**Proposition.** Write $`U`$ for a matrix whose columns form an integer basis of $`\Lambda(T)`$, and $`e_i`$ for the standard vectors in $`\mathbb R^4`$.

1. For each sufficiently large prime $`p`$, one can choose $`T,U`$ so that $`p^{-3/4}U\to I_4`$ as $`p\to\infty`$.
2. Fix $`1<s<2`$. For any sequence $`K\to\infty`$ and primes $`p\sim (s^4/2)^{1/3}K^{4/3}`$, one can choose $`T,U`$ such that, with $`\mathbf 1=(1,1,1,1)^{\mathsf T}`$,

```math
K^{-1}U\longrightarrow
\big[\, (s/2)\mathbf 1,\ s e_2,\ s e_3,\ s e_4\,\big].
```

The limiting columns generate the body-centered lattice $`s(\mathbb Z^4+\mathbb Z\mathbf 1/2)`$ of covolume $`s^4/2`$. The prime number theorem gives primes of the required size for every sufficiently large integer $`K`$. The more general approximation of oriented unimodular lattices follows from equidistribution of Hecke points. [Einsiedler–Mozes–Shah–Shapira, Theorem 5.3](https://arxiv.org/pdf/1305.2678#page=23)

## 1. Two small factors of any nonzero residue

For every sufficiently large prime $`q`$ and every $`R\in\mathbb F_q^\times`$ there are integers $`1\le h,t\le q^{9/10}`$ such that $`ht\equiv R\pmod q`$.

To prove this, let $`C=\{(x,y)\in\mathbb F_q^2:xy=R\}`$. It has $`q-1`$ points. Write $`r(v)=|C\cap(v+C)|`$. For $`v\ne0`$, subtracting the two equations gives a nontrivial affine linear equation. Every line meets $`C`$ in at most two points, as follows by substitution using $`R\ne0`$. Thus $`r(v)\le2`$. With $`r(0)=q-1`$ and $`\sum_v r(v)=(q-1)^2`$, this gives $`\sum_v r(v)^2\le3(q-1)^2`$.

Set $`e_q(u)=\exp(2\pi i u/q)`$ and $`A(\xi)=\sum_{z\in C}e_q(\xi\cdot z)`$. Character orthogonality gives

```math
\sum_{\xi\in\mathbb F_q^2}|A(\xi)|^4
=q^2\sum_v r(v)^2\le3q^2(q-1)^2.
```

The transformations $`(x,y)\mapsto(ax,a^{-1}y)`$ for $`a\in\mathbb F_q^\times`$ preserve $`C`$. Each nonzero frequency belongs to an orbit of $`q-1`$ frequencies with the same Fourier coefficient. Consequently $`|A(\xi)|\ll q^{3/4}`$ for every $`\xi\ne0`$, uniformly in $`R`$.

Put $`m=\lfloor q^{9/10}/2\rfloor`$, $`I=\{0,\ldots,m-1\}`$, and use the nonnegative weight

```math
W(x)=\frac{1}{m}\#\{(i,j)\in I^2:x=m+i-j\bmod q\}.
```

It is supported on $`[1,2m-1]`$. Its normalized Fourier coefficients satisfy

```math
\widehat W(\xi)=\frac{e_q(-m\xi)}{qm}
\left|\sum_{i\in I}e_q(-i\xi)\right|^2 .
```

Thus $`\widehat W(0)=m/q`$ and $`\sum_\xi|\widehat W(\xi)|=1`$ by orthogonality. Expanding both weights and using the uniform bound for $`A`$ gives

```math
\sum_{(x,y)\in C}W(x)W(y)
=(q-1)(m/q)^2+O(q^{3/4}).
```

The main term has order $`q^{4/5}`$, so the sum is positive for all sufficiently large $`q`$. Any point in its support gives the required two factors.

## 2. A basis for three simultaneous congruences

Choose three distinct primes $`q_1,q_2,q_3<p`$, write $`P=q_1q_2q_3`$, and select integers $`0<c_i<q_i`$ and $`t_i>0`$ satisfying

```math
c_it_i\equiv -p(P/q_i)^{-1}\pmod {q_i}.
```

Each inverse exists since the three primes are distinct. For $`1\le i\le3`$ put $`\widetilde T_i(x)=q_i x_{i+1}-c_i x_1`$ over the integers, and let $`T`$ be their reduction modulo $`p`$. The last three columns form an invertible diagonal matrix over $`\mathbb F_p`$, so $`T`$ is onto.

Use four column vectors $`v_0,v_1,v_2,v_3`$. Set $`(v_0)_1=P`$ and $`(v_0)_{i+1}=c_iP/q_i`$. For $`1\le j\le3`$ set $`n_j=(P/q_j)t_j`$. The first coordinate of $`v_j`$ is $`n_j`$, and the others are

```math
(v_j)_{i+1}=\frac{c_i n_j+p\,\delta_{ij}}{q_i}
\qquad(1\le i\le3).
```

Here $`\delta_{ij}`$ is one if $`i=j`$ and zero otherwise. For $`i=j`$, the residue condition ensures divisibility of the numerator by $`q_i`$. For $`i\ne j`$ we have $`q_i\mid n_j`$. The vectors are therefore integral, with $`\widetilde T(v_0)=0`$ and $`\widetilde T(v_j)`$ equal to $`p`$ times the $`j`$th coordinate vector of $`\mathbb Z^3`$.

If $`\widetilde T(x)=0`$ for $`x\in\mathbb Z^4`$, each $`q_i`$ divides $`x_1`$ because $`q_i`$ and $`c_i`$ are coprime. Thus $`P\mid x_1`$, and the remaining coordinates force $`x=(x_1/P)v_0`$. For any $`x\in\Lambda(T)`$ write $`\widetilde T(x)=p a`$ with $`a\in\mathbb Z^3`$. Then $`x-\sum_j a_jv_j`$ is an integer multiple of $`v_0`$. The four columns generate the whole kernel lattice. Their images under $`\widetilde T`$ and the nonzero first coordinate of $`v_0`$ also prove linear independence.

## 3. Choosing the two shapes

**Coordinate lattice.** Take $`q_i\sim p^{1/4}`$, choosing, for instance, the first three primes above $`p^{1/4}`$. The prime number theorem gives this asymptotic for all three. Apply Section 1 with $`R=-p(P/q_i)^{-1}\bmod q_i`$ to obtain $`c_i,t_i\le q_i^{9/10}`$. Then $`P\sim p^{3/4}`$, $`n_j/P=t_j/q_j=o(1)`$, and $`c_i/q_i=o(1)`$. Consequently $`v_0/p^{3/4}\to e_1`$. In $`v_j`$ the term $`p/q_j\sim p^{3/4}`$ occurs in coordinate $`j+1`$, while all terms involving $`n_j`$ are $`o(p^{3/4})`$. This gives $`v_j/p^{3/4}\to e_{j+1}`$.

**Body-centered lattice.** Fix $`s`$ and take $`K,p`$ as in the second assertion. Choose distinct primes $`q_i\sim p/(sK)`$, again possible by the prime number theorem. Set $`c_i=q_i-h_i`$ and apply Section 1 to

```math
h_it_i\equiv p(P/q_i)^{-1}\pmod {q_i}.
```

This gives $`h_i,t_i=o(q_i)`$ and the required congruence for $`c_i`$. Now $`c_i/q_i\to1`$ and

```math
P\sim\frac{p^3}{s^3K^3}\sim\frac{sK}{2},\qquad
\frac{p}{q_i}\sim sK,\qquad n_j=o(K).
```

The formula for $`v_0`$ gives $`v_0/K\to(s/2)\mathbf 1`$. For $`j=1,2,3`$, the formula for $`v_j`$ gives $`v_j/K\to s e_{j+1}`$. These are the claimed convergences of bases in the fixed coordinates of the box.
