# Elementary uniform-convolution theorems for four-point supports

**English** · [简体中文](four-point-initial-progression.zh-CN.md)

**Theorem.** Let $X,Y$ be independent, finitely supported integer-valued random variables, and suppose $X+Y$ is uniform on its support. Then $X,Y$ are uniform on their respective supports if the support of $X$, after translation and possibly reflection, has any of the following forms.

1. $`\{0,h,2h,kh\}`$, where $h\ge1$ and $k\ge3$ are integers.
2. $`\{0,u,v,w\}`$, where $0<u<v<w$ and either $w=2u+v$ or $w=u+2v$.
3. $`\{0,h,v,v+kh\}`$, where $h\ge1$, $k\ge2$, $v>kh$, and $kh$ divides $v$ or $v-h$.
4. $`\{0,h,v,v+3h\}`$, where $h\ge1$ and $v>3h$.

All support points are integers. The support of $Y$ can be any nonempty finite set of integers.

## Normalization

Reflect both variables if needed, then translate both minima to zero. These operations preserve uniformity of the sum and of each variable. Divide each probability generating polynomial by its constant coefficient to obtain $A,B$. The smallest sum has a unique representation, so $C=AB$ has coefficients in $`\{0,1\}`$. Both factors have constant coefficient 1. Every factor coefficient lies in $[0,1]$ because it contributes to the product through the other factor's constant term. The leading coefficients multiply to 1 and therefore both equal 1.

For a support $`\{0,u,v,w\}`$ we can thus write $A=1+sx^u+tx^v+x^w$ with $0<s,t\le1$. Write $b_n=[x^n]B$ and $c_n=[x^n]C$, taking coefficients outside the supports to be zero. The unit contribution at degree $w$ from $x^w B(0)$ forces

**(1)**

$$
b_w=b_{w-u}=b_{w-v}=0.
$$

Once $s=t=1$, coefficient comparison in ascending degree makes every coefficient of the original $B$ an integer. Its coefficients lie in $[0,1]$, so the original normalized factors both have coefficients in $`\{0,1\}`$. Thus each probability is constant on its respective support.

## 1. Three equally spaced points at one end

Here $A=1+sx^h+tx^{2h}+x^{kh}$. All four exponents are multiples of $h$. Retain the terms of $B$ and $C$ with exponents divisible by $h$ and divide those exponents by $h$. The restricted $B$ still has constant coefficient 1, the restricted $C$ is still a 0–1 polynomial, and the product identity becomes

$$
C=(1+s x+t x^2+x^k)B.
$$

For this calculation, use $b_n,c_n$ for the restricted coefficients. At degree $k$, the rescaled leading term $x^k$ contributes $1\cdot b_0=1$ and fills the product coefficient, so

**(2)**

$$
b_k=b_{k-1}=b_{k-2}=0.
$$

Suppose $t<1$. Whenever $2\le n<k$ and $b_n=b_{n-1}=0$, the coefficient equation reduces to $c_n=t b_{n-2}$. Since $0\le t b_{n-2}<1$ and $`c_n\in\{0,1\}`$, this forces $b_{n-2}=0$. Start with the consecutive zeros $b_{k-1}=b_{k-2}=0$ from (2) and apply the implication down to $n=2$. It gives $b_0=0$, contradicting $b_0=1$. Thus $t=1$.

At degree 1, the positive contribution $s$ gives $c_1=1$ and $b_1=1-s$. At degree 2, the unit contribution $t=1$ gives $c_2\ge1+s(1-s)$. As $c_2\le1$ and $s>0$, this implies $s=1$. Ascending coefficient comparison now applies to the original $B$, including every residue class modulo $h$. One example is $`\{0,2,4,14\}`$.

The same propagation gives a necessary condition when $A=1+s x^h+t x^{2h}+x^w$ and $w>2h$ is arbitrary. Use the coefficients of the original normalized $B$. If $t<1$, degree $w$ gives $b_{w-h}=b_{w-2h}=0$. For $2h\le n<w$, the conditions $b_n=b_{n-h}=0$ imply $c_n=t b_{n-2h}<1$, so $b_{n-2h}=0$. Thus $b_{w-jh}=0$ for every integer $j\ge1$ with $w-jh\ge0$. The final index is the least nonnegative residue of $w$ modulo $h$, which equals zero precisely when $h$ divides $w$.

## 2. The largest point is $2u+v$ or $u+2v$

For the general normalized factor $A=1+s x^u+t x^v+x^w$, suppose $u+v<w$ and at least one of $s,t$ is less than 1. The coefficient equations at $u$ and $v$ give $b_u=1-s$ and $b_v\le1-t$, since the respective product coefficients are positive and therefore equal 1. If $s<1$, then $b_u>0$. If $s=1$ and $t<1$, the recurrence below $v$ gives $`b_{v-u}\in\{0,1\}`$. Since $c_v=b_v+b_{v-u}+t=1$, we have $b_{v-u}=0$ and $b_v=1-t>0$.

In either case the positive sum $s b_v+t b_u$ forces $c_{u+v}=1$. Consequently

$$
b_{u+v}=1-sb_v-tb_u
\ge 1-s(1-t)-t(1-s)
=(1-s)(1-t)+st>0.
$$

If $w=2u+v$, (1) gives $b_{u+v}=b_{w-u}=0$. If $w=u+2v$, it gives $b_{u+v}=b_{w-v}=0$. Each contradicts the strict lower bound, so $s=t=1$ in both cases. Examples are $`\{0,2,7,11\}`$ and $`\{0,2,7,16\}`$, respectively.

## 3. Outer gaps with a divisibility condition

Write $q=kh$, $w=v+q$, and $A=1+s x^h+t x^v+x^w$, with $k\ge2$ and $v>q$. Suppose $s<1$. At each successive multiple $jh$ for $1\le j\le k$, the only possible terms from $A$ have degrees 0 and $h$. Starting at $b_0=1$, the contribution $s b_{(j-1)h}>0$ forces $c_{jh}=1$ and

$$
b_{jh}=1-sb_{(j-1)h}>0.
$$

At $j=k$ this contradicts $b_q=b_{w-v}=0$ from (1). Thus $s=1$ under the single gap condition $v>q$.

If $t<1$, reverse each polynomial in its own degree. Their leading coefficients are 1, so the reversed product $`C^*=A^*B^*`$ has constant coefficient 1 and

$$
A^*=1+t x^q+x^{w-h}+x^w.
$$

At degree $w-h$, its unit contribution forces $`[x^{v-h}]B^*=0`$. At degree $`w`$, the leading unit contribution forces $`[x^v]B^*=0`$. Yet the same induction from $`B^*(0)=1`$ now gives $`[x^{jq}]B^*>0`$ for every positive multiple $jq<w-h$. Both $v-h$ and $v$ lie in that range since $q>h$. If $q$ divides either one, the corresponding zero is impossible. Thus $t=1$.

Examples are $`\{0,1,5,9\}`$ with $q\mid(v-h)$ and $`\{0,1,8,12\}`$ with $q\mid v$.

## 4. An outer gap of $3h$ with no divisibility condition

Let $w=v+3h$ and $v>3h$. The first argument in Section 3 gives $s=1$. Suppose $0<t<1$. The factor $A$ is monic and divides the monic integer polynomial $C$. Its roots are therefore algebraic integers, and so are its coefficients. Since a rational algebraic integer is an integer, $t$ is irrational.

Below degree $v$, the coefficient recurrence uses only $1+x^h$, so $`b_n\in\{0,1\}`$ there. In particular $b_0=1$, $b_h=0$, and $`b_{2h}\in\{0,1\}`$. At degree $v$ the contribution $t>0$ forces $c_v=1$. It follows that $b_{v-h}=0$, since it is either 0 or 1 and a unit contribution would exceed the available coefficient. At the other end, (1) gives $b_{v+2h}=b_{w-h}=0$.

For $j=0,1,2$, the convolution at degree $v+jh<w$ gives

$$
c_{v+jh}=b_{v+jh}+b_{v+(j-1)h}+t b_{jh}.
$$

Subtract the middle equation from the sum of the other two. The two end coefficients vanish, leaving

$$
c_v-c_{v+h}+c_{v+2h}=t(b_0-b_h+b_{2h})=t(1+b_{2h}).
$$

The left side is an integer and $1+b_{2h}$ is either 1 or 2. This contradicts the irrationality of $t$, so $t=1$. For example, $`\{0,3,13,22\}`$ satisfies $v>3h$ with $q=9$, and neither 13 nor 10 is divisible by 9.

The support families above contain examples with no point halfway between the endpoints. The separate midpoint theorem covers all supports that do contain that point. [Proof for the complete midpoint family](four-point-midpoint-all.md)
