# Second-layer fairness for a four-point convolution

**English** · [简体中文](four-point-second-layer-fairness.zh-CN.md)

Let $`X,Y`$ be independent finitely supported integer random variables, with $`X`$ supported exactly on $`\{0,u,v,w\}`$. Normalize each factor by its coefficient at zero after translating its support to start there. Write $`s,t`$ for the resulting coefficients at $`u,v`$. For positive integers $`j,u,v`$ with $`w=2v+ju`$ and $`ju\lt v`$, if the sum is uniform on its support, then $`s=1`$ for every $`j`$. For $`1\le j\le9`$, both variables are uniform on their respective supports. For $`j\ge10`$, the remaining possible nonuniform factor has $`s=1`$ and $`0\lt t\lt 1`$. The conclusion includes translations and reflections of the support. The support of $`Y`$ and the algebraic degrees of the weights are unrestricted. [Reduction to index two](four-point-second-layer-endpoint.md) · [Eighth endpoint](four-point-second-layer-eight.md)

The two endpoints first give unconditional fairness for $`1\le j\le8`$. At $`j\ge9`$ this leaves only $`s=1`$, $`0\lt t\lt 1`$. A fourth set of coefficient equations also excludes $`j=9`$, so a counterexample in this family now requires $`j\ge10`$. [Proof for the ninth index](four-point-second-layer-nine.md)

## The endpoint $`w=2v+2u`$

**Theorem.** Let $`X,Y`$ be independent, finitely supported integer random variables. If $`X`$ has the support $`\{0,u,v,2u+2v\}`$ and $`X+Y`$ is uniform on its support, then each variable is uniform on its own support. The integers $`u,v`$, the support of $`Y`$, and the degrees of the weights are unrestricted subject to $`0\lt 2u\lt v`$. Translation and simultaneous reflection preserve the conclusion.

Translate the supports to start at zero and divide each probability polynomial by its constant coefficient. The product becomes a polynomial $`C`$ with coefficients in $`\{0,1\}`$. Both factors have coefficients in $`[0,1]`$, by positivity and their constant terms one. The product of their leading coefficients is one, so both are monic. Write

```math
P=1+sx^u+tx^v+x^w,\quad w=2v+2u,\qquad PB=C,\quad B(0)=1 .
```

Write $`b_n=[x^n]B`$, extended by zero on both sides. The weights $`s,t`$ are algebraic integers: $`P`$ is a monic factor of the monic integer polynomial $`C`$, so its coefficients are elementary symmetric functions of algebraic integers. At row $`w`$, the term $`b_0=1`$ forces $`b_w=b_{w-u}=b_{w-v}=0`$.

### Two phases determined by the two endpoint zeros

First suppose $`0\lt s,t\lt 1`$. Define

```math
p_k=\sum_{i=0}^k(-s)^i,\qquad H_k=\sum_{i=0}^k(i+1)(-s)^i,\qquad
 L=p_2,\quad M=H_2=1-2s+3s^2\gt 0 .
```

Below $`v`$, each residue class modulo $`u`$ has no contribution from the step $`v`$. Starting at its first positive coefficient, its entries are $`p_0,p_1,\ldots`$, all strictly positive: the preceding positive coefficient forces the next output digit to be one. In particular $`b_{ku}=p_k`$ when $`ku\lt v`$.

Apply this description to the class of $`v`$. If its first occupied index below $`v`$ is $`a`$, put $`m=(v-a)/u`$. If none exists, put $`m=0,a=v`$. Set $`Q_i=b_{v+iu}`$. The three rows $`i=0,1,2`$ receive the positive inputs $`t p_i`$. Consequently

**Equation (1)**

```math
Q_0=p_m-t,\qquad Q_1=p_{m+1}-tH_1,\qquad
 0=Q_2=p_{m+2}-tM.
```

In particular $`p_m\ge t`$ and $`mu\le v`$. Also
$`Q_1=1-sQ_0-t(1-s)\ge(1-s)(1-t)+st\gt 0`$.
Expanding $`Q_2=0`$ gives $`t(1-2s+2s^2)=1-s+s^2 Q_0`$. Since $`t\lt 1`$, this implies $`s\gt 1/2`$.

Put $`y=v+a=2v-mu`$. Before $`y`$, the horizontal class of $`y`$ has no positive input from step $`v`$: the potential predecessors $`a-u,a-2u,\ldots`$ all vanish. If $`b_{y-u}=0`$, set $`h=0`$. Otherwise the first occupied index in this class below $`y`$ is $`y-hu`$ and $`b_{y-u}=p_{h-1}`$. The offset $`h`$ is a nonnegative integer with no bound needed here.

In rows $`y+ku`$ for $`0\le k\lt m`$ the input from below is $`tp_k\gt 0`$. The row $`2v+u=w-u`$ receives $`tQ_1\gt 0`$ and its residual coefficient vanishes, so $`1=s b_{2v}+tQ_1`$. Hence $`b_{2v}\gt 0`$ and row $`2v`$ also has digit one. We have accounted for all rows from $`y`$ to $`2v+u`$, including $`m=0`$.

With unaltered inputs $`tp_k`$, the hypothetical residuals at these rows would be $`p_{h+k}-tH_k`$, by the recursions $`p_{i+1}=1-sp_i`$ and $`H_{k+1}=p_{k+1}-sH_k`$. At $`k=m`$ the input uses $`Q_0=p_m-t`$, adding $`t^2`$ to that residual. At $`k=m+1`$ propagation of this correction contributes $`-st^2`$, and $`Q_1=p_{m+1}-t(1-2s)`$ contributes $`t^2(1-2s)`$. Thus the second zero forces the exact identity

**Equation (2)**

```math
p_{h+m+1}=tH_{m+1}+(3s-1)t^2.
```

### Even phases

For even $`m`$, $`p_{h+m+1}\ge p_{m+1}`$: the odd-indexed partial sums increase to $`1/(1+s)`$, while every even-indexed sum exceeds that limit. Hence (2) requires

**Equation (3)**

```math
J(t)\le0,\qquad J(z)=p_{m+1}-zH_{m+1}-(3s-1)z^2.
```

**All even $`m\ge4`$.** Set $`D=1+s,\ X=s^{m+1}`$. Then $`p_m=(1+X)/D,\ p_{m+1}=(1-sX)/D,\ t=(1+s^2X)/(DM)`$, and

```math
H_{m+1}=\bigl(1-(m+3)sX-(m+2)s^2X\bigr)/D^2 .
```

If $`s\le2/3`$, the concave quadratic $`J`$ is positive at zero. At the other end of the interval $`0\le t\le p_m`$, expansion gives

```math
D^3J(p_m)=1-2s^2+
 \bigl[(m-4)(s^2+s)+(1-s)(s^2+3s+1)\bigr]X
 +\bigl[(m-1)s^2+(m+1)s+1\bigr]X^2\gt 0 .
```

Thus $`J(t)\gt 0`$. For $`s\ge2/3`$, write $`Y=3s-2`$. Substituting the exact $`t`$ yields $`D^3M^2J(t)=e_0+e_1X+e_2X^2`$, where

```math
81e_0=Y^6+14Y^5+75Y^4+212Y^3+325Y^2+174Y+9,
```

```math
e_1=(m-4)(3s^4+s^3-s^2+s)
       +s(1-s)(9s^5+15s^4+10s^3+5s^2+s+6),
```

```math
e_2=s^3\{m(3s^3+s^2-s+1)+3(s^3+s^2-s+1)\}.
```

All three coefficients are positive. This contradicts (3) throughout the even range $`m\ge4`$.

**The phase $`m=2`$.** From $`Mp_2\ge p_4`$ one gets $`3s-2+(1-2s+2s^2)s^2\ge0`$. On $`[1/2,3/5]`$ the last summand is at most $`117/625\lt 1/5`$, hence $`s\gt 3/5`$. Write $`z=2s-1\gt 1/5`$. Direct substitution into (3) gives

```math
512M^2J(t)=9z^9+37z^8+72z^7+72z^6+2z^5+122z^4+
                         128z^3+544z^2+45z-7\gt 0 .
```

**The phase $`m=0`$.** Here $`t=L/M`$. Write $`R=tH_1+(3s-1)t^2`$. If $`h\ge1`$, then $`p_{h+1}\ge p_3`$, whereas $`M^2(p_3-R)=(1-s)V\gt 0`$. With $`z=2s-1`$,

```math
64V=9z^6+30z^5+79z^4+92z^3+95z^2+6z+9 .
```

If $`h=0`$, equation (2) instead gives

```math
0=M^2(p_1-R)=(1-s)(2s-1)(3s^3-3s^2+2s-1).
```

The primitive cubic has no rational root (the only possibilities are $`\pm1,\pm1/3`$). Its monic irreducible associate has nonintegral constant coefficient, so its roots cannot be algebraic integers. This excludes $`m=0`$.

### Odd phases

For odd $`m`$, $`p_{m+2}\gt p_m`$, so (1) implies $`M\gt 1`$, or $`s\gt 2/3`$. Also $`t\lt 1/((1+s)M)\lt 3/5`$.

The two rows just beyond $`w`$ give a second restriction. Put $`X_i=b_{w-v+iu}`$. Since $`b_u=1-s\gt 0`$, row $`w+u`$ gives $`b_{w+u}=s-tX_1`$. Row $`w+2u`$ contains $`L+s b_{w+u}+tX_2\le1`$, hence

**Equation (4)**

```math
t(sX_1-X_2)\ge s(2s-1)\gt 0.
```

In particular $`t\ge2s-1`$, since $`X_1\le1`$ and $`X_2\ge0`$.

If $`v\gt 3u`$, then $`b_{3u}=p_3`$. As $`X_1\gt 0`$ and $`b_{v+2u}=0`$, the rows at $`v+3u,v+4u\lt w`$ give $`X_1=1-tp_3,\ X_2=1-sX_1-t b_{4u}`$. Also $`b_{4u}\le1-sp_3`$. Substitution in (4) gives

**Equation (5)**

```math
(s-t)(2s-1)\le A t^2,\qquad A=1-3s p_3 .
```

For $`s\ge2/3`$, $`A=(1-s)^3+s^3(3s-2)\gt 0`$. The left side of (5) minus its right side decreases in $`t`$. At $`t=3/5`$ it is already positive: writing $`Y=3s-2\in[0,1]`$, its value multiplied by $`225`$ is

```math
2+20Y+5Y^2-15Y^3-3Y^4\ge2+2Y+5Y^2\gt 0 .
```

This excludes every odd phase when $`v\gt 3u`$. If $`v\le3u`$, the only odd possibilities are $`1,3`$. For $`m=1`$, $`Mp_1-p_3=-2s(1-s)^2\lt 0`$. For $`m=3`$, $`Mp_3-p_5=s(1-s)(2s^3-2s^2+3s-2)\ge0`$. The final factor is strictly increasing and is negative at $`3/4`$, so $`s\gt 3/4`$. But $`t\le p_3=(1-s)(1+s^2)\lt 1/2\lt 2s-1`$, contradicting (4). This includes $`v=3u`$.

### Boundary weights and the conclusion

For $`s\lt 1,t=1`$, row $`v`$ forces $`b_v=b_{v-u}=0`$. Thus $`m=0`$ in the first-row calculation (1), which still holds when $`t=1`$. It gives $`M=L`$, or $`s=1/2`$, contrary to algebraic integrality. For $`s=1,t\lt 1`$, each $`b_n`$ below $`v`$ is binary by induction. In particular $`b_u=0,\ b_{2u}\in\{0,1\}`$. Rows $`v,v+u,v+2u`$ give $`b_v=1-t,\ b_{v+u}=t,\ 0=1-t-t b_{2u}`$. This would give $`t=1`$ or $`1/2`$, also impossible here. The only remaining weights are $`s=t=1`$. Now $`B=C/P`$ has integer coefficients by the constant-term recursion, and positivity bounds them by one. Both probability distributions are therefore uniform.

### Scope and an additional restriction on the single-fraction boundary

The [earlier second-layer theorem](four-point-second-layer-endpoint.md) proves that for $`w=2v+ju,\ ju\lt v,\ 0\lt s\lt 1,\ 0\lt t\le1`$, any realization would require $`j=2`$. The theorem above excludes this last possibility. Thus every nonuniform realization anywhere in that second layer would have to satisfy $`s=1,\ 0\lt t\lt 1`$.

In that remaining boundary, necessarily $`j\ge8`$. At $`j=8`$, the set of indices $`k\in[0,8]`$ with $`b_{ku}=1`$ must be exactly $`\{0,3,5,8\}`$.

To see this, first note that $`\deg_{\mathbb{Q}}t\ge3`$. Here is the short totally real argument covering degrees one and two. Set $`Q=x^w P(1/x)B`$ and write $`q_i=[x^i]Q`$. All $`q_i`$ are algebraic integers, by recursion for $`B`$. The mass identity and constant term of $`Q(x)Q(1/x)=C(x)C(1/x)`$ give $`\sum q_i^2=\sum q_i`$. In a totally real field of degree $`d`$, an algebraic integer $`q`$ satisfies $`\operatorname{Tr}((2q-1)^2)\ge d`$, by AM–GM on the squared conjugates and the nonzero integer norm of $`2q-1`$. Equality forces $`q=0`$ or $`1`$. Taking traces in the mass identity forces equality for every $`q_i`$, yet $`q_w\ge1+t b_v=1+t(1-t)\gt 1`$. Thus the real field $`\mathbb{Q}(t)`$ cannot have degree at most two.

Put $`A_k=b_{ku}`$ for $`0\le k\le j`$. These numbers are binary with $`A_0=1`$ and no adjacent ones, since $`ju\lt v`$. For $`n=w-v,w-u`$, the polynomial in a formal parameter $`T`$

```math
[x^n]\,C(x)/(1+x^u+Tx^v)
```

vanishes at $`t`$. Its degree is at most one or two, respectively, because $`w-v\lt 2v,\ w-u\lt 3v`$. Both polynomials must vanish identically. Their leading potential coefficients are respectively $`-[x^{ju}]C/(1+x^u)^2`$ and $`[x^{(j-1)u}]C/(1+x^u)^3`$. In these low degrees $`C=(1+x^u)B`$ coefficientwise. Consequently

```math
\sum_{k=0}^j(-1)^kA_k=0,\qquad
        \sum_{k=0}^j(j-k)(-1)^k A_k=0 .
```

Thus $`\sum A_k X^k`$ has a double root at $`-1`$. Its number of ones is a positive multiple of four upon evaluation at $`1`$. For $`j\le8`$ the spacing allows at most five ones, so there are precisely four. Write the even positions as $`0,e`$ and the odd positions as $`h,k`$ with $`h\lt k`$. The first moment gives $`e=h+k`$, and the spacing gives $`h\ge3,\ k\ge5`$. Hence $`j\ge8`$, with the claimed pattern at equality. This gives fairness for every $`1\le j\le7`$ and all weights. The [eighth-endpoint proof](four-point-second-layer-eight.md) excludes this unique pattern and completes the case $`j=8`$.

[Symbolic identity checks](../code/verify_second_layer_phases.py)
