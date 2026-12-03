# Reduction to index two in the second layer

**English** · [简体中文](four-point-second-layer-endpoint.zh-CN.md)

Let $`u,v,j`$ be positive integers, $`ju\lt v`$ and $`w=2v+ju`$. Suppose $`P=1+sx^u+tx^v+x^w`$, $`0\lt s\lt 1`$, $`0\lt t\le1`$. If $`B`$ is a finite nonnegative polynomial with $`B(0)=1`$ and $`PB`$ has only coefficients zero and one, then $`j=2`$. The [two-endpoint proof](four-point-second-layer-fairness.md) excludes that last index as well.

Write $`b_n=[x^n]B`$, extended by zero at negative indices. Normalization and binarity give $`0\le b_n\le1`$ and $`b_w=b_{w-u}=b_{w-v}=0`$. Put

```math
A_m=b_{mu},\qquad Q_m=b_{v+mu},\qquad
 L=1-s+s^2,\quad M=1-2s+3s^2 .
```

We use two bounds valid when $`v\gt 2u`$:

**Equation (1)**

```math
2s-1\le t\le L/M,\qquad s\lt 22/27.
```

For clarity, the prefix in the present shape gives $`b_u=1-s,\ b_{2u}=L,\ b_v\le1-t,\ b_{u+v}=1-t(1-s)-s b_v`$. Here $`w\gt u+v`$. Keeping $`t b_{2u}+s b_{u+v}`$ in row $`2u+v`$ gives $`tM\le L`$. In the other direction $`b_{w+u}=s-t b_{w+u-v}\ge s-t`$, and $`1\ge L+s b_{w+u}`$ gives $`2s-1\le t`$. Together these imply $`6s^3-8s^2+5s-2\le0`$. The cubic is strictly increasing and at $`22/27`$ equals $`56/6561\gt 0`$.

## Odd indices and two bounds for the even ones

Let $`p_0=1,\ p_m=1-s p_{m-1}`$. For $`0\le m\le j`$ the inequality $`mu\lt v`$ and nonnegativity force

```math
A_m=p_m=\frac{1-(-s)^{m+1}}{1+s}\gt 0 .
```

Rows $`v+mu`$ lie below $`w`$ and receive $`t p_m\gt 0`$. Thus $`Q_0\le1-t`$, and $`Q_m=1-sQ_{m-1}-t p_m`$ for $`m\ge1`$. Solving gives

**Equation (2)**

```math
Q_m=\ell+(-s)^m(Q_0-\ell-mc),\qquad
 \ell=\frac{1+s-t}{(1+s)^2},\quad c=\frac{ts}{1+s}.
```

Every odd $`m\le j`$ gives $`Q_m\gt 0`$. Indeed the upper bound $`Q_0\le1-t`$ in (2) gives a lower bound affine in $`t`$. At $`t=0`$ it is $`(1-s^{m+1})/(1+s)\gt 0`$. At $`t=1`$ it is $`\ell(1+s^m)+s^m m c\gt 0`$. Since $`Q_j=b_{w-v}=0`$, the index $`j`$ is even, and $`v\gt 2u`$.

Now (2) gives $`Q_0=\ell(1-s^{-j})+jc`$. Substituting in $`Q_{j-2}\ge0`$ and using $`Q_0\le1-t`$ yield, respectively,

**Equation (3)**

```math
\frac{1-s^2}{1-s+2s^{j+1}}\le t\le
 \frac{(1+s)(1+s^{j+1})}{1+(j+2)s^{j+1}+(j+1)s^{j+2}}.
```

For the first inequality, $`Q_{j-2}=\ell(1-s^{-2})+2c s^{j-2}`$. All denominators in (3) are positive. Combining its lower bound with $`t\le L/M`$ and using $`(1+s)M-L=3s^3`$ gives

**Equation (4)**

```math
2L s^{j-2}\ge3(1-s).
```

When $`j\ge8`$ and $`s\le1/2`$, the left side is at most $`2/64`$. For $`1/2\lt s\lt 22/27`$, the function $`L(s)`$ increases, and $`2L(22/27)(22/27)^6\lt 3(1-22/27)`$. Thus all even $`j\ge8`$ are excluded.

## The case $`j=6`$

Compare the two sides of (3). After removing the positive factor $`s^7(1+s)^3`$ the necessary inequality is

```math
R(s)=2s^5-4s^4+6s^3-8s^2+10s-5\ge0 .
```

Its derivative is $`2s^2(5s^2-8s+4)+(10s^2-16s+10)\gt 0`$, and $`R(4/5)=-97/3125`$. Consequently $`s\gt 4/5`$. But $`2s-1`$ times the denominator of the upper bound in (3) minus its numerator is

```math
s^7(14s^2+8s-9)+s-2 .
```

This expression increases on $`[4/5,1]`$ and at the left endpoint is $`261306/1953125\gt 0`$. Thus the upper bound in (3) is smaller than $`2s-1`$, contrary to (1).

## The case $`j=4`$

From (4) we get $`s\gt 18/25`$. Indeed $`s^2L`$ is increasing for positive $`s`$ and (4) fails at $`18/25`$. Also $`s\lt 79/100`$, by the lower bound in (1) and the upper one in (3). To check the comparison for $`s\ge79/100`$, subtract

```math
(2s-1)(1+6s^5+5s^6)-(1+s)(1+s^5)
                         =s-2+s^5(10s^2+6s-7).
```

The right side increases on this interval and is positive at $`79/100`$. Furthermore $`sM-L=3s^3-3s^2+2s-1`$ is strictly increasing and already positive at $`18/25`$, so $`t\lt s`$.

We also need $`t\gt p_5=(1-s^6)/(1+s)`$. The function $`p_5`$ strictly decreases. For $`s\ge3/4`$ we have $`t\ge2s-1\ge1/2\gt p_5(3/4)`$. For $`18/25\lt s\lt 3/4`$, the lower bound in (3) gives

```math
t\ge\frac{1-(3/4)^2}{1-18/25+2(3/4)^5}\gt p_5(18/25).
```

In row $`5u`$, the input $`b_{5u-v}`$ is binary since its index is below $`u`$. This row receives $`s p_4\gt 0`$, hence $`b_{5u}=p_5-t b_{5u-v}`$. Nonnegativity and $`t\gt p_5`$ force $`b_{5u}=p_5`$.

Set $`X_k=b_{w-v+ku}`$. Substitute $`b_{w+u}=s-tX_1`$ into row $`w+2u`$, retaining $`tX_2`$. It follows that

**Equation (5)**

```math
t(sX_1-X_2)\ge s(2s-1)\gt 0.
```

Thus $`X_1\gt 0`$. Since $`Q_4=0`$ and $`w-v+u\lt w`$, its equation gives $`X_1=1-t b_{5u}`$. The next row, still below $`w`$, receives $`sX_1\gt 0`$, so $`X_2=1-sX_1-t b_{6u}`$. Using $`b_{6u}\le1-s b_{5u}`$ in (5) yields

```math
t^2(1-3s p_5)\ge(s-t)(2s-1)\gt 0 .
```

However $`2s-1-3s^7`$ is concave and positive at both $`18/25`$ and $`79/100`$. Therefore $`3s p_5\gt 1`$ throughout this interval, a contradiction. The equations allowed both $`5u`$ and $`6u`$ to cross $`v`$.
