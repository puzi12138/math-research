# A four-point weight restriction from five convolution coefficients

[简体中文](four-point-weight-window.zh-CN.md)

Let $`0\lt u\lt v\lt w`$ be integers and let $`0\lt s\lt 1,\ 0\lt t\le1`$. Put

```math
P=1+s x^u+t x^v+x^w,\qquad L=1-s+s^2,\qquad M=1-2s+3s^2.
```

Let $`B=\sum b_nx^n`$ be any finite nonnegative polynomial with $`b_0=1`$, and let $`C=\sum c_nx^n`$ be any finite binary polynomial. All coefficients at negative indices are zero.

**Theorem 1 (exact products).** If $`PB=C`$, then $`I=b_{2u-v}`$ satisfies

**Equation (1)**

```math
I\in\{0,1\},\qquad L-tI\ge0,\qquad t^2 I\ge tM-L.
```

In particular $`tM\gt L`$ requires $`v\le2u,\ b_{2u-v}=1,\ t\le L`$. Thus all integer supports are excluded when

**Equation (2)**

```math
t\gt \max\{L,L/M\}.
```

Reversal gives the corresponding condition with the weights interchanged. Since $`M-L=s(2s-1)`$ and $`M\gt 0`$, (2) contains a nonempty interval of $`t`$ for each $`1/2\lt s\lt 1`$.

**Proof.** At $`0\le n\lt u`$ we have $`b_n=c_n`$. The contribution $`s`$ at $`u`$ forces $`b_u=1-s\gt 0`$. At $`v`$, $`b_v\le1-t`$. Rows $`2u`$ and $`u+v`$ respectively receive the positive terms $`s b_u`$ and $`t b_u`$, so each sums to one. The contributions from the unit at $`w`$ come from indices $`2u-w,\ u+v-w\lt u`$. Their cofactor values are binary and therefore must vanish in these rows. Consequently

```math
b_{2u}=L-tI,\qquad b_{u+v}=1-t(1-s)-s b_v .
```

The index $`2u-v\lt u`$ makes $`I`$ binary. Keeping two nonnegative contributions in row $`2u+v`$ gives

```math
1\ge t b_{2u}+s b_{u+v}
 \ge t(L-tI)+s\{1-t(1-s)-s(1-t)\}=1-L+tM-t^2I.
```

This proves (1), including when some of the displayed indices coincide or are negative. In the exact problem $`B`$ is monic because the leading coefficient of $`PB`$ is one. Reversing both factors preserves normalization. ∎

The exact theorem also holds for $`1+s x^u+t x^v+\sum_{e\in E}x^e`$, with any finite set of distinct integers $`e\gt v`$. Each additional unit term has an input index below $`u`$ in rows $`2u,u+v`$, so its contribution there vanishes separately. In the final row it contributes a nonnegative term.

## One fractional weight

If exactly one interior weight is fractional, reverse if necessary to place it at $`u`$, giving $`t=1`$. If $`s\gt 1/2`$, then $`M\gt L`$ and $`1\gt L`$, in contradiction to Theorem 1. A monic factor of the monic integer polynomial $`C`$ has algebraic-integer coefficients, which excludes $`s=1/2`$. Every such exact product therefore requires

**Equation (3)**

```math
0\lt s\lt 1/2.
```

At $`2u`$, taking $`I=1`$ would exceed the unit budget together with $`s b_u\gt 0`$. Thus $`I=0`$, and saturation at $`v`$ gives $`b_v=0`$. More precisely,

```math
b_u=1-s,\qquad b_{2u}=1-s+s^2,\qquad b_{u+v}=s,\qquad
 b_{2u+v}=s(1-2s).
```

For the last identity observe that $`b_n\in\{0,1,1-s\}`$ for $`0\le n\lt 2u`$. All nonnegative predecessor indices $`n-u,n-v,n-w`$ are below $`u`$ there and carry binary inputs. The remaining budget in row $`2u+v`$ is $`s(1-2s)`$. The cofactor value at $`2u+v-w\lt 2u`$, if positive, would be at least $`1-s\gt s(1-2s)`$, so it vanishes.

**Corollary.** For $`t=1,\ 0\lt s\lt 1`$, every realization satisfies

```math
w\notin\{5u,\ 3u+2v,\ 5u+v,\ 4u+2v\}.
```

These exclusions allow $`s`$ arbitrarily close to zero. Suppose $`w`$ takes one of the four displayed values, all of which exceed $`4u`$. Set $`A_j=b_{ju},\ Q_j=b_{ju+v}`$. We already have $`b_{2u-v}=0`$. At $`3u-v`$ the fractional input vanishes and the remaining possible input $`b_{3u-2v}`$ is binary since $`3u-2v\lt u`$. Thus $`b_{3u-v}`$ is binary, also when its index is negative. The positive term $`sA_2`$ in row $`3u`$ forces $`b_{3u-v}=0`$, giving $`A_3=1-s+s^2-s^3\gt 0`$. At $`4u-v`$ the only remaining predecessor is $`4u-2v\lt 2u`$, with value in $`\{0,1,1-s\}`$. Hence $`b_{4u-v}\in\{0,s,1\}`$. Row $`4u`$ receives $`sA_3\gt 0`$ and excludes one, so

```math
A_4=1-sA_3-b_{4u-v}\ge1-2s\gt 0.
```

If $`w=5u`$, row $`w`$ receives $`sA_4\gt 0`$ in addition to $`b_0=1`$. Each of the other three candidate spans exceeds $`4u+v`$. Rows $`3u+v,\ 4u+v`$ thus receive no contribution from $`x^w`$, and

```math
Q_3=1-A_3-sQ_2=s-2s^2+3s^3\gt 0,\qquad
 Q_4=1-A_4-sQ_3=s(A_3-Q_3)+b_{4u-v}\gt 0.
```

Here $`A_3-Q_3=(1-2s)+s^2(3-4s)\gt 0`$. At $`w=3u+2v,\ 5u+v,\ 4u+2v`$, the extra contributions in row $`w`$ are $`Q_3,\ sQ_4,\ Q_4`$, respectively. Each is a contradiction. ∎

## A uniform lower bound on the coefficient error

**Theorem 2.** Throughout (2), all the stated $`B,C`$ obey

**Equation (4)**

```math
\max_{0\le n\le 2u+v}|[x^n](PB-C)|
 \ \ge\ \min\left\{\frac{t-L}{1+s+t},\frac{tM-L}{(1+s+t)^2}\right\}\gt 0.
```

This forward error bound requires only $`b_0=1`$. Applying it after reversal also requires the leading coefficient of $`B`$ to be one.

**Proof.** Write $`\varepsilon`$ for the left side. Condition (2) gives $`t\gt L\gt s`$. The first term on the right increases with $`t`$ and at $`t=1`$ equals $`s(1-s)/(2+s)`$, so we may assume $`\varepsilon\lt s(1-s)/(2+s)`$. The target at $`u`$ is one, and

```math
|b_u-(1-s)|\le\varepsilon,\qquad s b_u\gt 2\varepsilon,\qquad t b_u\gt 2\varepsilon .
```

At $`0\le n\lt u`$ we have $`|b_n-c_n|\le\varepsilon`$. The respective positive terms $`s b_u,t b_u`$ force target one in rows $`2u,u+v`$. If either low-index input from the unit at $`w`$ exceeded $`\varepsilon`$, it would be at least $`1-\varepsilon`$, giving row sum above $`1+\varepsilon`$. Therefore $`b_{2u-w},b_{u+v-w}\le\varepsilon`$.

Now take $`I=c_{2u-v}`$. Then $`|b_{2u-v}-I|\le\varepsilon`$, while $`b_v\le1-t+\varepsilon`$. Rows $`2u,u+v`$ yield

```math
\begin{aligned}
 L-tI-(2+s+t)\varepsilon&\le b_{2u}\le L-tI+(1+s+t)\varepsilon,
 \\ b_{u+v}&\ge 1-t(1-s)-s(1-t)-(2+s+t)\varepsilon .
\end{aligned}
```

Combining these estimates with $`1+\varepsilon\ge t b_{2u}+s b_{u+v}`$ gives

```math
(1+s+t)^2\varepsilon\ge tM-L-t^2I .
```

For $`I=0`$ use this bound. For $`I=1`$ use the upper bound on the nonnegative $`b_{2u}`$. The two alternatives give (4). ∎

For example throughout $`2/3\le s\le7/10,\ 8/9\le t\le1`$, one has $`L\le79/100,\ M\ge1,\ 1+s+t\lt 3`$. The right side of (4) is at least $`89/8100\gt 1/100`$. This rectangle contains pairs of strictly fractional algebraic integers generating a field with nonreal embeddings. Take for $`s`$ the real root of $`X^3+X-1`$ and put $`t=2s-s^2`$. The cubic is strictly increasing and irreducible by the rational root test. Evaluation at the interval endpoints gives $`2/3\lt s\lt 7/10`$ and hence $`8/9\lt t\lt 1`$.

## Two columns of forced coefficients

Keep $`t=1`$ and the exact product assumption. For each $`j\ge1`$,

```math
\begin{aligned}
ju\lt 2v\ &\Longrightarrow\
 b_{ju-v}=b_{ju-w}=0,\qquad b_{ju}=\sum_{i=0}^j(-s)^i\gt 0,
\\ ju\lt \min(2v,w)\ &\Longrightarrow\
 b_{v+ju-w}=0,\qquad b_{v+ju}=\sum_{i=1}^j i(-1)^{i-1}s^i\gt 0 .
\end{aligned}
```

For the first column start at $`b_0=1`$. For each $`e=v,w`$, the index $`ju-e`$ is below $`v`$. When nonnegative, its row has only one possible predecessor, namely the fractional input $`s b_{(j-1)u-e}`$, which vanished at the preceding step. Thus $`b_{ju-e}`$ is binary. Row $`ju`$ already receives $`s b_{(j-1)u}\gt 0`$, forcing both unit inputs to vanish. This gives $`b_{ju}=1-s b_{(j-1)u}\gt 0`$ and proves the first formula. For the second column start at $`b_v=0`$. The index $`h=v+ju-w`$ is below $`v`$ and its fractional predecessor again vanished at the previous step. When $`h\ge0`$, $`b_h`$ is binary. Row $`v+ju`$ receives $`b_{ju}\gt 0`$, forcing $`b_h=0`$. Now $`Q_j=b_{v+ju}`$ satisfies $`Q_j=1-b_{ju}-sQ_{j-1}`$, giving the displayed formula. The alternating sum is positive since $`i s^i`$ strictly decreases for $`i\ge1`$ and $`s\lt 1/2`$.

In particular, for every $`j\ge1`$ with $`ju\lt 2v`$, neither of the spans

```math
w=v+ju,\qquad w=2v+ju
```

can occur. Row $`w`$ would receive the positive term $`b_{ju}`$ or $`b_{v+ju}`$, respectively, in addition to $`b_0=1`$. The number of steps $`j`$ is unrestricted.

**Iteration over further rows.** For positive integers $`h,j`$ with $`2hs\le1,\ j\ge h,\ ju\lt 2v`$, one has

**Equation (5)**

```math
w\notin\{\,2hv+ju,\ (2h+1)v+ju\,\}.
```

The case $`h=1`$ applies to every admissible fractional weight. More generally if $`0\le a\lt u`$ and $`c_a=1`$, both forbidden spans can be increased by $`a`$ when $`a+ju\lt 2v`$.

Set $`T_{i,j}=b_{a+iv+ju}`$ to include the translated assertion. Here $`b_a=1`$, and the unit contribution at $`a+v`$ forces $`b_{a+v}=b_{a+v-w}=0`$. The first two columns follow by the induction above, using the low indices $`a+ju-e\lt v`$ and $`a+v+ju-w\lt v`$. In particular $`T_{1,j}\in(0,s]`$ when $`j\ge1,\ a+ju\lt 2v`$ and the row lies below $`w`$.

Within this range we show for $`1\le m\le h`$ and $`j\ge m`$ that

**Equation (6)**

```math
0\lt T_{2m-1,j}\le m s,\qquad
             T_{2m,j}\ge1-(m+1)s\gt 0 .
```

Each assertion is used only for its own index $`a+iv+ju\lt w`$. For $`m=1`$, the positive $`T_{1,j}`$ forces the following row to sum to one. Hence $`T_{2,j}=1-T_{1,j}-sT_{2,j-1}\ge1-2s\gt 0`$. For $`m\ge2`$ and $`j\ge m-1`$, we already know $`T_{2m-2,j}\ge1-ms\gt 0`$. The next row sums to one and gives $`T_{2m-1,j}\le ms`$. When $`j\ge m`$ the positive $`T_{2m-3,j}`$ also forces row $`2m-2`$ to sum to one. Subtracting the two row equations gives

```math
T_{2m-1,j}=T_{2m-3,j}
              +s(T_{2m-2,j-1}-T_{2m-1,j-1})\gt 0 .
```

The difference in parentheses is at least $`1-2ms\ge0`$. One more row and $`T_{2m,j-1}\le1`$ give the even-row bound in (6). It is strictly positive because $`s\lt 1/2`$ and $`2ms\le1`$. Now $`w=a+2hv+ju`$ or $`w=a+(2h+1)v+ju`$ would make the odd or even row of (6) give $`b_{w-v}\gt 0`$, respectively. That contradicts the unit contribution at $`w`$. ∎

The weight restriction is simultaneous in all three exponents. For $`s=t\in(0,1)`$ one has $`t\lt L`$, so (4) gives no positive bound on that diagonal. General four-point fairness remains open.
