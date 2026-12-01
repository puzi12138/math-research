# Two infinite families of four-point candidates with integer mean

**English** · [简体中文](four-point-integer-mean-examples.zh-CN.md)

Let $P=1+s x^u+t x^v+x^w$ with integer exponents $0\lt u\lt v\lt w$ and $0\lt s,t\le1$. Its probability weights are proportional to its coefficients, so its mean is $P'(1)/P(1)$. A realization of $P$ is a finite nonnegative polynomial $B$ with $B(0)=1$ for which $C=PB$ has all coefficients in $`\{0,1\}`$. When the sum of two independent integer-valued variables is uniform on its support, translating their minima to zero and dividing each probability generating polynomial by its constant term gives this product.

The two families below have integer mean, primitive nonsymmetric support, and algebraic-integer inner weights. All roots of both conjugates lie in the annulus $1/2\lt |x|\lt2$. The coefficient-diameter bound rules out a realization for every member of either family.

## The coefficient-diameter bound

Write $`E=\{0,u,v,w\}`$ and $p_e=[x^e]P$. For an embedding $\sigma$ of the coefficient field into $\mathbb C$ and an inner exponent $`d\in\{u,v\}`$, define

```math
A=|\sigma(p_d)|,\qquad R=\sum_{e\in E\setminus\{d\}}|\sigma(p_e)|.
```

A realization requires $A\le R$. This is the coefficient-diameter argument from the four-point gap bound. [Four-point gap bound, Section 1](four-point-gap-bound.md#1-normalize-and-arrange-the-coefficients-in-columns)

Indeed, ascending coefficient comparison places each $b_j=[x^j]B$ in the coefficient field of $P$. Extend the coefficients of $B$ and $C$ by zero and let $`\mathcal S=\{\sigma(b_j):j\in\mathbb Z\}`$. If $b_j>0$, then $c_{j+d}=1$ because $p_db_j>0$ and the product is binary. In the embedding this gives

```math
1-\sigma(p_d)\mathcal S\ \subseteq\ \sum_{e\in E\setminus\{d\}}\sigma(p_e)\mathcal S .
```

For the element zero of $\mathcal S$, the inclusion follows by taking $1$ in the summand at $e=0$ and zero in the other summands. Since $\mathcal S$ contains both $0$ and $1$, its diameter is positive. The diameter of a sum of sets is at most the sum of their diameters, giving $A\le R$ upon division by $\operatorname{diam}(\mathcal S)$. Reversal also exchanges the two inner coefficients. For $N=\deg B$, the reversal of the product is the product of $x^wP(1/x)$ and $x^NB(1/x)$. The latter has constant term $1$ because the leading coefficient of $C$ is $1$ and $P$ is monic.

## Family 1

For each integer $k\ge8$, take

```math
\phi=\frac{1+\sqrt5}{2},\qquad
s=\phi-1,\quad t=2s-1,\qquad
(u,v,w)=(k-2,k+1,2k+1).
```

The weights satisfy $0\lt t\lt s\lt1$ and are algebraic integers because $\phi^2-\phi-1=0$. Any common divisor of the exponents divides $v-u=3$ and $w-2u=5$. The support is therefore primitive, and $u+v=w-2$ gives nonsymmetry. The mean is $k$ because $P'(1)-kP(1)=-2s+t+1=0$.

Under conjugation the inner weights are $-\phi$ and $-(2\phi+1)$. At $d=v$ the diameter test gives the obstruction

```math
A=2\phi+1,\qquad R=\phi+2,\qquad A-R=\phi-1>0.
```

## Family 2

For each integer $k\ge10$, take

```math
s=\frac{3-\sqrt5}{2},\qquad t=4s-1,\qquad
(u,v,w)=(k-4,k+1,2k+1).
```

Here $1/3\lt s\lt1/2$ and $s\lt t\lt1$. Both weights are algebraic integers because $s^2-3s+1=0$. Any common divisor of the exponents divides $v-u=5$ and $w-2u=9$, and $u+v=w-4$. The mean is $k$ because $P'(1)-kP(1)=-4s+t+1=0$.

Let $S=(3+\sqrt5)/2$ be the conjugate of $s$. At $d=v$ in the conjugate polynomial, the coefficient modulus exceeds twice the sum of the other coefficient moduli.

```math
A=4S-1,\qquad R=S+2,\qquad A-2R=2S-5=\sqrt5-2>0.
```

## Root bounds for both families

On $|x|\le1/2$, bound the sum of the nonconstant term moduli for the polynomial and its reversal. The following bounds are valid in both embeddings, using inner coefficient moduli below $2,5$ in the first family and below $3,11$ in the second.

```math
L_1=2\cdot 2^{-6}+5\cdot 2^{-9}+2^{-17},\qquad
L_1^{\vee}=5\cdot 2^{-8}+2\cdot 2^{-11}+2^{-17}.
```

```math
L_2=3\cdot 2^{-6}+11\cdot 2^{-11}+2^{-21},\qquad
L_2^{\vee}=11\cdot 2^{-10}+3\cdot 2^{-15}+2^{-21}.
```

All four bounds are below $1$. Since the constant terms are $1$, the polynomials and their reversals have no roots in the closed disk $|x|\le1/2$. This gives the claimed open annulus. The other real embedding in each family also has no unit-circle root, by $A>R$.

The general realization question for integer-mean four-point candidates remains open.
