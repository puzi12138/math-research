# Fairness of repeated binary words

**English** · [简体中文](four-point-repeated-cells.zh-CN.md) · [Bounded runs of ones](four-point-bounded-one-runs.md)

Fix a binary polynomial $`F`$ with both endpoint coefficients one and let $`f=\deg F`$. For any integers $`m\gt f`$ and $`l\ge1`$ consider

```math
C(x)=F(x)\sum_{j=0}^{l-1}x^{jm}.
```

The cells may be adjacent, and both the period and the number of copies are unrestricted. Consider normalized nonnegative factorizations $`PB=C`$ with $`P(0)=B(0)=1`$. These are exactly the normalized integer-support uniform convolutions. Every coefficient of either factor is at most one, and both leading coefficients are one.

**Theorem 1.** If $`F`$ has at most four nonzero terms, every such factorization is fair, meaning that both factors are binary. The numbers of terms in the two factors are unrestricted.

**Theorem 2.** For an arbitrary specified $`F`$, there is a finite exact algebraic decision whether any $`m\gt f`$ and $`l\ge1`$ admit an unfair four-point factor. The three positive support exponents $`u\lt v\lt w`$ and the two internal weights are unknown. An unfair factorization, if one exists, can be recovered. No bound on the cofactor or on the periods is part of the input.

## Removing the repeated copies

Write $`P^{\ast}(x)=x^{\deg P}P(1/x)`$, $`R=P^{\ast}/P`$, and $`Q=P^{\ast}B=RC`$. At the given real embedding every unit-circle root in $`P`$ and its reciprocal have equal multiplicities. The denominator of the reduced ratio $`R=N/H`$ is therefore free of unit-circle roots. Normalize $`H(0)=N(0)=1`$. We have $`R(1)=1`$. All roots of $`G=\sum_{j=0}^{l-1}x^{jm}`$ lie on the unit circle. Consequently $`H\mid FG`$ implies $`H\mid F`$, and $`T=RF`$ is a real polynomial. Also

```math
Q=TG,\qquad \deg T=f,\qquad T(0)=[x^f]T=1 .
```

Here the degree and endpoints use $`R(0)=R(\infty)=1`$. Because $`m\gt f`$, the coefficients on the first cell of $`Q`$ are precisely those of $`T`$, so $`T`$ is nonnegative. Since $`R(x)R(1/x)=1`$,

```math
T(x)T(1/x)=F(x)F(1/x),\qquad T(1)=F(1).
```

If $`T`$ is binary then $`Q`$ is binary. To see why both factors must now be binary, suppose $`p_e=p\in(0,1)`$ is the first fractional coefficient of $`P`$. All earlier coefficients of $`B`$ are integers by the recursion from $`PB=C`$. The positive coefficient $`c_e`$ satisfies $`1=c_e=b_e+p+\text{a nonnegative integer}`$, giving $`b_e=1-p`$. Thus $`q_{\deg P}=\sum_jp_j b_j\ge1+p(1-p)\gt 1`$, a contradiction. Hence $`P`$ is binary and the recursion makes $`B`$ binary as well.

## Words with at most four occupied sites

For $`f\gt 0`$, the interior coefficients of $`T`$ have sum and sum of squares both equal to $`F(1)-2`$, by mass and the zero-lag autocorrelation. If this number is zero or one, nonnegativity immediately makes the interior coefficients binary. For $`f=0`$, $`T=1`$.

Suppose $`F`$ has four terms. Let $`\delta`$ be the nearest distance between an interior point of its support and an endpoint. Its two interior points are distinct, so $`\delta\lt f/2`$. The largest positive autocorrelation lag below $`f`$ equals $`f-\delta`$. This description holds for any positive support with endpoints $`0,f`$ and at least one interior point, so the nearest such distance for $`T`$ is also $`\delta`$. The lag $`f-\delta`$ sees only endpoint–interior pairs, as the distance between two interior points is at most $`f-2\delta`$. Hence

```math
t_\delta+t_{f-\delta}=f_\delta+f_{f-\delta}\in\{1,2\},
```

where lower-case letters denote coefficients. If this sum is one, the selected pair and the remaining interior coefficients each have mass one. Each group contributes at most one to the sum of squares. Equality in their combined sum of squares, two, forces a single unit term in each group. If the pair has sum two, all remaining interior terms vanish. Two numbers of sum two and sum of squares two are both one. This proves Theorem 1.

For example take $`m=6`$ and $`F=1+x+x^3+x^5`$. Each cell is the six-bit word $`110101`$, with four changes inside each copy. Any number of adjacent copies gives a fair sum support. When $`4\mid l`$, it has an actual four-point uniform factor $`1+x^6+x^{12}+x^{18}`$, with cofactor $`F\sum_{j=0}^{l/4-1}x^{24j}`$.

## Bounding the span of an arbitrary four-point factor

Let $`P=1+s x^u+t x^v+x^w`$ with $`0\lt u\lt v\lt w`$ and $`s,t\gt 0`$. If $`R\ne1`$, put $`d=\deg H=\deg N\gt 0`$, and let $`E=\{0,u,v,w\}`$ and $`U=E\cup(w-E)`$. The gap between any two successive elements of $`U`$ is at most $`d`$.

Indeed, split $`U`$ at all gaps exceeding $`d`$. If there is more than one component, the first and last components are disjoint and are reflections of one another. Restrict $`P`$ and $`P^{\ast}`$ to the first component to obtain $`L`$ and $`M`$, respectively. Multiplication by $`H`$ or $`N`$ extends each component by at most $`d`$, so $`HP^{\ast}=NP`$ gives $`HM=NL`$ on the first component independently. Thus $`M,L`$ have the same degree and the same mass. Both have constant coefficient one. In the two restrictions combined, every nonconstant term corresponds to one of the two interior support points of the original $`P`$ in the first or last component. There are at most two in total. Equal degree therefore makes the restrictions both constant or both binomials of the same degree and mass. Either way $`M=L`$, forcing $`R=1`$, a contradiction.

For the two outer gaps there is a better bound. Coprimality and $`NN^{\ast}=HH^{\ast}`$ imply $`N`$ is proportional to $`H^{\ast}`$. Evaluation at one gives $`N=H^{\ast}`$. Write $`r=\min(u,w-v)`$. The first nonzero degree of $`P^{\ast}-P`$ is $`r`$, since in the tied case $`u=w-v`$ the hypothesis $`R\ne1`$ requires $`s\ne t`$. Hence the first nonzero degree of $`N-H`$ is also $`r`$. The latter polynomial is antisymmetric under degree-$`d`$ reversal, which implies $`2r\lt d`$. There are at most six points in $`U`$, and its first and last gaps both equal $`r`$. Thus

```math
w\le 2r+(|U|-3)d\lt 4d.
```

This span estimate holds for the positive four-term polynomial itself. For an unfair factorization $`R\ne1`$. All $`d`$ roots of the denominator, counted with multiplicity, are off the physical unit circle and are roots of $`C`$. In the repeated-cell problem $`H\mid F`$, so $`w\lt 4f`$ independently of $`m,l`$.

## Finite decision

1. Enumerate the monic real polynomials $`T`$ with $`TT^{\ast}=FF^{\ast}`$, $`T(0)=1`$, degree $`f`$, and nonnegative coefficients. Allocate roots of $`FF^{\ast}`$ with their multiplicities to $`T`$ and verify the conditions. This uses finitely many real algebraic numbers. Discard $`T=F`$ since it gives $`Q=C`$. For each remaining $`T`$, reduce $`R=T/F=N/H`$, retaining the required equal degrees and $`R(1)=1`$.
2. Enumerate $`w\lt 4f`$ and $`0\lt u\lt v\lt w`$. For symmetric support $`u+v=w`$, coefficient $`w`$ of $`PB`$ forces $`b_u=b_v=0`$, which rules out a first fractional coefficient at either index by the prefix recursion. For other supports solve $`HP^{\ast}=NP`$ as a linear system in $`s,t`$. Any difference between solutions, $`D_0=a x^u+b x^v`$, satisfies $`Hx^wD_0(1/x)=ND_0`$. If both differences are nonzero, comparing orders at zero forces $`w-v=u`$. If only one changes, its index must be $`w/2`$, and cancellation forces $`N=H`$. Both cases are excluded. Keep solutions with $`0\lt s,t\le1`$ and at least one fractional weight.
3. Fix a retained $`P`$. If $`m\gt f+w`$, then $`b_j\gt 0`$ forces $`j,j+w`$ into the same cell interval $`[im,im+f]`$, since different intervals are at distance greater than $`w`$. Its entire contribution belongs to that cell. Thus the first cell on its own factors as $`PB_0=F`$ with $`B_0\ge0`$. Conversely this factorization can be repeated for every such $`m,l`$. One polynomial division and sign check settles the entire range of large periods.
4. For each of the finitely many $`f\lt m\le f+w`$, reduce the rational function $`F/[P(1-x^m)]`$. The cofactor $`B_l=C/P`$ is polynomial exactly when the reduced denominator divides $`1-x^{lm}`$. A multiple root or a root of infinite order excludes every $`l`$. Otherwise let $`L`$ be the least common multiple of $`m`$ and the orders of all denominator roots. The possible $`l`$ for polynomial divisibility are the multiples of $`l_0=L/m`$. For $`l=kl_0`$,

```math
B_l=B_{l_0}\sum_{j=0}^{k-1}x^{jm l_0},\qquad
\deg B_{l_0}=f+(l_0-1)m-w\lt m l_0.
```

Thus nonnegativity is equivalent to $`B_{l_0}\ge0`$. Torsion testing is finite: a primitive root of order $`n`$ and absolute degree $`D`$ satisfies $`\varphi(n)=D`$ and $`n\le2D^2`$. For each prime power $`p^a`$, $`\varphi(p^a)^2/p^a\ge1`$ except for $`p^a=2`$ where the value is $`1/2`$. This proves Theorem 2 and gives a witness when one exists. The decision result is proved for every specified cell; it has not been run on all possible cells.

The results allow adjacent repeats at all lengths. An earlier two-block theorem with an explicit large-gap hypothesis is [Hasanbegović, Theorem 4](https://arxiv.org/html/2611.14596v1#S4).
