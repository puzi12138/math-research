# A gap bound for fractional weights on four-point supports

**English** · [简体中文](four-point-gap-bound.zh-CN.md)

Let $X,Y$ be independent finitely supported integer-valued random variables. Suppose $X$ has support $`\{0,u,v,w\}`$ with $0<u<v<w$, and $X+Y$ is uniform on its support. Divide the probability generating polynomial of $X$ by its constant coefficient. The normalized polynomial has the form $1+s x^u+t x^v+x^w$ with $0<s,t\le1$.

**Theorem.** A fractional coefficient $t<1$ at $v$ requires $\gcd(u,v)\le 2^{80}(w-v)$. A fractional coefficient $s<1$ at $u$ requires $\gcd(w-u,w-v)\le 2^{80}u$.

**Corollary.** If $u\mid v$ and $u>2^{80}(w-v)$, both $X$ and $Y$ are uniform on their supports. This also holds when $w-v\mid w-u$ and $w-v>2^{80}u$. In each case the support of $Y$ can be any nonempty finite set of integers.

## 1. Normalize and arrange the coefficients in columns

Translate $Y$ so that its minimum is zero. Divide both probability generating polynomials by their respective constant coefficients. The representation of the minimum sum is unique. Independence and uniformity therefore give a product with coefficients in $`\{0,1\}`$. Both normalized factors have constant coefficient 1, so all their coefficients lie in $[0,1]$. Their leading coefficients are 1 because they multiply to 1. This gives the stated form for the first factor.

We prove the first inequality of the theorem under $t<1$. Reverse the coefficients of the factors and of the product, each using its own degree. The first factor becomes $1+t x^{w-v}+s x^{w-u}+x^w$. Put $d=\gcd(u,v)$ and $g=\gcd(d,w-v)$. All exponents in the first factor are multiples of $g$. Retain only the terms of the cofactor and product with exponents divisible by $g$, and then divide their exponents by $g$. This preserves the product identity on that residue class, the cofactor's constant coefficient, and all coefficient bounds.

Write $B,C$ for the reduced cofactor and product. Set $h=d/g$, $p=(w-v)/g$, $q=(v-u)/d$, and $k=v/d$. Then $1\le q<k$, $\gcd(h,p)=1$, and

```math
C=(1+t x^p+s x^{p+qh}+x^{p+kh})B.
```

The reduced first factor is monic and divides the monic integral polynomial $C$. Its roots are algebraic integers, so $s,t$ are algebraic integers as well. Ascending comparison of coefficients makes every coefficient of $B$ an element of $\mathbb Z[s,t]$. Because $0<t<1$, its nonzero integer norm gives a conjugate $\tau$ with $R=|\tau|>1$. Extend the embedding of $\mathbb Q(t)$ to $\mathbb Q(s,t)$, and let $\sigma$ be the image of $s$.

Let $S$ denote the image of the finite set of all cofactor coefficients under this embedding, with 0 included. For each positive cofactor coefficient at $n$, the original product coefficient at $n+p+qh$ is 1. Conjugating this identity gives $1-\sigma S\subseteq S+\tau S+S$. For the value 0, the same inclusion follows from $1=1+0+0$. The diameter of $S$ is positive since it contains 0 and 1. Taking diameters gives $|\sigma|\le R+2$.

At row $i$, column $j$, write $b_{i,j}=[x^{ih+jp}]B$ and $c_{i,j}=[x^{ih+jp}]C$, using zero outside the supports. Thus

```math
c_{i,j}=b_{i,j}+t b_{i,j-1}+s b_{i-q,j-1}+b_{i-k,j-1},\qquad
b_{i,j+h}=b_{i+p,j}.
```

If a column has lowest positive row $i$, the next column's product coefficient at row $i$ includes $t b_{i,j-1}\in(0,1)$ and has no contributions from lower rows of the previous column. It therefore equals 1, and the next column has a positive cofactor coefficient in row $i$. The column containing the constant term has a lowest row. Propagation to the right and the period relation show that every column has one. If $m(j)$ denotes that row, then $m(j)$ is nonincreasing and $m(j+h)=m(j)-p$.

Call a maximal consecutive block of columns at one lowest row a strip. Starting a period at a drop gives at most $p$ strips, since each drop lowers the bottom by a positive integer and the total drop is $p$. The sum of the strip widths in a period is $h$.

In a strip of width $L$ use local columns $0\le j<L$ and place the bottom at row 0. The previous column has a strictly higher bottom, so the first bottom coefficient equals 1. At every $1\le j<L$, the previous bottom contributes positively to product rows $0,q,k$, and all three product coefficients equal 1. Let $B_j(y)$ denote the conjugate cofactor column, viewed as a finite Laurent polynomial with the row as exponent, and put $F_j=B_j-B_{j-1}$. For $1\le j<L$, all negative powers of $F_j$ vanish. The bottom obeys $b_{0,j}=1-t b_{0,j-1}$, so

```math
[y^0]F_j=(-\tau)^j\qquad (1\le j\lt L).
```

## 2. Bound a Fourier multiplier independently of the exponents

On the unit three-torus with independent variables $Y,V,z$, define

```math
H_0=\tau+\sigma Y+V,\qquad G_0=1+zH_0,\qquad
\ell=|H_0|^2-1,\qquad U_0=V^4\ell^4.
```

Let $K_0=U_0/G_0$ away from zeros of $G_0$, and extend it by zero at its zeros. Since $R\ge1$ and $|\sigma|\le R+2\le3R$, we have $|H_0|\le5R$ and $|\ell|\le25R^2$. The reverse triangle inequality gives $|\ell|\le(1+|H_0|)|G_0|\le6R|G_0|$. Angular derivatives of $H_0$ of order one or two have modulus at most $3R$. Thus the first and second angular derivatives of $\ell$ have bounds $30R^2$ and $48R^2$, respectively. Angular derivatives of $G_0$ of order one or two have modulus at most $5R$. Those of $V^4$ have bounds 4 and 16.

In the quotient rule for a second angular derivative, replace $|\ell|/|G_0|$ by $6R$ as many times as the denominator power allows. Use $|\ell|\le25R^2$ for the remaining factors. For any two angular directions $a,b$, the following bounds multiply $R^7$.

| Term in the quotient rule | Bound divided by $R^7$ |
|---|---:|
| $\lvert\partial_{ab}U_0\rvert/\lvert G_0\rvert$ | $`16\cdot6\cdot25^3+4(8\cdot30+48)\cdot6\cdot25^2+12\cdot30^2\cdot6\cdot25=7\,440\,000`$ |
| $(\lvert\partial_a U_0\rvert\lvert\partial_b G_0\rvert+\lvert\partial_b U_0\rvert\lvert\partial_a G_0\rvert)/\lvert G_0\rvert^2$ | $`2\cdot5(4\cdot6^2\cdot25^2+4\cdot30\cdot6^2\cdot25)=1\,980\,000`$ |
| $\lvert U_0\rvert\lvert\partial_{ab}G_0\rvert/\lvert G_0\rvert^2$ | $`5\cdot6^2\cdot25^2=112\,500`$ |
| $2\lvert U_0\rvert\lvert\partial_a G_0\rvert\lvert\partial_b G_0\rvert/\lvert G_0\rvert^3$ | $`2\cdot5^2\cdot6^3\cdot25=270\,000`$ |

The sum is $`9\,802\,500R^7`$, and $`|K_0|\le6\cdot25^3R^7=93\,750R^7`$. The same product and quotient rules, using $|\ell|\le6R|G_0|$ in all numerator factors, bound $K_0$ and its first and second derivatives by constants times $|G_0|^3$, $|G_0|^2$, and $|G_0|$, respectively. At a zero of $G_0$, the local estimate $|G_0|=O(|\delta|)$ in the angular displacement $\delta$ therefore gives first and second derivatives of the extension equal to zero. The second derivative bound gives continuity there. Thus $K_0$ is $C^2$ on the torus.

Use normalized torus measure. By Cauchy–Schwarz and Parseval, with $\Delta$ the sum of the three second angular derivatives,

```math
\|\widehat K_0\|_1\le
\left(\sum_{m\in\mathbb Z^3}(1+|m|^2)^{-2}\right)^{1/2}\|(1-\Delta)K_0\|_2.
```

There are $24j^2+2$ lattice points with maximum coordinate modulus $j\ge1$. The sum is at most $1+24\sum_{j\ge1}j^{-2}+2\sum_{j\ge1}j^{-4}<64$, using integral bounds on the two series. Consequently

```math
\|\widehat K_0\|_1<8(93\,750+3\cdot9\,802\,500)R^7<2^{28}R^7.
```

In this absolutely convergent Fourier series, substitute $Y=y^q$, $V=y^k$. Combining coefficients whose powers become equal cannot increase their absolute sum. The corresponding numerator and denominator are $U=P(y)^4$ and $G=1+zH(y)$, where $H(y)=\tau+\sigma y^q+y^k$ and $P(y)=y^k(|H(y)|^2-1)$ on the unit circle. Writing $r=k-q$, expansion of the product gives

```math
P(y)=\tau+\sigma y^q+\tau\bar\sigma y^r+(R^2+|\sigma|^2)y^k
+\bar\tau\sigma y^{k+q}+\bar\sigma y^{k+r}+\bar\tau y^{2k}.
```

Here coincident exponents are combined, including $q=r$. In particular $P$ is a polynomial with constant coefficient $\tau$ and only the displayed powers below $k$.

For the whole conjugate difference array $F$, convolution by the finite kernel $G$ gives a difference of adjacent product columns. Its entries have modulus at most 1. The array $F$ is bounded since the original cofactor has finitely many coefficient values. The specialized Fourier kernel is absolutely summable, so its convolution with $G*F$ is well-defined and associative with this finite $G$. The identity $KG=U$ for the specialized multiplier gives

```math
|[y^i](UF_j)|<2^{28}R^7
```

for every row and column.

## 3. Bound the width of every strip

For $1\le j<L$, the constant coefficient of $UF_j$ has modulus $R^{j+4}$. If $R\ge2$, the Fourier bound excludes $j=31$, since $R^{31+4}\ge 2^{28}R^7$. Thus $L\le31$ in this case.

Suppose $1<R<2$ and $L\ge2$. Let $B_*=2^{35}$ and write

```math
g_{i,j}=[y^i]F_j/(-\tau)^j,\qquad e_{i,j}=[y^i](UF_j)/(-\tau)^j.
```

We have $g_{0,j}=1$ and $|e_{i,j}|\le B_*$ for $1\le j<L$. The product coefficients in rows $q,k$ equal 1 throughout these columns. Subtracting adjacent column equations at those rows and dividing by $(-\tau)^j$ gives, for $2\le j<L$,

```math
g_{q,j}-g_{q,j-1}=\sigma/\tau,\qquad
g_{k,j}-g_{k,j-1}=1/\tau+(\sigma/\tau)g_{r,j-1}.
```

Below exponent $q$, the only possible positive powers in $U=P^4$ are $y^{ar}$ for integers $1\le a\le4$. Thus $e_{q,j}$ is $\tau^4 g_{q,j}$ plus a fixed multiple of $g_{0,j}$ and a combination of at most four rows $g_{q-ar,j}$ with $0<q-ar<q$. If $q=r$, there are no such lower positive rows. The contribution at exponent $q$ in $U$ is included in the fixed multiple of $g_{0,j}$.

For any row $i$ with $0<i<q$, the original product equation within the strip reduces to $c_{i,j}=b_{i,j}+t b_{i,j-1}$ for $1\le j<L$. A positive $b_{i,j-1}$ makes $c_{i,j}=1$ and $b_{i,j}=1-t b_{i,j-1}>0$. A positive $c_{i,j}$ also implies $b_{i,j}>0$, since either $b_{i,j-1}>0$ or $b_{i,j}=1$. Thus $c_{i,j}$ switches at most once from 0 to 1. On every transition without a switch, the adjacent-column difference equation gives $g_{i,j}=g_{i,j-1}$.

Write $m=L-2$ for the number of transitions with $2\le j<L$. At most four transitions involve switches in any of the lower rows entering $e_{q,j}$. The remaining transitions contain a consecutive run of length at least $(m-4)/5$. On each transition of the run, $e_{q,j}-e_{q,j-1}=\tau^4\sigma/\tau$. Both endpoint values of $e_q$ have modulus at most $`B_*`$. For $`m\ge8`$, the run has length at least $`m/10`$, so $`m|\sigma/\tau|\le20B_*`$.

If $m<160B_*$, the width is already less than $2^{80}$. Otherwise $|\sigma|\le1/4$, using $R<2$. Put $J(y)=\tau+\sigma y^q+\tau\bar\sigma y^r$. After factoring out $\tau$, the remaining two nonconstant terms have coefficients with absolute sum at most $|\sigma/\tau|+|\sigma|\le1/2$. This bound still holds if $q=r$ and the terms are combined. The geometric series and $|\tau|\ge1$ give an absolute coefficient sum of at most 2 for $J^{-1}$ and at most 16 for $J^{-4}$.

As $U\equiv J^4\pmod{y^k}$, multiplication by $J^{-4}$ recovers each $g_{i,j}$ with $0\le i<k$ from the coefficients $e_{i,j}$. In particular $`|g_{i,j}|\le16B_*`$. At row $`k`$, the same multiplication gives $`g_{k,j}+4(R^2+|\sigma|^2)g_{0,j}/\tau`$. The correction has modulus less than 17 since $`1\lt R<2`$, $`|\sigma|\le1/4`$, and $`g_{0,j}=1`$. Thus $`|g_{k,j}|\le17B_*`$. Sum the row-$`k`$ difference equation across the $m$ transitions. Since $r<k$,

```math
\frac{m}{R}\le34B_*+16B_* m|\sigma/\tau|\le34B_*+320B_*^2.
```

It follows that $`L<2+68B_*+640B_*^2<2^{80}`$. The same bound includes width 1 and the case $R\ge2$. There are at most $p$ strips in a period, so $h\le2^{80}p$. In the original coordinates this is $\gcd(u,v)\le2^{80}(w-v)$.

## 4. Reflection and fairness when $u$ divides $v$

Reversing the original factor exchanges $s,t$ and changes the two inner exponents to $w-v,w-u$. Applying the proved inequality there yields the second inequality of the theorem.

Suppose $u\mid v$ and $u>2^{80}(w-v)$. The first inequality forces $t=1$. In the original product, if $s<1$, coefficient comparison forces $b_{iu}=1-s b_{(i-1)u}>0$ at each $0<iu<v$, starting from $b_0=1$. Indeed the positive contribution from the preceding multiple forces the product coefficient to be 1, and the cofactor coefficients lie in $[0,1]$. At degree $v$, the contribution $t=1$ and the positive contribution $s b_{v-u}$ would give a product coefficient greater than 1. Therefore $s=1$. With the original normalized first factor integral and its constant coefficient 1, ascending coefficient comparison makes the entire cofactor integral. Both normalized factors now have coefficients in $`\{0,1\}`$, so each distribution is uniform on its support. The reflected criterion follows by applying this argument to the reflected four points. $\square$
