# A fixed bandwidth ratio with no sum of squares for the Toeplitz Böttcher–Wenzel form

**English** · [简体中文](laguerre-band-obstruction.zh-CN.md)

For real $n\times n$ Toeplitz matrices $X,Y$ with independent coefficients on the diagonals $-b,\ldots,b$ and zeros elsewhere, let

```math
F_{n,b}=2\bigl(\|X\|_F^2\|Y\|_F^2-\langle X,Y\rangle_F^2\bigr)-\|XY-YX\|_F^2 .
```

**Theorem.** There are explicit constants $a<1$ and $n_0$ such that, for every $n\ge n_0$ and every $\lfloor an\rfloor\le b\le n-1$, the polynomial $F_{n,b}$ is not a sum of squares of real polynomials in the diagonal coefficients. One choice is

```math
m=2^{9\,961\,474},\qquad q=2^{\,2^{100m^4}},\qquad
a=1-\frac{1}{2q^2},\qquad n_0=q^{10m}.
```

The proof transfers a known finite obstruction with $4m$ real variables to all these matrix sizes. The variables stay fixed throughout. Zhu and Nie prove that the restriction to the outermost $m$ diagonals on each side is non-SOS for this particular $m$. Their restriction can be taken at order $2m$. The construction below shows that a fixed positive fraction of the outermost diagonals can instead be set to zero as the order grows. [Zhu and Nie, Lemma 2.2 and Proposition D.1](https://arxiv.org/pdf/2610.08980v3#page=23)

Two different scalings explain the construction. Under $X\mapsto X\otimes I_s$, the squared-norm product and squared inner product acquire a factor $s^2$, whereas the squared commutator norm acquires only $s$. Instead we realize both matrices on a common finite-dimensional subspace of a Hilbert space, extending them by zero on its orthogonal complement. A classical Laguerre representation gives this realization a Hankel kernel which can be truncated and sampled. The argument for existence needs only a finite seed and closedness of the fixed-variable SOS cone. The explicit constants use a bound on the size of a separating functional. [Yafaev, *Hankel and Toeplitz operators: continuous and discrete representations*](https://arxiv.org/abs/1607.04988)

## Exact lift of the corner restriction

Fix a corner depth $m$ for which the Zhu–Nie restriction is non-SOS. Take the original matrix order to be $2m$ and index rows and columns by $0,\ldots,2m-1$. Let $x_r^+$ and $x_r^-$ be the coefficients on the diagonals $2m-1-r$ and $-(2m-1-r)$, respectively, for $0\le r<m$. These are the $2m$ coordinates of $x$. Extend each sequence by zero at indices $r\ge m$. Define the $m\times m$ matrix

$$
M(a)_{ij}=a_{i+j},\qquad 0\le i,j<m .
$$

Order the matrix coordinates as $0,1,\ldots,m-1,\ 2m-1,2m-2,\ldots,m$. The top-right entry indexed by $i$ in the first block and $j$ in the second has diagonal label $-(2m-1)+(i+j)$, and the bottom-left entry has label $(2m-1)-(i+j)$. In this order the corner-supported matrix is

$$
A(x)=
\begin{pmatrix}
0&M(x^-)\\
M(x^+)&0
\end{pmatrix}.
$$

The same permutation applies to both matrices and preserves every term of the Böttcher–Wenzel form.

For the integral realization on $L^2(0,\infty)$, use the Laguerre functions

$$
e_j(t)=e^{-t/2}L_j(t),\qquad
L_j(t)=\sum_{k=0}^j\binom{j}{k}\frac{(-t)^k}{k!}.
$$

They form an orthonormal family. Indeed, $L_j(t)=e^t(j!)^{-1}(d/dt)^j(t^je^{-t})$, so integration by parts gives $`\int_0^\infty e^{-t}L_i(t)L_j(t)\,dt=0`$ for $i<j$ and gives $1$ for $i=j$ by the leading coefficient $(-1)^j/j!$. The endpoint terms vanish since $t^je^{-t}$ has a zero of order $j$ at zero and exponential decay at infinity.

For $p>0$, the Laplace transform of $e_j$ is $(p-1/2)^j/(p+1/2)^{j+1}$. Multiplying the transforms for $e_i,e_j$ gives the transform of $e_{i+j}-e_{i+j+1}$, so

```math
\int_0^s e_i(t)e_j(s-t)\,dt=e_{i+j}(s)-e_{i+j+1}(s).
```

The identity can be verified using transform uniqueness only for $e^{-s/2}$ times polynomials, where the monomials have linearly independent transforms.

For $a=(a_0,\ldots,a_{m-1})$, define

```math
c_j=\sum_{r=j}^{m-1}a_r\quad(0\le j\lt m),\qquad
c_j=0\quad(j\ge m),\qquad
h_a(s)=\sum_{j=0}^{m-1}c_j e_j(s).
```

The Hankel integral operator $H_a$ has kernel $h_a(t+s)$. It is Hilbert–Schmidt since the squared kernel norm is $`\int_0^\infty u\,|h_a(u)|^2\,du`$. Its range lies in $`V=\mathop{\mathrm{span}}\nolimits(e_0,\ldots,e_{m-1})`$, and it vanishes on $V^\perp$. This follows by writing $h_a(t+s)$ as $e^{-(t+s)/2}$ times a polynomial of degree at most $m-1$ in $t+s$ and expanding its monomials. The convolution identity gives

```math
\langle e_i,H_a e_j\rangle
=\int_0^\infty h_a(u)\bigl(e_{i+j}(u)-e_{i+j+1}(u)\bigr)\,du
=c_{i+j}-c_{i+j+1}=a_{i+j}.
```

Thus on $V$ the matrix of $H_a$ is exactly $M(a)$. Replacing $M(x^-)$ and $M(x^+)$ in $A(x)$ by $H_{x^-}$ and $H_{x^+}$ on the direct sum of two copies of $L^2(0,\infty)$ commutes with taking products on $V\oplus V$ and adds a zero operator on its orthogonal complement. The Frobenius inner products of the original matrices agree with the Hilbert–Schmidt inner products after the lift. The commutators agree under the same identification. Hence the lifted quartic is identical to the finite non-SOS quartic, coefficient by coefficient.

## Removing the outer diagonals and returning to finite matrices

Write $f_j(u)=\sum_{k=0}^j e_k(u)$ for the profile of the $`j`$th unit depth coefficient. For an integer $q\ge2$, replace it by $g_j(u)=f_j(u)\mathbf 1_{[1/q,q]}(u)$. The squared Hilbert–Schmidt error is the integral of $u|f_j(u)|^2$ outside this interval. It tends to zero as $q\to\infty$. Since the number of profiles is fixed, all the errors can be made small at once. If $A,B,A',B'$ are Hilbert–Schmidt, then

```math
\|AB-A'B'\|_{\rm HS}\le
\|A-A'\|_{\rm HS}\|B\|_{\rm HS}
+\|A'\|_{\rm HS}\|B-B'\|_{\rm HS}.
```

Consequently every coefficient of the quartic converges, including those from the commutator.

For fixed $q$ and arbitrary $n$, put $p=\lfloor n/2\rfloor$ and $h=2q/n$. Given the original variables $x$, set $\gamma_x^\pm(u)=\sum_{j=0}^{m-1}x_j^\pm g_j(u)$. Construct an $n\times n$ Toeplitz matrix by assigning $h\gamma_x^\pm(rh)$ to diagonal $\pm(n-r)$ for $1\le r\le p$, with all other diagonals zero. Make the identical linear substitution using $y$. A nonzero coefficient must have $rh\ge1/q$, hence

$$
|n-r|\le n-\left\lceil\frac{n}{2q^2}\right\rceil
=\left\lfloor \left(1-\frac{1}{2q^2}\right)n\right\rfloor .
$$

Keep the first $p$ coordinates in their original order and reverse the last $p$. The only nonzero blocks are now the two corner blocks, with entries $h\gamma_x^\pm((i+j+1)h)$ for $0\le i,j<p$. If $i+j+1>p$, the argument exceeds $q$, so this formula also gives zero where the diagonal was omitted. For odd $n$ the middle coordinate is an extra common zero row and column.

Identify the $`i`$th coordinate with $h^{-1/2}\mathbf 1_{[ih,(i+1)h)}$ in $L^2(0,\infty)$. The matrix for a unit profile becomes the integral operator with constant kernel $g_j((i+l+1)h)$ on the cell indexed by $i,l$, and zero outside $[0,ph]^2$. The factor $h$ in the matrix entries is precisely the inner-product normalization of the two cell indicators. At almost every $(s,t)\in[0,q]^2$, the cell kernels converge to $g_j(s+t)$, since $ph\to q$ and the jump lines $s+t=1/q,q$ have area zero. The profiles are bounded on this square and vanish off it as kernels. Dominated convergence gives Hilbert–Schmidt convergence at every order tending to infinity.

Here is the closedness argument used for both limits. Any SOS of one of these quartics has summands of degree at most two because top-degree real squares cannot cancel. Each summand vanishes at $x=0$ and at $y=0$, so it is bilinear. Vanishing at $x=y$ makes it alternating. Thus it is linear in the minors $z_{ij}=x_i y_j-x_jy_i$ for $i<j$, and SOS is equivalent to a representation $z^{\mathsf T}Dz$ with $D\succeq0$. In such a representation the coefficient of $x_i^2y_j^2$ is exactly $D_{ij,ij}$. A coefficientwise convergent sequence of SOS forms has bounded diagonals in its PSD Gram matrices, and $|D_{\alpha\beta}|^2\le D_{\alpha\alpha}D_{\beta\beta}$ bounds every entry. A subsequence gives a PSD Gram matrix of the limit.

The complement of this closed cone is open. First choose one finite $q$ so that the truncated form is still non-SOS. Fix it and then take $n$ sufficiently large so the sampled form is also non-SOS. A sum of squares for the whole band would remain a sum of squares under the displayed linear substitution, contradicting this restriction. This already proves the fixed-ratio statement, including eventual non-SOS at every larger bandwidth. The remaining estimates justify the particular constants in the theorem.

## Explicit constants from a radius bound

One can use the following constants for a seed of corner depth $m\ge2$ whose Böttcher–Wenzel form has no sum of squares.

```math
q=2^{\,2^{100m^4}},\qquad
a=1-\frac{1}{2q^2},\qquad
n_0=q^{10m}.
```

In particular, Proposition D.1 of Zhu and Nie permits the specific seed $m=2^{9961474}$. The following argument gives non-SOS for bandwidth $b=\lfloor an\rfloor$ at every integer order $n\ge n_0$. [Zhu and Nie, Proposition D.1](https://arxiv.org/pdf/2610.08980v3#page=23)

### Bound on the dual certificate

Let $w=\binom{2m}{2}$ be the number of wedge coordinates, $G$ the natural Gram matrix of the finite seed, and $\mathcal A(D)=z^{\mathsf T}Dz$. The positive semidefinite Gram image under $\mathcal A$ is closed since each diagonal entry $D_{(i,j),(i,j)}$ is the coefficient of $x_i^2y_j^2$. Bounded polynomials therefore have bounded entries in their positive semidefinite Gram matrices. The polynomial is non-SOS, and any SOS of a Böttcher–Wenzel form must use alternating bilinear forms. Cone separation, followed by positive rescaling, gives $B\succeq0$ with

```math
\mathop{\mathrm{tr}}\nolimits(BG)=-1,\qquad
\mathop{\mathrm{tr}}\nolimits(BP)=0\quad\text{for all }P\in\ker\mathcal A .
```

Use the Plücker matrices with integer entries $0,\pm1$ as a basis of the kernel. For $i<j<k<l$, the corresponding matrix represents the quadric $2(z_{ij}z_{kl}-z_{ik}z_{jl}+z_{il}z_{jk})$. For completeness, the Plücker quadrics span this kernel in degree two. Group products of minors by their multiset of four indices, which substitution preserves. A repeated index leaves at most one nonzero monomial in its group. For four distinct indices there are three products and the displayed relation. The first two products are independent, as one sees at $(x,y)=(e_i+e_k,e_j+e_l)$ and $(e_i+e_j,e_k+e_l)$, where here $e_i$ denotes a coordinate vector. This gives exactly one relation per quadruple.

Write $B=LL^{\mathsf T}$ and consider the nonempty real zero set of the polynomial

```math
Q(L)=\left(1+\mathop{\mathrm{tr}}\nolimits(LL^{\mathsf T}G)\right)^2
             +\sum_P \mathop{\mathrm{tr}}\nolimits(LL^{\mathsf T}P)^2
```

in $k=w^2\le4m^4$ scalar variables. Its degree is $d=4$. The finite seed has integer shift matrices with Frobenius norms at most $\sqrt m$. Their weighted wedge term is diagonal with entries at most $2m^2$, and commutator Gram entries have absolute value at most $4m^2$. Thus $|G_{ij}|\le6m^2$. Each polynomial being squared has at most $w^3+1$ monomials and coefficients of absolute value at most $12m^2$. Its coefficient sum in absolute value is at most $108m^8$. There are at most $17m^4$ such polynomials. Every coefficient in $Q$ therefore has absolute value less than $2^{18}m^{20}$, with bit size at most $\tau=100m^2$.

Theorem 2 of Basu and Roy gives a ball centered at the origin that meets every connected component of the real zero set of $Q$. Its radius $R$ satisfies the following bound. [Basu and Roy, Theorem 2 in the final author manuscript](https://www.math.purdue.edu/~sbasu/jsc_final-06-05-10.pdf#page=4) · [*Journal of Symbolic Computation* 45 (2010), 1270–1279](https://doi.org/10.1016/j.jsc.2010.06.009)

```math
R\le\left[(2DN(2N-1)+1)\,
2^{(2N-1)(\tau'+\mathop{\mathrm{bit}}\nolimits(2N-1)+\mathop{\mathrm{bit}}\nolimits(2DN+1))}\right]^{1/2}.
```

Here $`\mathop{\mathrm{bit}}\nolimits(j)`$ is the binary bit length of $|j|$. For degree $d=4$, the parameters are

```math
\begin{aligned}
d'&=\max\{2(d+1),6\}=10,
\\ D&=k(d'-2)+2=8k+2,\qquad N=d'(d'-1)^{k-1}=10\cdot 9^{k-1},
\\ \tau_0&=2\tau+k\mathop{\mathrm{bit}}\nolimits(d+1)+\mathop{\mathrm{bit}}\nolimits(2d')
      =2\tau+3k+5,
\\ \tau_1&=D\bigl(\tau_0+4\mathop{\mathrm{bit}}\nolimits(2D+1)+\mathop{\mathrm{bit}}\nolimits(N)\bigr)
          -2\mathop{\mathrm{bit}}\nolimits(2D+1)-\mathop{\mathrm{bit}}\nolimits(N),
\\ \tau_2&=\tau_1+2(k-1)\mathop{\mathrm{bit}}\nolimits(N)+(2k-1)\mathop{\mathrm{bit}}\nolimits(k),
\\ \tau'&=N\bigl(\tau_2+\mathop{\mathrm{bit}}\nolimits(N)+2\mathop{\mathrm{bit}}\nolimits(2D+1)+1\bigr).
\end{aligned}
```

Use $D\le10k$, $N<2^{4k}$, $`\mathop{\mathrm{bit}}\nolimits(k)\le k`$, and $`\mathop{\mathrm{bit}}\nolimits(2D+1)\le21k`$. When the formulas for $\tau_1$ and $\tau_2$ are substituted into $\tau'$, the two subtracted bit terms cancel. Thus, using $\tau=100m^2$,

$$
\begin{aligned}
\frac{\tau'}{N}
&\le 2000km^2+10k(3k+5+84k+4k)+8k^2+2k^2+1\\
&\le 2000km^2+971k^2\le 23536m^8 .
\end{aligned}
$$

The bound $2DN+1\le(2D+1)N$ gives $`\mathop{\mathrm{bit}}\nolimits(2DN+1)\le25k`$. As $`\mathop{\mathrm{bit}}\nolimits(2N-1)\le4k+1`$, the two additional bit lengths sum to at most $30k\le120m^4$. Also $2DN(2N-1)+1\le5DN^2$, so half the base-two logarithm of this factor is at most $3+9k/2\le21m^4$. Combining these bounds gives

```math
\begin{aligned}
\log_2 R
&\le 21m^4+23536N^2m^8+120Nm^4
\\ &\le 23677N^2m^8
 \le 25000\,m^8\,2^{32m^4}\le2^{40m^4}.
\end{aligned}
```

The last inequality uses $25000<2^{15}$ and $15+8\log_2 m\le8m^4$ for $m\ge2$. Choose a zero $L$ in that ball. Then $B=LL^{\mathsf T}$ has the stated trace pairings and $`\sum_{i,j}|B_{ij}|\le w\|B\|_F\le wR^2`$.

### Applying the bound

The Laguerre coefficient formula for each unit depth profile $f_j$ gives

$$
|f_j(t)|\le m e^{-t/2}(1+t)^{m-1}.
$$

The squared Hilbert–Schmidt norm of its discarded kernel is $`\int t|f_j(t)|^2\,dt`$ over $t<1/q$ and $t>q$. On the low interval, use $1+t\le2$. On the upper interval, use $1+t\le2t$ and $e^t\ge t^{2m+2}/(2m+2)!$. This gives a squared norm at most

$$
\frac{m^2 2^{2m-2}}{2q^2}\bigl(1+(2m+2)!\bigr).
$$

The resulting Hilbert–Schmidt error is at most $K_m/q$ for $K_m=m2^m(2m+2)!$. On $[0,2q]$, bounds on $|f_j|$ and $|f_j'|$ are $V=m(1+2q)^{m-1}$ and $J=m^2(1+2q)^{m-1}$, respectively. Since $q\ge\max(m,3)$, both are at most $q^{2m}$. For the mesh $h=2q/n$, away from the two strips $|s+t-1/q|\le h$ and $|s+t-q|\le h$, the sampled kernel and the truncated kernel differ by at most $Jh$ in the covered cells. Within the strips the difference is bounded by $2V$ and their total area in $[0,q]^2$ is at most $4qh$. In the odd-order case the uncovered part of $[0,q]^2$ has area at most $qh$. Thus for $n\ge q^{10m}$ the squared error from sampling is at most

$$
q^2J^2h^2+17qV^2h\le 4q^{4-16m}+34q^{2-6m}\le q^{-2}.
$$

For unit coefficient operators $A_i$, the Gram entries before and after perturbation are given by

$$
G_{ij,kl}=2\bigl(\langle A_i,A_k\rangle\langle A_j,A_l\rangle
-\langle A_i,A_l\rangle\langle A_j,A_k\rangle\bigr)
-\langle[A_i,A_j],[A_k,A_l]\rangle .
$$

The total error per basis operator is at most $2K_m/q<1$, so the norms before and after perturbation are at most $m+1$. With a Hilbert–Schmidt perturbation of at most $\varepsilon$ per operator and these norm bounds, the natural Gram changes entrywise by at most $32(m+1)^3\varepsilon$. In fact each operator inner product changes by at most $2(m+1)\varepsilon$ and each commutator changes by at most $4(m+1)\varepsilon$. Applying the product estimate to the two weighted wedge terms and to the commutator pairing gives the constant $32$.

For $G_n$ the Gram after truncation and sampling, it follows that

```math
\bigl|\mathop{\mathrm{tr}}\nolimits(B(G_n-G))\bigr|
\le \frac{1024 m^6 2^m (2m+2)!\, R^2}{q}<\frac12 .
```

The last inequality follows by taking binary logarithms after multiplying the right-hand expression by $2$. The logarithm of the numerator is at most $11+7m+9m^2+2\cdot2^{40m^4}$, which is less than $\log_2 q=2^{100m^4}$. Thus $`\mathop{\mathrm{tr}}\nolimits(BG_n)<0`$. The trace pairing vanishes on every Plücker correction and is nonnegative on positive semidefinite matrices. This rules out every SOS Gram matrix for the sampled restriction. The lowest retained depth is at least $\lceil n/(2q^2)\rceil$, giving the asserted bandwidth.

## What the bound establishes

Together with the four-fifths SOS theorem, this yields

$$
\frac45\le\liminf_{n\to\infty}\frac{b_{\rm SOS}(n)}n
\le\limsup_{n\to\infty}\frac{b_{\rm SOS}(n)}n\le a<1 ,
$$

where $b_{\rm SOS}(n)$ is the largest SOS bandwidth at order $n$. For $n\ge n_0$ the upper bound follows from $b_{\rm SOS}(n)\le\lfloor an\rfloor-1$. The constant above comes from universal bounds on the dual separator and on the approximation error. The optimal upper ratio remains open. The bandwidth ratio converges under the condition on its lower limit in the [continuum bandwidth theorem](toeplitz-sos-bandwidth-limit.md). [Four-fifths theorem and natural Gram cutoff](banded-toeplitz-bw.md)

The accompanying [exact identity checks](../code/toeplitz/verify_laguerre_transfer.py) verify the finite Laguerre kernel identity and the corner indexing, including odd orders, in small dimensions using rational arithmetic. The large-order non-SOS premise is the theorem of Zhu and Nie. No numerical solution of the seed Gram problem is required.

~~~sh
python code/toeplitz/verify_laguerre_transfer.py
~~~
