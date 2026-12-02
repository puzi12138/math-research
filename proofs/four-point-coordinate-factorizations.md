# Nonnegative convolution factors of finite sumsets with additive coordinates

**English** · [简体中文](four-point-coordinate-factorizations.zh-CN.md)

A binary polynomial has all coefficients in $`\{0,1\}`$. For a finite set $`A\subset\mathbb{Z}_{\ge0}`$ containing $`0`$, write $`F_A(x)=\sum_{a\in A}x^a`$. A normalized factorization has real nonnegative coefficients and both constant terms equal to one. A binary output is *fair* if every such factorization has binary factors. This is the finite uniform-sum problem for independent integer-valued random variables after translation and normalization at the least outcome.

## A bijection of factorizations

**Theorem.** Let $`A,D`$ be finite sets of nonnegative integers containing zero. Assume

```math
(A+A-A)\cap(D-D-D)=\{0\}. \qquad (1)
```

There is a bijection between ordered normalized nonnegative factorizations of $`F_A F_D`$ and pairs of ordered normalized nonnegative factorizations of $`F_A`$ and $`F_D`$. If the two axis factorizations are $`F_A=P_A B_A`$ and $`F_D=P_D B_D`$, the corresponding factors of the output are $`P=P_A P_D`$ and $`B=B_A B_D`$. Each coefficient in either product is the product of the two coefficients at its unique pair of coordinates.

**Proof.** If $`a+d=a'+d'`$, then $`a+0-a'=d'-d-0`$. Condition (1) makes both sides zero. Hence $`S=A+D`$ has unique coordinates and $`F_A F_D=F_S`$. If $`s_1+s_2=s_3`$ in $`S`$, write $`s_i=a_i+d_i`$. The same condition gives

```math
a_1+a_2-a_3=d_3-d_1-d_2=0. \qquad (2)
```

Now let $`PB=F_S`$. Because the factors are nonnegative with constant term one, both supports lie in $`S`$. Write $`p_i=[x^i]P`$ and $`b_j=[x^j]B`$. For every positive product $`p_i b_j`$, its output index $`i+j`$ lies in $`S`$ as well. In each factor replace the monomial $`x^{a+d}`$ by $`X^aY^d`$ without changing its coefficient. Equation (2) proves the coefficientwise identity

```math
\widetilde P(X,Y)\widetilde B(X,Y)=F_A(X)F_D(Y).
```

In the unique factorization domain $`\mathbb{R}[X,Y]`$, every irreducible divisor of the right side belongs, up to a scalar, to just one variable. Indeed, degrees in the other variable add in a product. Thus each lifted factor is a product of a polynomial in $`X`$ and one in $`Y`$. Its constant term one gives

```math
\widetilde P(X,Y)=\widetilde P(X,0)\widetilde P(0,Y),
```

and likewise for $`\widetilde B`$. These axis restrictions inherit nonnegativity. Setting $`Y=0`$ and then $`X=0`$ in the product gives the two stated axis factorizations, uniquely for the given ordered pair. Conversely, multiply any two such axis factorizations and set $`X=Y=x`$. Axis factor supports lie in $`A,D`$ respectively, so the unique coordinates preserve the individual coefficient products. This proves the bijection. $`\square`$

It follows that $`F_S`$ is fair if and only if $`F_A`$ and $`F_D`$ are both fair. An unfair axis factorization extends by assigning the other whole axis output to its cofactor. Thus the theorem imposes no number-field restriction and needs no arithmetic progression or periodicity of the locations.

## Four-point factors and the full sign test

The support sizes of $`P_A,P_D`$ multiply to give the support size of $`P`$. If $`P`$ has four terms, either it is supported on one axis or the two sizes are $`2,2`$. In the latter case the factors are $`1+x^h`$ and $`1+x^k`$ with $`h\in A`$, $`k\in D`$ positive. Indeed each factor in a normalized factorization of a binary polynomial has all coefficients at most one and leading coefficient one. A binary factor makes its cofactor integral by the coefficient recurrence, hence binary by nonnegativity and the same coefficient bound.

In particular, $`F_S`$ admits an unfair four-point factor exactly when $`F_A`$ or $`F_D`$ does. A smallest counterexample by output cardinality cannot have (1) with $`|A|,|D|\gt 1`$. Even if $`S=A+D`$ has unique coordinates but (1) fails, an unfair four-point factorization on two four-point-fair axes must have an **actual** pair $`p_i b_j\gt 0`$ for which (2) fails. Otherwise the entire lifting proof applies to it. Applying the same argument to both reversed factors gives this requirement from the far endpoint as well.

For a specified normalized candidate $`P`$ under (1), the following test is necessary and sufficient.

1. Its support lies in $`S`$. Its coordinate lift equals the product of its two axis restrictions $`P_A(X)P_D(Y)`$.
2. $`P_A\mid F_A`$ and $`P_D\mid F_D`$ as real polynomials.
3. Both polynomial quotients are coefficientwise nonnegative.

The product of the two quotients gives the unique finite cofactor. For a four-point factor using both axes, this is an elementary test of two binary words. Along each residue class modulo $`h`$, every maximal run of consecutive occupied sites of $`A`$ in steps of $`h`$ must have even length. The same holds for $`D`$ with step $`k`$. In fact $`b_n+b_{n-h}=\mathbf{1}_A(n)`$ starts at zero before each run, alternates $`1,0`$ within it, and must end at zero before the next vacant site. Runs extending to the last occupied site are included. Conversely these even runs construct both binary quotients.

Polynomial divisibility by itself has a strict sign limitation even for a fractional four-point candidate. Set $`a=(3-\sqrt5)/2`$, $`P=1+a x+a x^2+x^3`$ and $`C=1+x+\cdots+x^9`$. Since $`P=(1+x)(1+(a-1)x+x^2)`$ and its quadratic factor divides $`\Phi_5`$, both $`P`$ and its conjugate divide $`C`$. In the unique quotient, $`b_1=1-a`$, $`b_2=(1-a)^2`$, and $`b_3=-a(b_1+b_2)\lt 0`$. This is a signed division of a binary output.

## Spacing, and the boundary of the conclusion

Write $`D=mJ`$, $`f=\max A`$, with $`m\gt f`$. Since $`A+A-A\subset[-f,2f]`$, (1) holds for every finite placement set $`J\ni0`$ whenever $`m\notin A+A-A`$. In particular $`m\gt 2f`$ always suffices. The reduction inside $`mJ`$ is exact as well, since normalization and nonnegativity force every axis factor exponent to be a multiple of $`m`$.

The strict universal threshold for splitting factors cannot include $`m=2f`$. For $`f\ge1`$ take $`A=\{0,f\}`$ and $`D=2f\{0,1,\ldots,5\}`$. The output has unique coordinates and equals

```math
\sum_{i=0}^{11}x^{if}
=(1+x^{3f}+x^{6f}+x^{9f})(1+x^f+x^{2f}).
```

In the four-point factor the $`A`$-coordinate zero occurs over $`0,6f`$ and the $`A`$-coordinate $`f`$ over $`2f,8f`$. Its support is not a Cartesian product. Both displayed factors are binary.

For a fixed nonuniform four-point factor, exact repetition admits a single-cell reduction at every spacing greater than the cell span. [Single-cell reduction](four-point-exact-repetition.md)
