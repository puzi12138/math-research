# Uniform Convolution with a Four-Point Midpoint Support

**English** · [简体中文](four-point-midpoint-all.zh-CN.md)

*A finite graph proof for arbitrary drop patterns*

[Integer verifier](../code/verify_midpoint_all.py) · [Independent check of the fixed potential](../code/crosscheck_midpoint_potential.py) · [Independent reconstruction of a potential](../code/verify_midpoint_all_independent.py) · [Earlier partial midpoint theorem and finite verifier](four-point-midpoint.md)

<a name="thm-main"></a>

**Theorem 1.**

Let $X,Y$ be independent integer-valued random variables with finite supports. Suppose $X$ has four support points and one of them is the midpoint of its smallest and largest support points. If $X+Y$ is uniform on its support, then $X$ and $Y$ are each uniform on their supports.

Translation and, if necessary, simultaneous reflection reduce the support of $X$ to $`\{0,r,m,2m\}`$ with $0<r<m$. The proof maps a counterexample to a closed walk in a finite directed graph. The total weight of the walk is positive by a periodicity identity, while a fixed potential bounds it by zero. The graph depends only on nine rows of the coefficient array. Its local inequalities are verified by integer arithmetic on thirty-nine rational intervals. The support of $Y$ can have any finite size, and the span of either support can be arbitrarily large.

## 1. From probabilities to periodic drops

Translate $Y$ so that its minimum is zero. Divide each probability generating polynomial by its own constant coefficient and call the results $A,B$. The minimum of the sum has a unique representation. Independence and uniformity of the sum therefore give a product $C=AB$ with all coefficients in $`\{0,1\}`$. Both factors have constant coefficient one. Nonnegativity then bounds every coefficient of either factor by one. The leading coefficients have product one, so both are one.

Write $A(x)=1+ax^r+bx^m+x^{2m}$. Reverse the coefficients of all three polynomials to obtain $`C^*=A^*B^*`$ with $`A^*=1+bx^m+ax^{2m-r}+x^{2m}`$. At degree $2m$, $`[x^{2m}]C^*\ge1+b[x^m]B^*`$, where the unit contribution comes from $`[x^{2m}]A^*=B^*(0)=1`$. Since $b>0$, we have $`[x^m]B^*=0`$. As $2m-r>m$, the coefficient of $x^m$ in $`C^*`$ is $b$, which must equal one.

Put $g=\gcd(r,m)$, $d=r/g$, and $M=m/g$. Keep the coefficients of $B,C$ whose indices are divisible by $g$, and divide those indices by $g$. Because every exponent of $A$ is divisible by $g$, the new polynomials satisfy

```math
C=P_a B,\qquad P_a(x)=1+ax^d+x^M+x^{2M},\qquad
\gcd(d,M)=1,\quad 0\lt d\lt M,\quad B(0)=1.
```

If $a=1$, coefficient comparison in ascending degree gives integral coefficients for the original $B$ as well. Thus both original factors have coefficients in $`\{0,1\}`$, as required. Assume henceforth that $0<a<1$.

For integer rows $i$ and columns $j$, set $b_{i,j}=[x^{iM+jd}]B$ and $c_{i,j}=[x^{iM+jd}]C$, with zero coefficients outside the supports. Then

<a name="eq-grid"></a>

**(1)**

```math
c_{i,j}=b_{i,j}+b_{i-1,j}+b_{i-2,j}+a b_{i,j-1},
\qquad b_{i,j+M}=b_{i+d,j}.
```

A positive $b_{i,j}$ makes $c_{i,j+1}=1$, and its contribution there is strictly between zero and one. Some coefficient of $B$ in column $j+1$ at row $i,i-1$, or $i-2$ must therefore be positive. Starting at $b_{0,0}=1$ and using the period relation, we conclude that every column has a lowest positive row $s(j)$, that $s(j+1)\le s(j)$, and that $s(j+M)=s(j)-d$. When the lowest row drops by $D>0$, the new bottom coefficient has no other contribution at its product position, so it equals one. If $D$ were one or two, this coefficient would add to the positive horizontal contribution at the old bottom row, exceeding one. Thus $D\ge3$.

The polynomial $P_a$ is monic and divides the monic integral polynomial $C$, so its roots and coefficients are algebraic integers. The nonzero integer norm of $a\in(0,1)$ implies that $a$ has a conjugate $\lambda$ with $R=|\lambda|>1$. To bound $R$, first note from coefficient comparison that every coefficient of $B$ belongs to $\mathbb{Z}[a]$. For the embedding $\sigma$ taking $a$ to $\lambda$, set $`\mathcal B=\{\sigma([x^n]B):n\in\mathbb{Z}\}`$. This is a finite set containing zero and one. For each positive coefficient of $B$, the product coefficient one at its horizontal translate gives

```math
1-\lambda\mathcal B\ \subseteq\ \mathcal B+\mathcal B+\mathcal B.
```

For an original coefficient equal to zero, this follows from $1=1+0+0$. Taking diameters yields $`R\,\mathop{\mathrm{diam}}\nolimits(\mathcal B)\le3\,\mathop{\mathrm{diam}}\nolimits(\mathcal B)`$. Hence $1<R\le3$.

<a name="sec-nine-rows"></a>

## 2. Nine rows across each drop

Let $H(y)=1+y+y^2$. Call a maximal sequence of consecutive columns with the same lowest positive row a strip. Translate row and column coordinates so that the current strip is $0\le j<w$ with bottom row $i=0$. Use the same coordinates in the first column $j=w$ of the next strip.

Let $D$ be the drop at the start of the current strip. The lowest $D$ rows of column zero receive no horizontal input. Record their $B$ coefficients as the polynomial $E(y)$. Recurrence [(1)](#eq-grid) from the bottom shows that the coefficients of $E$ are integers, hence zero or one. Its constant coefficient is one. Two unit coefficients at distance one or two would give a coefficient at least two in $HE$, so their indices differ by at least three. At row $D$, the positive horizontal input from the old bottom forces $b_{D-1,0}=b_{D-2,0}=0$. Indeed, either of these coefficients would otherwise add one. Thus $\deg E\le D-3$.

### Forced unit coefficients of the product

Rows $-2,-1$ of $B$ vanish for $1\le j\le w$. For $j<w$ this follows from the chosen bottom row. For $j=w$ it follows from the two zero positions at the end of the next strip's exposed word. Denote the $B$ coefficients in rows $0,\ldots,6$ by $p_j,q_j,t_j,s_j,u_j,v_j,f_j$, respectively. In column zero, $(p_0,q_0,t_0)=(1,0,0)$. The positive horizontal input gives $p_j=1-ap_{j-1}>0$ for $1\le j\le w$, and $p_j$ forces the product coefficients in rows $1,2$ to be one. Subtracting the adjacent equations gives

```math
q_j=a(p_{j-1}-q_{j-1}),\qquad t_j=a(q_{j-1}-t_{j-1}).
```

Some strip has width at least four. Otherwise the sum of the strip widths in one period is at most three times the number of drops, hence at most the sum of the depths. The width sum is $M$ and the depth sum is $d<M$. In a strip of width at least four, the recurrence gives $t_3=a^2(1-3a)\ge0$, so $a\le1/3$. Since $1/3$ is a rational noninteger, algebraic integrality gives $a<1/3$.

For every strip and $1\le j\le w$ we now have $p_j\ge1-a$ and $a(1-2a)\le q_j\le a$. Thus $q_j>0$ forces the product coefficient in row three to be one. Subtracting rows two and three gives

```math
s_j=p_j+a(t_{j-1}-s_{j-1})\ge1-2a>0.
```

In turn $s_j$ forces the product coefficients in rows four and five to be one. The next adjacent subtractions give

```math
u_j=q_j+a(s_{j-1}-u_{j-1}),\qquad
v_j=t_j+a(u_{j-1}-v_{j-1}).
```

For $j\ge2$, the coefficient bound on the product gives $s_{j-1}+u_{j-1}\le1$, so $u_j\ge a(1-2a)+a\bigl(2(1-2a)-1\bigr)=2a(1-3a)>0$. If $u_1=0$, the formula $u_1=a(1+s_0-u_0)$ forces $s_0=0$ and $u_0=1$. Then $u_0+v_0\le1$ gives $v_0=0$, and $v_1=a>0$. Thus the product coefficient in row six is one in every column $1\le j\le w$. The final subtraction gives

```math
f_j=s_j+a(v_{j-1}-f_{j-1})\ge1-3a>0,
```

forcing the product coefficients in rows seven and eight to be one.

In column zero the product coefficients in rows $0,\ldots,D-1$ are those of $HE$. Rows $D,\ldots,D+8$ have product coefficient one because they are rows $0,\ldots,8$ at the final step of the preceding strip, expressed in its own row coordinates.

### The filtered difference bound

Apply the embedding $\sigma(a)=\lambda$ to the coefficient array of $B$. In the current coordinates, write its columns as Laurent polynomials $B_j(y)$ and the product columns as $C_j(y)$. Set $p=-\lambda$, $T=p/H$, $F_j=B_j-B_{j-1}$, and

```math
U(y)=(1-y)^2(H(y)^2-R^2y^2)^2.
```

Then $HF_j=pF_{j-1}+C_j-C_{j-1}$. Equivalently, the two-variable multiplier $G=H(y)+\lambda z$, with $z$ denoting a shift of one column, takes the bounded difference array $\mathcal D$ of $B$ to the difference array $`G*\mathcal D`$ of $C$. Its entries have absolute value at most one. By Lemma [1](#lem-fourier), the Fourier coefficient sequence $\widehat K$ of $K=U/G$ belongs to $\ell^1$ and $`\|\widehat K\|_1<38R^3`$. Since $G$ has finite support as a kernel and $\mathcal D$ is bounded, the convolutions can be associated as

```math
U*\mathcal D=(\widehat K*G)*\mathcal D=\widehat K*(G*\mathcal D).
```

Thus

<a name="eq-filter"></a>

**(2)**

```math
\bigl|[y^i]UF_j\bigr|<38R^3
\qquad\text{for every row and column}.
```

### Transfer between strips

Write $[D]=1+y+\cdots+y^{D-1}$ and $K_D=[D]-HE$. In column zero $F_0$ has no negative powers. Define

```math
W=F_0+p^{-1}K_D\pmod{y^9}.
```

The nonnegative part of $C_1-C_0$ is $K_D$ modulo $y^9$. For $2\le j\le w$, the corresponding first nine coefficients of $C_j-C_{j-1}$ vanish. Comparing coefficients in the difference recurrence gives

<a name="eq-transfer"></a>

**(3)**

```math
F_0=W-p^{-1}K_D,\qquad (F_j)_{\ge0}=T^jW \quad (1\le j\le w)
\qquad \pmod{y^9}.
```

At $j=w$, the coefficients of $y^{-1},y^{-2}$ in $F_w$ vanish. Since $H$ has degree two, deleting all negative powers of $F_w$ does not change the nonnegative coefficients of $HF_w$. For the higher-degree multiplier $U$, a correction is needed at this last step. If $D_+,E_+$ are the depth and exposed word of the next strip, the negative part of $F_w$ is $y^{-D_+}E_+$. Its coefficients are zero or one and lie in rows at most $-3$. In row $i$, the correction in replacing $UF_w$ by $UT^wW$ thus has modulus at most

<a name="eq-terminal"></a>

**(4)**

```math
\epsilon_i(R)=\sum_{h\ge3}\bigl|[y^{i+h}]U\bigr|.
```

Let $v$ be the width of the preceding strip and $W_-$ its counterpart of $W$. Its final difference, in the new coordinates, consists of the exposed word and the shift of the old nonnegative difference by $D$ rows. Therefore

```math
W=E+p^{-1}K_D+y^D T^vW_-\pmod{y^9}.
```

Write $D_-,E_-$ for the preceding depth and exposed word, and $u$ for the width of the strip before that. Every strip has $W=1\bmod y^3$, since $E=1\bmod y^3$, $K_D=0\bmod y^3$, and $D\ge3$. Two shifts have combined size at least six. Substituting the transfer once thus gives the complete nine-row formula

<a name="eq-history"></a>

**(5)**

```math
W=E+p^{-1}K_D+y^D T^v(E_-+p^{-1}K_{D_-})
      +y^{D+D_-}T^{v+u}\pmod{y^9}.
```

For computation in these nine rows, record the depth as $\widehat D=\min(D,9)$. If $3\le\widehat D<9$, record all binary words $E$ with constant coefficient one, degree at most $\widehat D-3$, and unit indices separated by at least three. If $\widehat D=9$, record every such separated word of length nine with constant coefficient one, permitting units in the last two positions. This includes the first nine coefficients from every actual depth $D\ge9$. In this case $[D]\bmod y^9=[9]$ and every term shifted by $D$ vanishes modulo $y^9$. The same statements apply to $D_-$. Consequently the recorded data suffice to evaluate [(3)](#eq-transfer)–[(5)](#eq-history) even when the actual depths are unbounded.

## 3. The width of a strip is at most twelve

At an interior column $0\le j<w$, $F_j$ has no negative powers, and $F_j=p^jH^{-j}\bmod y^3$. Writing $X_0=R^2$, we have

```math
H^{-j}=1-jy+\tbinom j2 y^2\pmod{y^3},\qquad
U=1+2y+(3-2X_0)y^2\pmod{y^3}.
```

Thus $[y^2]UF_j=p^j(A_j-2X_0)$, where $A_j=(j-2)(j-3)/2$. For $j\ge12$, $A_j\ge45$ and $b=(j-3)/2\ge9/2$. The function $t^b(A_j-2t)$ increases on $[1,9]$ because the sign of its derivative is that of $bA_j-2(b+1)t\ge27b-18>0$. Taking $t=X_0$ yields

```math
|[y^2]UF_j|/R^3\ge A_j-2\ge43,
```

contrary to [(2)](#eq-filter). Applying this to $j=w-1$ gives $w\le12$.

One more column calculation excludes width twelve by hand. If $w=12$, take $j=11$. Put $W_3=[y^3]W$. Formula [(5)](#eq-history) gives $W_3=p^v$ when $D=3$, and $`W_3\in\{1,p^{-1}\}`$ when $D\ge4$. In either case $|W_3|\le R^{12}$. Rows two and three of $UF_{11}$, after division by $p^{11}$, are $36-2R^2$ and $-77+22R^2+W_3$. If $R\ge9/8$, the row-two modulus divided by $R^3$ is at least $18(9/8)^8>38$. If $1<R<9/8$, the corresponding row-three modulus is at least $77-22(9/8)^2-(9/8)^{12}>44$. Both contradict [(2)](#eq-filter). The graph below admits width twelve and thereby covers a larger set of records.

## 4. A fixed potential excludes the periodic walk

### Vertices and edges

For recorded depths $3,4,5,6,7,8,9$, the numbers of exposed words are $1,1,1,2,3,4,13$, respectively. A strip record $\tau=(\widehat D,E,w)$ combines one of these 25 possibilities with a width $1\le w\le12$, giving 300 records. A vertex $(u,\tau_-)$ records the previous strip $\tau_-$ and the width $u$ of the strip before it. If $v$ is the width in $\tau_-$, then each possible current strip $\tau$ gives a candidate edge

```math
(u,\tau_-)\longrightarrow(v,\tau),\qquad \omega=w-\widehat D .
```

There are 3,600 vertices and 1,080,000 candidate edges. Every consecutive sequence of actual strips gives a walk on these vertices. The indices and depths retained in two successive vertices are exactly the data used in [(5)](#eq-history).

### Excluding an edge on a rational interval

Fix a closed interval $I=[l,h]\subseteq[1,3]$ with rational endpoints. For a given candidate edge and all $0\le i\le8,\ 0\le j\le w$, form $[y^i]UT^jW$, using $[y^i]U(W-p^{-1}K_D)$ when $j=0$. Use [(5)](#eq-history) to expand the coefficient and combine equal powers of $p=-\lambda$. The result has the form

```math
\sum_n p^n Q_n(R^2),\qquad
0\le n\le36,\qquad Q_n\in\mathbb{Z}[X],\quad \deg Q_n\le2.
```

The highest possible power of $p$ is $j+v+u$, and the degree in $R^2$ comes from $U$. The inverse powers of $H$ are obtained from $H^{-s}=(1-y)^s(1-y^3)^{-s}$ by the binomial expansion.

Let $\ell_n,u_n$ be lower and upper bounds on $R^n|Q_n(R^2)|$ over $I$. When $j=w$, let $\bar\epsilon_i$ be an upper bound on [(4)](#eq-terminal) over $I$. For $j<w$, set $\bar\epsilon_i=0$. For each $n$, the reverse triangle inequality supplies the lower bound $\ell_n-\sum_{m\ne n}u_m-\bar\epsilon_i$ on the modulus of the actual filtered coefficient. Hence a single pair $i,j$ with

<a name="eq-exclude"></a>

**(6)**

```math
\max_n(\ell_n+u_n)-\sum_nu_n-\bar\epsilon_i>38h^3
```

excludes this edge for all $R\in I$ by [(2)](#eq-filter). This uses only moduli and holds for every phase of $\lambda$.

All the bounds in [(6)](#eq-exclude) can be computed with rationals. For $Q$ of degree at most two, the values on $[L,J]=[l^2,h^2]$ lie between the smallest and largest of its three Bernstein coefficients

```math
Q(L),\qquad Q(L)+(J-L)Q'(L)/2,\qquad Q(J).
```

Indeed, on an interval written as $X=L+(J-L)t$, $0\le t\le1$, these coefficients appear with nonnegative weights $(1-t)^2,2t(1-t),t^2$ that sum to one. Multiply the resulting signed interval by $[l^n,h^n]$ and take absolute-value bounds to obtain $\ell_n,u_n$. The same rule applied to the terms of [(4)](#eq-terminal) gives $\bar\epsilon_i$. The verifier scales all quantities by a common positive integer to compare them exactly.

### The potential table

At a vertex $(u,\tau_-)$, let $D'$ and $v$ be the recorded depth and width of its most recent strip. The table defines $\pi$ at all vertices where it is positive. The corresponding exposed words are all $E_-=1$ because $D'\le5$. The potential is one at six vertices, two at two vertices, and zero at the remaining 3,592.

| Most recent depth $D'$ | Most recent width $v$ | Earlier width $u$ | $\pi$ |
| --- | --- | --- | --- |
| 3 | 4 | 1,2,3 | 1 |
| 3 | 5 | 2,3 | 2 |
| 4 | 5 | 6,7 | 1 |
| 5 | 4 | 5 | 1 |

For example, a step with depth three and width five requires an increase of at least two. With the table above, its source must have potential zero, its destination must have potential two, and the preceding strip must have width two or three.

### Exact verification of the table

The search for the table used shorter intervals. To prove the result, the supplied [`verify_midpoint_all.py`](../code/verify_midpoint_all.py) uses the table as given and verifies each candidate edge $s\to t$. It checks that $\pi(t)\ge\pi(s)+\omega$, or excludes the edge by [(6)](#eq-exclude) on all thirty-nine consecutive closed intervals. The endpoints are the following integers divided by $256$.

```math
\begin{gathered}
256,\ 257,\ 258,\ 259,\ 260,\ 261,\ 262,\ 264,\ 266,\ 268,\ 269,\ 270,\ 271,\ 272,
\\ 273,\ 274,\ 276,\ 280,\ 284,\ 288,\ 292,\ 296,\ 300,\ 304,\ 312,\ 320,\ 328,\ 336,
\\ 344,\ 352,\ 368,\ 384,\ 416,\ 448,\ 480,\ 512,\ 576,\ 640,\ 704,\ 768 .
\end{gathered}
```

These intervals cover $[1,3]$, including the endpoints. Of the 1,080,000 candidate edges, 379,748 fail the potential inequality. When the two recorded depths sum to at least nine, the last summand of [(5)](#eq-history) drops out, so the same test applies to all values of $u$. Merging these tests leaves 38,153 distinct local computations on each interval. All passed using integer arithmetic with the Python standard library. Run `python code/verify_midpoint_all.py` to reproduce the verification. The independent implementation [`verify_midpoint_all_independent.py`](../code/verify_midpoint_all_independent.py) generates the coefficients by successive division by $H$ and bounds each quadratic by its endpoint and stationary values. It also passed, using another cover of $[1,3]$ by twenty-two closed intervals and rebuilding the potential on each.

### The periodic contradiction

For the chosen conjugate, every edge in the walk from an actual sequence of strips satisfies the potential inequality. On every finite path from $s$ to $t$, summing those inequalities gives

```math
\sum(w-D)\le \sum\omega\le \pi(t)-\pi(s)\le2.
```

After $M$ columns the strips repeat with all row indices shifted by $-d$. The widths, depths, and exposed words are invariant under this shift, so one period of strips gives a closed walk in the graph. Its total edge weight must be at most zero by telescoping the potential. But the widths sum to $M$ and the actual drop depths sum to $d$. Thus

```math
\sum\omega=\sum(w-\widehat D)\ge \sum(w-D)=M-d>0.
```

This contradiction proves Theorem [1](#thm-main).

### Scope and related work

The theorem includes $`\{0,6,7,14\}`$ and all of its positive integer dilates. Four-point supports without the midpoint property remain outside the scope of this theorem. For three points, Ghidelli proved the case $`\{0,2,5\}`$, and Dvorsky treated $1+ax^2+x^k$ for odd $k\ge341$. Baravelli's preprint states and reports a Lean formalization of the full trinomial result. The coefficient array, the expanding conjugate, and the Fourier-multiplier approach follow that work. The filter estimate and the transfer across drops used here are specific to the four-point midpoint setting. [Ghidelli](https://arxiv.org/abs/2209.09843) [Dvorsky](https://arxiv.org/abs/2608.19173) [Baravelli](https://hexagonmath.org/2611.00674v2)

Hare studied candidate factors of degree at most fifteen computationally. Hasanbegović gives structural criteria, including fairness for palindromic factor supports. [Hare](https://arxiv.org/abs/2307.07363) [Hasanbegović](https://arxiv.org/abs/2611.14596)

<a name="app-fourier"></a>

## Appendix. The Fourier coefficient bound

We use normalized Haar measure on the unit torus.

<a name="lem-fourier"></a>

**Lemma 1.**

Let $1\le R=|\lambda|\le3$, $X_0=R^2$, and

```math
\begin{aligned}
H(y)&=1+y+y^2,& Q(y)&=H(y)^2-X_0y^2,
\\ W(y)&=(1-y)^2,& U(y)&=W(y)Q(y)^2 .
\end{aligned}
```

On the two-dimensional torus, set $F(y,z)=H(y)+\lambda z$. The quotient $K=U/F$ extends continuously by zero at the zeros of $F$, and $`\|\widehat K\|_{\ell^1(\mathbb Z^2)}<38R^3`$.

**Proof.**

Write $y=e^{i\theta}$ and $b=1+2\cos\theta$. Then $H(y)=yb$ and $Q(y)=y^2(b^2-X_0)$. The reverse triangle inequality gives $\bigl||H(y)|-R\bigr|\le |F(y,z)|$. Since $|H(y)|+R\le6$, we have $|Q(y)|\le 6|F(y,z)|$. Thus $|K(y,z)|\le36|W(y)||F(y,z)|$ where $F\ne0$, which proves continuity of the extension. Rotating $z$ changes only the phases of the Fourier coefficients, so we may take $\lambda=R$.

At fixed $y$, expand $1/(b+Rz/y)$ by a geometric series. The coefficient of $z^s$ in $K(y,z)$ is $y^{3-s}W(y)g_s(b)$, where for $j\ge0$

```math
\begin{aligned}
g_j(b)&=\frac{(b^2-X_0)^2(-R)^j}{b^{j+1}}\qquad (|b|>R),
\\ g_{-j-1}(b)&=\frac{(b^2-X_0)^2(-b)^j}{R^{j+1}}\qquad (|b|\lt R).
\end{aligned}
```

Each function is zero outside its indicated range. The squared factor $(b^2-X_0)^2$ makes each zero extension $C^1$. Fubini's theorem applies because $K$ is continuous. Multiplication by $y^{3-s}$ only shifts the $y$-frequencies for a given $s$, so

```math
\|\widehat K\|_{\ell^1(\mathbb Z^2)}
=\sum_{s,k\in\mathbb Z}\bigl|\widehat{Wg_s}(k)\bigr|,
```

where $Wg_s$ is the function $\theta\mapsto W(e^{i\theta})g_s(1+2\cos\theta)$.

Put $\ell_s=|s+1/2|$, $h=b^2$, and $\mathcal M(h)=(h+X_0)(h-X_0)^2/2$. For $h\ne X_0$ we have

<a name="eq-fourier-first-moment"></a>

**(7)**

```math
\sum_s\ell_s g_s(b)^2 =\mathcal M(h),
```

<a name="eq-fourier-third-moment"></a>

**(8)**

```math
\sum_s\ell_s^3 g_s(b)^2 =\tfrac14\mathcal M(h)+3hX_0(h+X_0),
```

<a name="eq-fourier-derivative-moment"></a>

**(9)**

```math
\sum_s\ell_s \bigl|g_s'(b)\bigr|^2=\tfrac32(3h^2+X_0^2).
```

For real $v$ sufficiently close to $b$ within the same range, put $u=bv$. The identity $\sum_{j\ge0}(j+1/2)t^j=(1+t)/(2(1-t)^2)$ gives

```math
\sum_s\ell_s g_s(b)g_s(v)
  =(b^2-X_0)^2(v^2-X_0)^2 J(u),
\qquad J(u)=\frac{u+X_0}{2(u-X_0)^2}.
```

Indeed, the geometric terms in $J$ involve $u^{-j-1}$ for $|b|>R$ and $u^j$ for $|b|<R$. On compact subsets of either range the series and the derivatives used below converge absolutely and uniformly. Setting $v=b$ proves [(7)](#eq-fourier-first-moment). The operator $f\mapsto (u^2 f')'$ multiplies the term indexed by $j$ in either series for $J$ by $j(j+1)=\ell_s^2-1/4$. Since

```math
(u^2J'(u))'=\frac{3X_0u(u+X_0)}{(u-X_0)^4},
```

setting $v=b$ after this operation gives [(8)](#eq-fourier-third-moment). To prove [(9)](#eq-fourier-derivative-moment), use $(b^2-X_0)(v^2-X_0)=(u-X_0)^2-X_0(b-v)^2$ to rewrite the cross sum as

```math
\mathcal M(u)-X_0(u+X_0)(b-v)^2+X_0^2(b-v)^4J(u).
```

Its mixed derivative in $b,v$, evaluated at $v=b$, is $\mathcal M'(h)+h\mathcal M''(h)+2X_0(h+X_0)=\tfrac32(3h^2+X_0^2)$.

For Cauchy–Schwarz use the weights $\ell_s(\ell_s^2+4+k^2)$. The sum of the reciprocal weights is

```math
\mathcal S
=2\sum_{j\ge0}\sum_{k\in\mathbb Z}
      \frac{1}{\ell(\ell^2+4+k^2)},\qquad \ell=j+\tfrac12.
```

On the interval $[k-1/2,k+1/2]$, the mean of $t^2$ is $k^2+1/12$. Apply Jensen's inequality for $x\mapsto 1/x$ to $\ell^2+4-1/12+t^2$ on each interval and sum the integrals to obtain

```math
\mathcal S
\le 2\pi\sum_{j\ge0}\frac{1}{\ell\sqrt{\ell^2+4-1/12}}
\le 2\pi\left[\frac{10}{19}\left(2+\frac23\right)+\frac12\right]<12 .
```

For $j=0,1$ the square root exceeds $19/10$. For $j\ge2$ we used $1/(j+1/2)^2\le 1/j-1/(j+1)$. The last strict inequality follows from $\pi<22/7$.

Parseval's identity gives the weighted square sum

```math
\mathcal E=\sum_s\ell_s
\left\langle(\ell_s^2+4)|Wg_s|^2+
                   |\partial_\theta(Wg_s)|^2\right\rangle ,
```

where $\langle\cdot\rangle$ is the normalized mean in $\theta$. The cross term in $|\partial_\theta(Wg_s)|^2$ equals $`\mathop{\mathrm{Re}}\nolimits(W'\overline W)\partial_\theta(g_s(b)^2)`$. Integrating by parts cancels the contribution of $|W'|^2g_s(b)^2$ and gives

```math
\left\langle |\partial_\theta(Wg_s)|^2\right\rangle
 =\left\langle |W|^2(b')^2|g_s'(b)|^2
          -\mathop{\mathrm{Re}}\nolimits(W''\overline W)g_s(b)^2\right\rangle .
```

Here primes on $b,W$ denote angular derivatives and the prime on $g_s$ denotes differentiation in its scalar argument. Since $W=(1-e^{i\theta})^2$,

```math
|W|^2=(3-b)^2,\qquad
-\mathop{\mathrm{Re}}\nolimits(W''\overline W)=2(3-b)^2-2(3-b),\qquad
(b')^2=3+2b-b^2 .
```

Substituting [(7)](#eq-fourier-first-moment)–[(9)](#eq-fourier-derivative-moment) now gives

```math
\begin{aligned}
\mathcal E={}&\tfrac{25}{4}\big\langle(3-b)^2\mathcal M(h)\big\rangle
           -2\big\langle(3-b)\mathcal M(h)\big\rangle
        \\ &+3X_0\big\langle(3-b)^2h(h+X_0)\big\rangle
           +\tfrac32\big\langle(3-b)^2(b')^2(3h^2+X_0^2)\big\rangle .
\end{aligned}
```

The nonnegative terms may be summed under the integral by Tonelli's theorem. For the signed term after integration by parts, the first moment $\sum_s\ell_s g_s(b)^2=\mathcal M(h)$ and the bounded angular multiplier give absolute integrability. The finite set of angles where $h=X_0$ has measure zero.

Since $b=1+y+y^{-1}$, the mean $\langle b^k\rangle$ is the constant coefficient of $(1+y+y^{-1})^k$. It equals $\sum_{j=0}^{\lfloor k/2\rfloor}\binom{k}{2j}\binom{2j}{j}$. For $k=0,\ldots,8$ these values are $1,1,3,7,19,51,141,393,1107$. The four terms of $\mathcal E$ have the following coefficients in $X_0$.

```math
\begin{array}{c|rrrr}
& 1 & X_0 & X_0^2 & X_0^3\\ \hline
1 & 225/4 & -75/4 & -25/2 & 75/4
\\ 2 & -30 & 6 & 2 & -2
\\ 3 & 0 & 18 & 12 & 0
\\ 4 & 54 & 0 & 15 & 0
\end{array}
```

Summing gives

```math
\mathcal E=\frac{321+21X_0+66X_0^2+67X_0^3}{4}
          \le \frac{475}{4}X_0^3
\qquad (X_0\ge1).
```

Apply Cauchy–Schwarz on finite sets of frequencies and pass to the limit to get

```math
\|\widehat K\|_{\ell^1(\mathbb Z^2)}
\le\sqrt{\mathcal S\mathcal E}<\sqrt{1425}R^3<38R^3 .
```
