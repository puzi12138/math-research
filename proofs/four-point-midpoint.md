# Uniform convolution for a four-point support with a midpoint

**English** · [简体中文](four-point-midpoint.zh-CN.md)

> The full midpoint theorem covers every $0<r<m$ and any finite support for $Y$. [Full proof and integer certificates](four-point-midpoint-all.md)

**Theorem.** Let $X$ and $Y$ be independent, finitely supported integer-valued random variables. Suppose $X+Y$ is uniform on its support and

```math
\mathop{\mathrm{supp}}\nolimits X=\{0,r,m,2m\},\qquad 0\lt r\lt m.
```

Put $g=\gcd(r,m)$, $d=r/g$, and $M=m/g$. If

**(1)**

$$
d\le5\qquad\text{or}\qquad M>12\lfloor d/3\rfloor,
$$

then $X$ and $Y$ are each uniform on their own supports. This includes $`\{0,3,7,14\}`$ and its positive integer dilates, and every support of the displayed form with $m\ge4r$. For $m>4r$ the second condition applies. At $m=4r$ one has $d=1$.

## 1. Normalization and residue classes

Translate $Y$ so that its minimum is zero. Divide each probability generating polynomial by its constant coefficient, and call the resulting factors $A,B$. The minimum of $X+Y$ has a unique representation. Independence and uniformity of $X+Y$ therefore make every coefficient of $C=AB$ either $0$ or $1$. Both factors have constant coefficient $1$. Their coefficients are nonnegative and at most $1$, since each contributes to a coefficient of $C$ through multiplication by the other factor's constant term. The leading coefficients multiply to $1$, so both are $1$.

Write $A=1+ax^r+bx^m+x^{2m}$ with $0<a,b\le1$. Reverse the coefficients of both factors and of the product, using their respective degrees. The reversed factors still have constant and leading coefficients $1$. In degree $2m$, the product of the leading term of $`A^*`$ and the constant term of $`B^*`$ already contributes $1$. Since $`A^*`$ has a positive coefficient $`b`$ at $`m`$, this forces $`[x^m]B^*=0`$. The reversed product's coefficient at degree $m$ is then $b$, since the term with coefficient $a$ has degree $2m-r>m$. Thus $b=1$.

The exponents of $A$ are multiples of $g$. Splitting $B$ by its exponents modulo $g$ splits $AB$ into the corresponding residue classes, each with coefficients in $`\{0,1\}`$. Restrict to the class containing the constant term and divide the exponents there by $g$. In these reduced coordinates write

```math
A=1+ax^d+x^M+x^{2M},\qquad
B=\sum_n b_n x^n,\qquad C=\sum_n c_n x^n,
\qquad 0\lt d\lt M,\quad \gcd(d,M)=1 .
```

It suffices to show $a=1$. Then the original factor $A$ has integer coefficients and constant coefficient $1$. Equating coefficients from low to high in the original product makes the original $B$ integral as well. Since its coefficients lie in $[0,1]$, both original probability distributions are uniform on their supports.

Suppose instead that $0<a<1$. Extend $b_n,c_n$ by zero outside their supports. The coefficient recurrence is

**(2)**

$$
c_n=b_n+a b_{n-d}+b_{n-M}+b_{n-2M}.
$$

Let $e_j$ be the least exponent in the support of $B$ congruent to $jd$ modulo $M$, when it exists. One has $e_0=0$. If $e_j$ exists, then $c_{e_j+d}=1$ and its contribution $a b_{e_j}$ is strictly between $0$ and $1$. At least one of the other three terms in (2) is positive, so $e_{j+1}$ exists and is at most $e_j+d$. All classes occur because $\gcd(d,M)=1$. Extend $e_j$ periodically with period $M$. Then

**(3)**

$$
D_j=\frac{e_j+d-e_{j+1}}{M}\in\mathbb Z_{\ge0},
\qquad \sum_{j=0}^{M-1}D_j=d .
$$

If $D_j>0$, then $e_{j+1}-d<e_j$ is below the minimum in the previous residue class. At $n=e_{j+1}$, all terms in (2) except $b_{e_{j+1}}$ vanish, so $b_{e_{j+1}}=1$. A drop of size $1$ or $2$ would place this unit contribution at degree $e_j+d$ alongside $a b_{e_j}>0$. Hence every positive $D_j$ is at least $3$. This already rules out $d=1,2$.

We also use bounds on the conjugates of $a$. The factor $A$ is monic and its roots are roots of the monic integer polynomial $C$. Its coefficients, including $a$, are algebraic integers. Because $0<a<1$, the nonzero integer norm of $a$ forces at least one conjugate $\lambda$ with $R=|\lambda|>1$. To bound every conjugate, first use (2) to see that each $b_n$ belongs to $\mathbb Q(a)$. Given an embedding $\sigma$ of this field into $\mathbb C$, let $`E=\{\sigma(b_n):n\in\mathbb Z\}`$. This is a finite set containing $0,1$. For $b_n>0$ one has $c_{n+d}=1$, so (2) gives $1-\sigma(a)\sigma(b_n)\in E+E+E$. The same holds for $b_n=0$, since $1=1+0+0$. Taking diameters in

$$
1-\sigma(a)E\ \subseteq\ E+E+E
$$

gives $`|\sigma(a)|\mathop{\mathrm{diam}}\nolimits(E)\le3\mathop{\mathrm{diam}}\nolimits(E)`$. Thus all conjugates have modulus at most $3$.

## 2. A bound on the distance between drops

Lay out the coefficients in an array by writing $b_{i,j}=b_{iM+jd}$ and $c_{i,j}=c_{iM+jd}$, for $i,j\in\mathbb Z$. In these coordinates (2) becomes

**(4)**

$$
c_{i,j}=b_{i,j}+b_{i-1,j}+b_{i-2,j}+a b_{i,j-1},
\qquad b_{i,j+M}=b_{i+d,j}.
$$

The lowest occupied row in column $j$ is $(e_j-jd)/M$. By (3) it is nonincreasing, drops a total of $d$ over a period, and has at most $\lfloor d/3\rfloor$ drops per period. Consider a block of $k$ consecutive columns at one height, beginning just after a drop. Use local coordinates $0\le j<k$ with bottom row $0$. Column $-1$ then has lowest occupied row at least $3$. The argument following (3) gives $b_{0,0}=1$. Equation (4) gives $b_{1,0}=b_{2,0}=0$, since $b_{0,0}$ contributes $1$ to both corresponding product coefficients. The coefficients $c_{i,j}$ for $i=0,1,2$ and $0\le j<k$ all equal $1$, since each is positive through the occupied bottom entry of its column.

Choose an embedding $\sigma$ with $\sigma(a)=\lambda$, where $1<R=|\lambda|\le3$. Set $x_0=R^2$ and define

$$
H(y)=1+y+y^2,\qquad F(y,z)=H(y)+\lambda z,\qquad
U(y)=(1-y)^2[H(y)^2-x_0 y^2]^2 .
$$

By the Fourier estimate proved below, $U/F$ extends continuously at the zeros of $F$ on the unit torus and has absolutely summable Fourier coefficients of total absolute sum less than $38R^3$.

Write $\Delta_{i,j}=\sigma(b_{i,j}-b_{i,j-1})$. View $F$ and $U$ as kernels with shifts indexed by the powers of $y,z$. Equation (4) gives

$$
(F*\Delta)_{i,j}=c_{i,j}-c_{i,j-1}.
$$

This array has absolute values at most $1$. The array $\Delta$ is bounded because the original factor has only finitely many coefficients. Thus convolution with the Fourier coefficients of $U/F$ is absolutely convergent, and the identity $U=(U/F)F$ gives

**(5)**

$$
|(U*\Delta)_{i,j}|<38R^3.
$$

In the selected block, column differences below row $0$ vanish. Work modulo $y^3$ and set $T_j(y)=\sum_{i=0}^2\Delta_{i,j}y^i$. The entries at the start give $T_0=1$. The first three product rows are constant through the block, so $H T_j=-\lambda T_{j-1}$ for $1\le j<k$. Since $(1-y)H(y)=1-y^3$,

$$
T_j(y)=(-\lambda)^j\left(1-jy+\binom j2 y^2\right)\pmod{y^3},
\qquad U(y)=1+2y+(3-2x_0)y^2\pmod{y^3}.
$$

Consequently

```math
(U*\Delta)_{2,j}=(-\lambda)^j
\left(\frac{(j-2)(j-3)}2-2x_0\right)\qquad(0\le j\lt k).
```

For $j\ge12$ put $A_j=(j-2)(j-3)/2\ge45$ and $b=(j-3)/2\ge9/2$. On $1\le t\le9$, the derivative of $t^b(A_j-2t)$ is positive, since $bA_j-2(b+1)t\ge27b-18>0$. At $t=R^2$, the absolute value of the displayed array entry divided by $R^3$ is therefore at least $A_j-2\ge43$, contradicting (5). Hence $k\le12$. Summing the block lengths over a period proves

**(6)**

$$
M\le12\lfloor d/3\rfloor.
$$

This excludes every putative counterexample satisfying the second condition of (1).

## 3. The reference series for one drop

For $3\le d\le5$, (3) forces exactly one drop in a period, of depth $d$. If the drop had occurred by column $j<M$, the exponent $e_j=jd-dM$ would be negative. Thus $e_j=jd$ for $0\le j<M$. The supports of $B,C$ are contained in

```math
\mathcal S=\{id+kM:i,k\in\mathbb Z_{\ge0}\}.
```

Each element of $\mathcal S$ has a unique form $iM+jd$ with $0\le j<M$ and $i\ge0$. Define the reference series

**(7)**

$$
L_d(x)=\frac{1-x^{dM}}{(1-x^d)(1-x^M)}
-\sum_{k=3}^{d-1}x^{kM}.
$$

The fraction is the indicator series of $\mathcal S$. We show that $C\le L_d$ coefficientwise and the two agree through degree $dM$.

In column $0$ of (4), the left input $b_{i,-1}=b_{i-d,M-1}$ vanishes for $i<d$. The entries $b_{i,0}$ for $0\le i<d$ are therefore integers, by induction in (4). The value $b_{0,0}=1$ forces $b_{1,0}=b_{2,0}=0$. At $(d,0)$ there is a positive left input $a b_{0,M-1}$, so $c_{d,0}=1$ and the integral entries $b_{d-2,0},b_{d-1,0}$ are both zero. Since $d\le5$, this gives $c_{i,0}=0$ for $3\le i<d$, which accounts for the subtracted terms in (7).

For $0\le j<M$ write $p_j=b_{0,j}$, $t_j=b_{1,j}$, and $v_j=b_{2,j}$. Because $p_j>0$, the product rows $0,1,2$ are all $1$. One has $p_0=1$ and $t_0=v_0=0$. For $1\le j<M$, the first two rows give

$$
p_j=1-a p_{j-1},\qquad t_j=a(p_{j-1}-t_{j-1}).
$$

In particular $t_2=a(1-2a)\ge0$. A rational algebraic integer is integral, so $a\ne1/2$ and in fact $a<1/2$. The recurrences give $p_j\ge1-a$ and $t_j\le a$, hence $t_j>0$ for $1\le j<M$. Row $3$ of the product is then also $1$ in these columns. Subtracting row $2$ from row $3$ in (4) gives

```math
b_{3,j}=p_j+a(v_{j-1}-b_{3,j-1})\ge1-2a>0,
\qquad 1\le j\lt M.
```

This forces row $4$ of the product to be $1$ in these columns. Every position $iM+jd\le dM$ in $\mathcal S$ is either in column $0$ or satisfies $i\le4$. Thus the coefficients through degree $dM$ agree with (7). The support containment and the confirmed missing terms of column $0$ also prove $C\le L_d$. Since $C$ is finite and $L_d$ has infinitely many ones, there is a first missing term, at an index $N>dM$ where $[x^N]L_d=1$ and $c_N=0$.

## 4. Bounding the first missing term

Use the conjugate $\lambda$ from Section 1 with $1<|\lambda|\le3$. The polynomial

$$
P_\lambda(x)=1+\lambda x^d+x^M+x^{2M}
$$

divides $C$, by applying the field embedding to $C=AB$. We first find a root $\xi$ of $P_\lambda$ with $0<|\xi|\le(5/6)^{1/M}$.

Set $c=5/6$ and $s=c^{1/M}$. If all roots of $P_\lambda$ had modulus greater than $s$, the polynomial $f(z)=z^{2M}P_\lambda(s/z)$ would have all roots inside the unit circle. Let $`f^*(z)=z^{2M}\overline{f(1/\bar z)}`$. On the unit circle $`|f^*|=|f|`$, so Rouché's theorem places all roots of $f-c^2 f^*$ inside as well. Its constant term cancels, and $d<M<2M-d$. Thus after dividing by $z^d$, the leading coefficient is $1-c^4$ and the constant coefficient is $-c^2\bar\lambda s^d$. Its modulus is greater than $c^3>1-c^4$, using $d<M$. The product of the root moduli of this quotient would exceed $1$, contrary to their location. This proves the small-root bound.

Write $y=\xi^M$, $z=\xi^d$, and $E_d(y)=\sum_{k=3}^{d-1}y^k$. Thus $|y|\le c$, $0<|z|<1$, and $1+y+y^2=-\lambda z$. Formula (7) gives

$$
L_d(\xi)=\frac{z(E_d(y)-\lambda)}{1-z}.
$$

For $d=3,4$, one has $|E_d(y)|\le c^3<7/8$. For $d=5$, one has $E_d(y)=y^3(1+y)$. If $|1+y|\le3/2$, then $|E_d(y)|\le(3/2)c^3<7/8$. Otherwise write $y=v e^{i\theta}$. The inequality $|1+y|>3/2$ gives $\cos\theta>(5/4-v^2)/(2v)$ and therefore

```math
\begin{aligned}
|1+y+y^2|
&\ge \mathop{\mathrm{Re}}\nolimits[e^{-i\theta}(1+y+y^2)]
=v+(1+v^2)\cos\theta
\\ &>\tfrac58(v+v^{-1})+\tfrac12 v(1-v^2)\ge 5/4.
\end{aligned}
```

Then $|\lambda|>5/4$ and $|E_d(y)|\le c^3(1+c)<(7/8)(5/4)$. In each case $|E_d(y)|<(7/8)|\lambda|$, and $|1-z|<2$ yields

$$
\frac{|L_d(\xi)|}{|z|}>\frac1{16}.
$$

If $N>84M$, then $C$ and $L_d$ agree through degree $84M$. Since $C(\xi)=0$ and their coefficient differences have absolute values at most $1$,

$$
\frac{|L_d(\xi)|}{|z|}
\le \frac{|\xi|^{84M+1-d}}{1-|\xi|}
\le 6M(5/6)^{83}
<\frac1{16}\qquad(M\le43).
$$

Here $1-|\xi|^M\ge1/6$ and $1-|\xi|^M\le M(1-|\xi|)$. For the final inequality one can use $(5/6)^4<1/2$. This contradiction gives $dM<N\le84M$ whenever $3\le d\le5$ and $M\le43$. The main theorem needs only $M\le12$ by (6).

## 5. Exact integer check

In the indeterminate $t$, compute quotient coefficients $G_i(t)\in\mathbb Z[t]$ from

$$
G_i(t)=[x^i]L_d(x)-tG_{i-d}(t)-G_{i-M}(t)-G_{i-2M}(t),
\qquad G_i=0\quad(i<0).
$$

For $i<N$, induction in (2) gives $G_i(a)=b_i$. At the first missing term, all contributions to $c_N=0$ vanish by nonnegativity. In particular,

$$
G_{N-d}(a)=G_{N-M}(a)=G_{N-2M}(a)=0.
$$

Let $D(t)\in\mathbb Z[t]$ be the monic minimal polynomial of $a$. Division of each predecessor polynomial by the monic $D$ gives an integer quotient and remainder. The remainder vanishes at $a$ and has degree below $\deg D$, so it is zero. Thus $D$ divides all three predecessors in $\mathbb Z[t]$. Since $0<a<1$, its degree is at least two. In the product for $|D(1000)|$, the root $a$ contributes a factor greater than $999$, and every other root contributes at least $997$ by the conjugate bound. Thus $|D(1000)|>996003$. If $N$ is a possible first missing term, the greatest common divisor of the three integer predecessor values at $t=1000$ must be zero or greater than $996003$.

The checker computes just these integer values. To obtain $[x^i]L_d(x)$, take the unique $0\le j<d$ with $j\equiv iM^{-1}\pmod d$. Then $i\in\mathcal S$ exactly when $i\ge jM$. The coefficient is $1$ in that case except at the deleted exponents $kM$ for $3\le k<d$. For each coprime $d,M$ with $3\le d\le5$ and $d<M\le12$, the checker tests all integers $dM<N\le84M$.

| Reduced $d$ | Indices checked | Largest predecessor gcd |
| ---: | ---: | ---: |
| 3 | 3,645 | 11 |
| 4 | 2,560 | 11,000 |
| 5 | 4,187 | 11,000 |

All 10,392 gcds are positive. Their maxima contradict the necessary divisibility, completing the proof of (1). For the particular support $`\{0,3,7,14\}`$, the reduced parameters are $d=3$, $M=7$. The reference series is $(1+x^7+x^{14})/(1-x^3)$, and the 567 indices from $22$ through $588$ have maximum gcd $9$.

## Fourier multiplier estimate

We prove the estimate used in Section 2. On the unit torus, let $H(y)=1+y+y^2$, $x_0=R^2$, $W(y)=(1-y)^2$, $Q(y)=H(y)^2-x_0 y^2$, and $U=WQ^2$. Put $F(y,z)=H(y)+\lambda z$, where $1\le|\lambda|=R\le3$. Then $K=U/F$, extended by zero at the zeros of $F$, is continuous and $\lVert\widehat K\rVert_1<38R^3$.

Write $y=e^{i\theta}$ and $b=1+2\cos\theta$, so $H=yb$ and $Q=y^2(b^2-x_0)$. On the torus the reverse triangle inequality gives $\bigl||H|-R\bigr|\le |F|$, hence $|Q|\le6|F|$. Thus $K$ extends continuously at $F=0$. Rotating $z$ allows $\lambda=R$ without changing the absolute values of its Fourier coefficients.

For fixed $y$, expand the inverse of $b+Rz/y$ as a geometric series in $z/y$ when $|b|>R$ and in $y/z$ when $|b|<R$. The coefficient of $z^s$ in $K$, after removing a factor $y^{3-s}$, is $W(y)g_s(b)$, where for $j\ge0$

```math
g_j(b)=\frac{(b^2-x_0)^2(-R)^j}{b^{j+1}}\quad(|b|>R),
\qquad
g_{-j-1}(b)=\frac{(b^2-x_0)^2(-b)^j}{R^{j+1}}\quad(|b|\lt R).
```

Each expression is zero off its stated region. The zero extensions are continuously differentiable because the numerator has a double zero at the boundary. The monomial $y^{3-s}$ only shifts the Fourier indices within the $`s`$th column. In particular, by Fubini's theorem for the continuous function $K$,

$$
\lVert\widehat K\rVert_1
=\sum_{s,p\in\mathbb Z}|\widehat{Wg_s}(p)|.
$$

The hats on the right refer to angle $\theta$, with normalized circle measure. Put $\ell_s=|s+1/2|$, $h=b^2$, and $\mathcal M(u)=(u+x_0)(u-x_0)^2/2$. For $h\ne x_0$ the three sums needed below are

**(8)**

$$
\begin{aligned}
\sum_s\ell_s g_s(b)^2
&=\mathcal M(h),\\
\sum_s\ell_s^3 g_s(b)^2
&=\tfrac14\mathcal M(h)+3h x_0(h+x_0),\\
\sum_s\ell_s|\partial_b g_s(b)|^2
&=\tfrac32(3h^2+x_0^2).
\end{aligned}
$$

To derive them, take real $v$ near $b$ in the same region, put $u=bv$, and use $\sum_{j\ge0}(j+1/2)q^j=(1+q)/(2(1-q)^2)$. Then

$$
\sum_s\ell_s g_s(b)g_s(v)
=(b^2-x_0)^2(v^2-x_0)^2 J(u),\qquad
J(u)=\frac{u+x_0}{2(u-x_0)^2}.
$$

Both geometric series and their derivatives here converge uniformly on compact subsets of their regions. Setting $v=b$ gives the first identity in (8). The operator $J\mapsto(u^2J')'$ multiplies its power $u^j$ or $u^{-j-1}$ by $j(j+1)=\ell_s^2-1/4$. Since $(u^2J')'=3x_0u(u+x_0)/(u-x_0)^4$, this gives the second identity. For the derivative sum, the identity $(b^2-x_0)(v^2-x_0)=(u-x_0)^2-x_0(b-v)^2$ rewrites the cross sum as

$$
\mathcal M(u)-x_0(u+x_0)(b-v)^2+x_0^2(b-v)^4 J(u).
$$

Its mixed derivative in $b,v$ on the diagonal $v=b$ is $\mathcal M'(h)+h\mathcal M''(h)+2x_0(h+x_0)=\tfrac32(3h^2+x_0^2)$, giving the third identity.

Use the weights $\ell_s(\ell_s^2+4+p^2)$ in Cauchy–Schwarz. The sum of their inverses is

$$
\mathcal S_0=2\sum_{j\ge0}\sum_{p\in\mathbb Z}
\frac1{\ell(\ell^2+4+p^2)},\qquad \ell=j+\tfrac12 .
$$

To bound it, on the unit interval centered at $p$ the mean of $t^2$ is $p^2+1/12$. Jensen's inequality for the inverse of the positive number $\ell^2+4-1/12+t^2$, followed by integration over all intervals, gives

$$
\begin{aligned}
\mathcal S_0
&\le 2\pi\sum_{j\ge0}\frac1{\ell\sqrt{\ell^2+4-1/12}}\\
&\le 2\pi\left[\frac{10}{19}\left(2+\frac23\right)+\frac12\right]<12 .
\end{aligned}
$$

In the second line the square root is greater than $19/10$ for $j=0,1$. For $j\ge2$ the summands are bounded by $1/(j+1/2)^2\le 1/j-1/(j+1)$. The last inequality uses $\pi<22/7$.

By Parseval's identity, the weighted square sum is

$$
\mathcal E=\sum_s\ell_s
\left\langle(\ell_s^2+4)|Wg_s|^2+
|\partial_\theta(Wg_s)|^2\right\rangle ,
$$

where angular brackets denote normalized angular mean. In the derivative term integrate the cross term by parts. Its resulting contribution cancels $|W'|^2g_s^2$ and leaves

```math
\left\langle |W|^2(b')^2(g_s'(b))^2
-\mathop{\mathrm{Re}}\nolimits(W''\overline W)g_s(b)^2\right\rangle .
```

Here $W''$ and $b'$ are angular derivatives. Direct calculation gives

```math
|W|^2=(3-b)^2,\qquad
-\mathop{\mathrm{Re}}\nolimits(W''\overline W)=2(3-b)^2-2(3-b),\qquad
(b')^2=3+2b-b^2.
```

Using (8) therefore gives

$$
\begin{aligned}
\mathcal E={}&
\tfrac{25}{4}\langle(3-b)^2\mathcal M(h)\rangle
-2\langle(3-b)\mathcal M(h)\rangle\\
&+3x_0\langle(3-b)^2h(h+x_0)\rangle
+\tfrac32\langle(3-b)^2(b')^2(3h^2+x_0^2)\rangle .
\end{aligned}
$$

The nonnegative sums and integrals can be interchanged. In the signed terms, the first identity of (8) and boundedness of the multipliers give absolute integrability. The finitely many angles where $b^2=x_0$ do not affect the integrals.

The mean $\langle b^k\rangle$ is the constant term of $(1+y+y^{-1})^k$, namely $\sum_{i=0}^{\lfloor k/2\rfloor}\binom{k}{2i}\binom{2i}{i}$. For $k=0,\ldots,8$ these values are $1,1,3,7,19,51,141,393,1107$. Substituting them gives

$$
\mathcal E=\frac{321+21x_0+66x_0^2+67x_0^3}{4}
\le \frac{475}{4}x_0^3 .
$$

Cauchy–Schwarz on finite sets of frequencies, followed by passage to the limit, now gives $\lVert\widehat K\rVert_1\le\sqrt{\mathcal S_0\mathcal E}<\sqrt{1425}R^3<38R^3$, as claimed.

## Scope and verification

The one-drop argument has a concrete obstruction at $d=6$. With $M=7$, the entries $0,6,12,18,3,9,15,0$ satisfy the minimum-exponent conditions (3), with two drops of depth $3$. The entry $3$ is outside $\langle6,7\rangle$, so those conditions alone cannot force the reference series argument in Section 3. These entries specify minima only. The theorem concerns the midpoint supports in (1), while the general four-point question allows arbitrary supports of size four.

Ghidelli's proof for the trinomial $1+ax^2+x^5$ uses the first missing product term to force earlier factor coefficients to vanish. Baravelli uses two-dimensional coefficient arrays, an expanding conjugate, and a Fourier multiplier for trinomial factors. Hare studies candidate factors computationally for the broader unfair 0–1 polynomial conjecture. The conclusions here use the midpoint to obtain the specific reference series (7) and bound its first missing term. [Ghidelli, §§1.2.1 and 2, and Lemma 4.5](https://arxiv.org/pdf/2209.09843) · [Baravelli, trinomial factors](https://hexagonmath.org/pdf/2611.00674v2) · [Hare, computational progress](https://arxiv.org/abs/2307.07363)

Run the checker from the repository root with Python's standard library. The optional extended check covers 148,992 indices with $M\le43$. The theorem uses the default range $M\le12$. [Integer checker](../code/verify_midpoint.py)

~~~text
python code/verify_midpoint.py
python code/verify_midpoint.py --extended
~~~
