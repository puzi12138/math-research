# Sums of squares for the Böttcher–Wenzel form of banded Toeplitz matrices

**English** · [简体中文](banded-toeplitz-bw.zh-CN.md)

**Theorem.** For every integer $n\ge1$ and every $0\le b\le\min(n-1,\lfloor 4n/5\rfloor)$, the polynomial

```math
F_{n,b}(x,y)=2\bigl(\|X\|_F^2\|Y\|_F^2-\langle X,Y\rangle_F^2\bigr)-\|XY-YX\|_F^2
```

is a finite sum of squares of real bilinear forms in the diagonal coefficients of $X$ and $Y$. Here $X$ and $Y$ are arbitrary real $n\times n$ Toeplitz matrices whose entries vanish when the row and column indices differ by more than $b$.

The certificate obtained by expanding the commutator directly has a sharp bandwidth ratio $`\alpha_*`$, with $`0.7871166810<\alpha_*<0.7871166811`$. Its finite cutoff is one of the two integers $`\lfloor n\alpha_*\rfloor-1`$ and $`\lfloor n\alpha_*\rfloor`$. Beyond half the matrix order, the two boundary intervals overlap and cancel on some commutator diagonals. Keeping this cancellation moves the threshold from $1-\exp(-2\pi/(3\sqrt3))$ in the comparison without overlap to $\alpha_*$. A further gain comes from redistributing selected products of minors by the Plücker identity. For every positive multiple of five, the direct Gram matrix is indefinite at $b=4n/5$ while the polynomial has a sum-of-squares representation.

László formulated the full-width Toeplitz conjecture. Zhu and Nie proved a positive result through order 50 and a negative result for all sufficiently large orders, using a subfamily supported on the outermost diagonals. We use their small-order result for $2\le n\le10$. The proof below handles the four-fifths bound from order 11 onward with a finite rational check through order 999 and a uniform estimate for $n\ge1000$. [László, §5](https://arxiv.org/abs/1207.6372) · [Zhu and Nie, §§2 and 4](https://arxiv.org/pdf/2610.08980v3)

## The finite natural Gram criterion

Let $n\ge1$ and $0\le b\le n-1$ be integers. Define the shift by $Se_k=e_{k+1}$ for $k<n$ and $Se_n=0$, and set $T_0=I$, $T_i=S^i$, and $T_{-i}=(S^\mathsf{T})^i$ for $1\le i\le b$. Write $X=\sum_a x_aT_a$ and $Y=\sum_a y_aT_a$, with $a$ ranging over $-b,\ldots,b$. Put $w_a=n-|a|$. For the order $+1,\ldots,+b,-1,\ldots,-b,0$, let $z_{ac}=x_ay_c-x_cy_a$ when $a\prec c$. The $T_a$ are orthogonal in the Frobenius inner product and $`\|T_a\|_F^2=w_a`$. Direct expansion gives

```math
F(x,y)=2\sum_{a\prec c}w_aw_c z_{ac}^2-
\left\|\sum_{a\prec c} z_{ac}[T_a,T_c]\right\|_F^2.
```

The natural Gram matrix $G_{\rm nat}$ is the symmetric coefficient matrix on the right when the $z$ are treated as independent variables. After normalizing the coordinates to $`\sqrt{2w_aw_c}\,z_{ac}`$, the wedges involving $0$ and the same-sign wedges contribute identity blocks. The remaining coordinates $z_{i,-j}$, $1\le i,j\le b$, split according to the diagonal offset $d=i-j$ of the commutator.

For $0\le d<b$, put $L=n-d$, $i=j+d$, and $m_j=\min(j,L-j)$. For $1\le k\le L$, the $(k+d,k)$ entry of $[S^{j+d},(S^\mathsf{T})^j]$ is

```math
\mathbf 1_{\{k>j\}}-\mathbf 1_{\{k\le L-j\}}
=\mathbf 1_{\{k>L-j\}}-\mathbf 1_{\{k\le j\}}.
```

Thus the first $m_j$ entries on this diagonal equal $-1$, the last $m_j$ entries equal $1$, and the other entries equal zero. This formula includes overlap of the two original indicator intervals, which cancels in the difference. The Frobenius inner product of two such commutators on the same offset is $2\min(m_j,m_k)$. Commutators on distinct offsets are orthogonal. Transposing and exchanging $i,j$ gives identical blocks for negative offsets. The normalized block for $d\ge0$ is $I-C^{(d)}$, where

$$
C^{(d)}_{jk}=
\frac{\min(j,k,n-j-d,n-k-d)}
{\sqrt{(n-j-d)(n-j)(n-k-d)(n-k)}}\qquad(1\le j,k\le b-d).
$$

Set $C=C^{(0)}$. For $i=j+d$ and $\ell=k+d$, replacing $j,k$ by $i,\ell$ increases or preserves the numerator, and the denominator is at least $(1+d/n)(n-i)(n-\ell)$. Hence the entrywise bound is

$$
0<C^{(d)}_{jk}\le \frac{C_{i\ell}}{1+d/n}.
$$

A real symmetric entrywise nonnegative matrix attains its maximum Rayleigh quotient on a nonnegative vector. By entrywise comparison and restriction to a principal submatrix, $\lambda_{\max}(C^{(d)})\le\lambda_{\max}(C)/(1+d/n)$. This proves

$$
G_{\rm nat}\succeq0\quad\Longleftrightarrow\quad
\lambda_{\max}(C)\le1,\qquad
C_{i\ell}=\frac{\min(i,\ell,n-i,n-\ell)}{(n-i)(n-\ell)}.
$$

For $b=0$, the maximum eigenvalue of the empty matrix is taken to be $0$, and $F=0$. For $b>0$ at $\lambda_{\max}(C)=1$, only the zero-offset block can be singular. For $1\le i\le \ell\le b$, the alternative formula $C_{i\ell}=(n-i)^{-1}\min(1,i/(n-\ell))$ also shows that for fixed $b>0$ the largest eigenvalue in the natural criterion decreases strictly with $n$.

### Sufficient trace bounds

Put $t_i=\min(i,n-i)$. The numerator $\min(t_i,t_j)$ is the Gram kernel of the vectors $`\bigl(\mathbf{1}_{\{r\le t_i\}}\bigr)_r`$, so $C\succeq0$. It follows that

```math
\lambda_{\max}(C)\le\mathop{\mathrm{tr}}\nolimits C
\le\frac{b(b+1)}{2(n-b)^2}.
```

This proves that $n\ge b+\lceil\sqrt{b(b+1)/2}\rceil$ suffices for a natural sum-of-squares certificate. Retaining the boundary truncation gives a simple and asymptotically stronger sufficient condition. The function $q(x)=\min(x,1-x)/(1-x)^2$ is continuous and strictly increasing on $[0,1)$. When $b+1\le 3n/4$,

```math
\mathop{\mathrm{tr}}\nolimits C
=\frac1n\sum_{i=1}^b q(i/n)
\le\int_{1/n}^{(b+1)/n}q(x)\,dx
\le \int_0^{3/4}q(x)\,dx
=(1-\log 2)+\log 2=1.
```

### A rational tridiagonal test

For $b\ge1$, let $m=\min(b,\lfloor n/2\rfloor)$ and define

```math
W_r=\sum_{\substack{1\le i\le b\\\min(i,n-i)=r}}\frac1{(n-i)^2}
=\frac1{(n-r)^2}+\frac{\mathbf 1_{\{n-r\le b,\ 2r\lt n\}}}{r^2},
\qquad 1\le r\le m.
```

Regard $W$ as a diagonal matrix and set $K_{rs}=\min(r,s)$. The nonzero spectrum of $C$ is that of $W^{1/2}KW^{1/2}$. Indeed, setting $`B_{ir}=\mathbf 1_{\{t_i=r\}}/(n-i)`$ gives $C=BKB^\mathsf{T}$ and $B^\mathsf{T}B=W$. The matrix $W^{1/2}KW^{1/2}$ has the same spectrum as $K^{1/2}WK^{1/2}$, and $I-K^{1/2}WK^{1/2}$ is congruent to $K^{-1}-W$. Thus it suffices to test the latter matrix for positive semidefiniteness. Factoring $K=LL^\mathsf{T}$, where $`L_{rs}=\mathbf 1_{\{s\le r\}}`$, shows that $K^{-1}$ is tridiagonal with adjacent off-diagonal entries $-1$ and diagonal entries $2,\ldots,2,1$.

Start with $u_0=0,u_1=1$ and use $u_{r+1}=(2-W_r)u_r-u_{r-1}$ for $1\le r\le m$. The first $m-1$ leading principal minors are $u_2,\ldots,u_m$, and the final one is $u_{m+1}-u_m$. If the tridiagonal matrix is positive semidefinite, each proper leading principal submatrix is positive definite. Otherwise, extending a null vector of that submatrix by zeros gives a null vector of the full matrix, and the following row and the nonzero adjacent off-diagonals force all its components to vanish. Conversely, if every proper leading minor is positive and the full determinant is nonnegative, the first $m-1$ elimination pivots are positive and the last is nonnegative. Thus the following condition can be checked in $O(b)$ rational operations.

$$
u_2,\ldots,u_m>0,\qquad u_{m+1}-u_m\ge0.
$$

## Continuum limit and critical bandwidth ratio

Write $C_{n,b}$ for the $b\times b$ matrix with entries
```math
(C_{n,b})_{ij}=\frac{\min(i,j,n-i,n-j)}{(n-i)(n-j)},\qquad 1\le i,j\le b\lt n,
```
and put $`\lambda_{\max}(C_{n,0})=0`$. Let $s(x)=\min(x,1-x)$ and, for $0<a<1$, let $\Lambda(a)$ be the largest eigenvalue of the integral operator on $L^2(0,a)$ with kernel
```math
k(x,y)=\frac{\min(s(x),s(y))}{(1-x)(1-y)}.
```
Set $\Lambda(0)=0$. Uniformly for $0\le b/n\le A<1$,
```math
\lambda_{\max}(C_{n,b})=\Lambda(b/n)+O_A(n^{-1}).
```
Indeed, with $I_i=((i-1)/n,i/n]$, replace $k$ on $I_i\times I_j$ by $k(i/n,j/n)$. The resulting operator has matrix $C_{n,b}$ on the orthonormal step functions $`\sqrt n\,\mathbf 1_{I_i}`$ and is zero on their orthogonal complement. The kernel $k$ is Lipschitz on $[0,A]^2$. The supremum of the kernel error is therefore $O_A(n^{-1})$, which bounds the operator norm of the error.

For $L=\min(a,1/2)$, set $`H_L=\{g\in H^1(0,L):g(0)=0\}`$ and use $\int_0^L |g'|^2$ as its squared norm. The representer of evaluation at $t$ is the function $u\mapsto\min(t,u)$. The map $g\mapsto g(s(x))/(1-x)$ from $H_L$ to $L^2(0,a)$ is compact by the one-dimensional Sobolev embedding. Its product with its adjoint is the integral operator above. Changing variables on each branch of $s$ gives
```math
\Lambda(a)=\sup_{0\ne g\in H_L}
\frac{\int_0^L \rho_a(t)|g(t)|^2\,dt}{\int_0^L |g'(t)|^2\,dt},
\qquad
\rho_a(t)=\frac1{(1-t)^2}+\frac{\mathbf 1_{\{a>1/2,\ t\ge 1-a\}}}{t^2}.
```
The largest eigenvalue is attained. A nonnegative maximizer may be chosen by taking an absolute value. Integration against evaluation representers shows that this maximizer is strictly positive on $(0,L]$, since the kernel $\min(t,u)$ is positive there. Equivalently, its equation is
```math
-g''=\Lambda(a)^{-1}\rho_a g,\qquad g(0)=0,\quad g'(L)=0.
```
Solutions have continuous $g,g'$ across $t=1-a$ when that point lies in the interval. The largest eigenvalue is simple by uniqueness of the initial-value problem at $t=0$, since every solution satisfying $g(0)=0$ is determined by $g'(0)$. A strictly positive solution of the displayed boundary-value problem for a given reciprocal eigenvalue must represent the largest eigenvalue. Eigenfunctions at different eigenvalues are orthogonal in the $\rho_a$-weighted inner product.

The function $\Lambda$ is continuous on $[0,1)$ by extending the kernels by zero to a fixed square $[0,A]^2$ and using convergence in Hilbert–Schmidt norm. It is strictly increasing. If $0<a<c<1$, take a nonnegative unit maximizer on $(0,a)$ and extend it by zero on $(a,c)$. Its Rayleigh quotient on the larger interval equals $\Lambda(a)$. Equality $\Lambda(c)=\Lambda(a)$ would make the extension an eigenfunction on $(0,c)$, while applying the larger operator to it gives strictly positive values on $(a,c)$. Also, $\Lambda(c)>0$ for every $c>0$.

For $1/2\le a<1$, the trial function $g(t)=t(1-t)$ has energy $1/6$. Its weighted squared norm is $`\int_0^{1/2}t^2\,dt+\int_{1-a}^{1/2}(1-t)^2\,dt=a^3/3`$. Consequently

$$
\Lambda(a)\ge 2a^3,\qquad \Lambda(4/5)\ge 128/125>1.
$$

There is a unique $`\alpha_*\in(0,1)`$ with $`\Lambda(\alpha_*)=1`$. The unfolded comparison below also gives $\alpha_*>1/2$.

There is also a one-grid-step comparison. For fixed $y$, the factor of $k(x,y)$ that depends on $x$ is $\min(x,s(y))/(1-x)$ below $1/2$ and $\min(1,s(y)/(1-x))$ above $1/2$. These two nondecreasing functions join continuously. The kernel is therefore nondecreasing in each variable. Right-endpoint sampling on $I_i\times I_j$ dominates the continuous kernel there. The same sampled values on the shifted cells $(i/n,(i+1)/n]\times(j/n,(j+1)/n]$ are dominated by the continuous kernel. Testing with nonnegative top eigenfunctions, extending by zero on $(0,1/n)$ for the second comparison, gives
```math
\Lambda(b/n)\ \le\ \lambda_{\max}(C_{n,b})
\le\ \Lambda((b+1)/n),
```
where the upper bound applies when $b+1<n$. Consequently the largest bandwidth certified by the natural Gram matrix satisfies
```math
\lfloor n\alpha_*\rfloor-1\ \le\ b_{\mathrm{nat}}(n)\ \le\ \lfloor n\alpha_*\rfloor.
```
Indeed, $`b/n>\alpha_*`$ forces the eigenvalue above $`1`$, whereas $`(b+1)/n\le\alpha_*`$ guarantees an eigenvalue at most $1$. In particular, $b_{\mathrm{nat}}(n)=\alpha_*n+O(1)$.

## When the matrix boundary changes the natural certificate

Define the unfolded comparison by replacing $s(x)$ with $x$ in $k$, and denote its largest eigenvalue by $\widetilde\Lambda(a)$. The same variational argument now gives $L=a$ and the weight $(1-t)^{-2}$ throughout. At eigenvalue $1$ a solution vanishing at $0$ is
```math
g_0(t)=\sqrt{1-t}\,\sin\!\left(\frac{\sqrt3}{2}\log\frac1{1-t}\right).
```
The first stationary point occurs at
```math
\alpha_0=1-\exp\!\left(-\frac{2\pi}{3\sqrt3}\right)\approx 0.7016.
```
At $L=\alpha_0$ the solution is positive on $(0,L]$ and satisfies the Neumann condition. Hence $\widetilde\Lambda(\alpha_0)=1$. The unfolded operator obeys the same strict monotonicity argument, so this is its unique threshold.

The two kernels coincide for $a\le1/2$. For $a>1/2$, the unfolded kernel dominates $k$ pointwise and is strictly larger on $(1/2,a)^2$. The positive eigenfunction of the folded operator is a strict Rayleigh-quotient witness for $\widetilde\Lambda(a)>\Lambda(a)$. In particular,
```math
\alpha_0<\alpha_*.
```
The same comparison holds for finite matrices, with equality when $`2b\le n`$ and strict inequality of the largest eigenvalues when $`2b>n`$. In the latter case the positive Perron eigenvector of $`C_{n,b}`$ detects the strict increase in the $`(b,b)`$ entry. For every sequence with $`b/n\to a\in(\alpha_0,\alpha_*)`$, the folded natural Gram matrix is eventually positive semidefinite while the unfolded comparison fails the eigenvalue test.

The boundary changes the finite test already at $(n,b)=(6,4)$. Congruence by $`\mathop{\mathrm{diag}}\nolimits(n-i)_{i=1}^b`$ sends $`I-C_{n,b}`$ to the diagonal matrix with entries $(n-i)^2$ minus the minimum kernel. The leading principal minors are $24,335,1896,1312$ for the folded kernel and $24,335,1896,-4383$ for the unfolded one. Thus the former is positive definite and the latter is indefinite.

## Certified spectral comparisons

For $a>1/2$ and a candidate eigenvalue $\lambda\in[1,4]$, set $\mu=1/\lambda$ and $\omega^2=\mu-1/4$. The equation $-g''=\mu\rho_a g$ on $0<t<1-a$ has the solution
```math
G_\mu(t)=\sqrt{1-t}\,\frac{\sin\!\left(\omega\log(1/(1-t))\right)}{\omega},
```
with the continuous interpretation at $\omega=0$. On $1-a<t<1/2$, write $r=1-2t$ and take $g(t)$ proportional to $H_\mu(r)$, where
```math
H_\mu''+\mu\left(\frac1{(1-r)^2}+\frac1{(1+r)^2}\right)H_\mu=0,\qquad H_\mu(0)=1,\quad H_\mu'(0)=0.
```
Write $H_\mu(r)=\sum_{m\ge0}c_m r^{2m}$. Its coefficients follow the recurrence
```math
c_0=1,\qquad
c_{m+1}=-\frac{2\mu\sum_{k=0}^m(2k+1)c_{m-k}}{(2m+2)(2m+1)}.
```
By induction, $|c_m|\le1$, since the upper bound for $|c_{m+1}|$ is $(m+1)/(2m+1)$. The series therefore converges on $|r|<1$ and its termwise derivatives satisfy the equation.

Put $\ell=-\log a$ and $r=2a-1$. Matching the values at $t_0=1-a$ gives a continuous piecewise solution $g$. Its left derivative minus its right derivative at $t_0$ is
```math
\Delta=\frac{M(a;\lambda)}{\sqrt a\,H_\mu(r)},\qquad
M(a;\lambda)=\left(\cos(\omega\ell)-\frac{\sin(\omega\ell)}{2\omega}\right)H_\mu(r)
      +2a\,\frac{\sin(\omega\ell)}{\omega}\,H_\mu'(r).
```
In the checks below $r\le 0.602$. The bound $H_\mu(u)\ge1-u^2/(1-u^2)>0$ for $0\le u\le r$ and the positivity of $G_\mu$ on $(0,t_0]$ give $g>0$ on $(0,1/2]$. Integrating by parts on the two subintervals against the positive eigenfunction $g_a$ gives
```math
\bigl(\Lambda(a)^{-1}-\mu\bigr)\int_0^{1/2}\rho_a g g_a
=\Delta g_a(t_0).
```
Thus a positive value of $M(a;\lambda)$ proves $\Lambda(a)<\lambda$, and a negative value proves $\Lambda(a)>\lambda$.

The signs of $M$ can be determined by rational interval arithmetic. For rational $a$, put $v=(1-a)/(1+a)$ and bound $`\ell=2\mathop{\mathrm{artanh}}\nolimits v`$ by its first 24 terms and an added remainder at most $2v^{49}/[49(1-v^2)]$. Use 12 and 13 terms of the alternating series in $\omega^2$ for $\cos(\omega\ell)$ and $\sin(\omega\ell)/\omega$, with the appropriate endpoint of the interval for $\ell$. Truncate $H_\mu$ at $m=32$. The absolute error bounds for $H_\mu,H_\mu'$ are respectively
```math
\frac{r^{66}}{1-r^2},\qquad
2r^{65}\left(\frac{33}{1-r^2}+\frac{r^2}{(1-r^2)^2}\right).
```
These bounds give
```math
\begin{aligned}
M(0.7871166810;1)&\in[3.0095,\,3.0112]\times10^{-11},
\\ M(0.7871166811;1)&\in[-2.29833,\,-2.29815]\times10^{-10},
\\ M(801/1000;21/20)&\in[0.0007382861989,\,0.0007382861994].
\end{aligned}
```
Therefore
```math
\boxed{0.7871166810<\alpha_*<0.7871166811,\qquad \Lambda(801/1000)<21/20.}
```
The one-grid-step comparison then gives $\lambda_{\max}(C_{n,b})<21/20$ for $n\ge 1000$ and $b/n\le4/5$.

The accompanying [verify_threshold.py](../code/toeplitz/verify_threshold.py) reproduces all three checks using exact rational arithmetic.

## Plücker relations and polynomial sums of squares

Suppose $F=\sum_\ell q_\ell^2$ for real polynomials $q_\ell$. The squares of the leading homogeneous terms cannot cancel, so each $q_\ell$ has degree at most $2$. Since $F$ vanishes on $x=0$ and $y=0$, each $q_\ell$ vanishes on both subspaces and must be a bilinear form $x^\mathsf{T}A_\ell y$. The identity $F(x,x)=0$ gives $x^\mathsf{T}A_\ell x=0$ for all real $x$, so $A_\ell$ is skew-symmetric and $q_\ell$ is a linear combination of wedge coordinates. Conversely, factoring a positive semidefinite Gram matrix in wedge coordinates produces a sum of squares of real linear forms in those coordinates. Zhu and Nie also give this reduction in their general treatment of wedge Gram representations. [Zhu–Nie, arXiv:2610.08980v3, Lemma 2.1](https://arxiv.org/pdf/2610.08980v3)

The quadratic forms vanishing on decomposable wedges $z=x\wedge y$ are exactly the span of the Plücker quadrics, for $a\prec c\prec e\prec f$.

$$
z_{ac}z_{ef}-z_{ae}z_{cf}+z_{af}z_{ce}.
$$

To see this, group wedge monomials by the multiset of their four indices. Substitution of $z_{ac}=x_a y_c-x_c y_a$ preserves the total degree in each index, so different multisets must vanish separately. With a repeated index there is only one wedge monomial per possible multiset, and its substitution gives a nonzero polynomial. With four distinct indices, only the three displayed monomials occur. The first two are independent, as seen by evaluating at $(x,y)=(e_a+e_e,e_c+e_f)$ and $(e_a+e_c,e_e+e_f)$. The displayed relation therefore spans all relations among the three monomials.

Let $P$ range over the symmetric coefficient matrices of these quadrics. The exact polynomial sum-of-squares criterion is that the affine space $`G_{\rm nat}+\mathop{\mathrm{span}}\nolimits_{\mathbb R}\{P\}`$ intersects the positive semidefinite cone.

### An explicit separation

Take $(n,b)=(3,2)$ and write
$u=z_{+1,-1}, v=z_{+2,-2}, r=z_{+1,-2}, s=z_{+2,-1}, p=z_{+1,+2}, q=z_{-1,-2}$. The wedges involving $0$ still contribute individual squares with positive coefficients. The other part of the natural quadratic form is

$$
6u^2-4uv+2(r^2+s^2)+4(p^2+q^2).
$$

The matrix $`C=\begin{pmatrix}1/4&1/2\\1/2&1\end{pmatrix}`$ has eigenvalue $5/4$. Substituting the Plücker relation $uv=pq+rs$ gives a sum of squares for the same polynomial.

$$
6u^2+2(r-s)^2+3(p-q)^2+(p+q)^2.
$$

## A Plücker correction beyond the natural Gram range

Let $F_{n,b}$ denote the form with diagonal labels in $`\{-b,\ldots,b\}`$, where $1\le b<n$. Write $w_i=n-i$ for $1\le i\le b$, and let $W_{ij}$ be the wedge between $+i$ and $-j$ after scaling the two coordinates by $\sqrt{w_i}$ and $\sqrt{w_j}$. Write $A_{ip}$ and $B_{jq}$ for the wedges of the scaled coordinates with labels $+i,+p$ and $-j,-q$, in those orders. The natural Gram matrix of $F_{n,b}/2$ has identity blocks on the same-sign wedges and on the wedges involving the zero label. On the mixed wedges $W_{ij}$ of fixed offset $d=i-j$ its block is $I-H_d$, with entries

$$
(H_d)_{(i,j),(p,q)}
=\frac{\min(i,j,n-i,n-j,p,q,n-p,n-q)}{\sqrt{w_iw_jw_pw_q}},
\qquad i-j=p-q=d.
$$

Thus $H_d=C^{(|d|)}$ up to indexing. Let $\lambda_C=\lambda_{\max}(C)$ and $c=n-b$. Fix $0<\delta<h/2$, $h<1$, and $0\le\theta\le1$. Define

$$
L=\lceil hn\rceil-1,\qquad
R=\max_{1\le u\le b}\left(
\sum_{k=0}^{\min(L,u-1)}\frac{1}{n-u+k}
+\frac{\min(L,b-u)}{n-u}\right),\qquad
P=\frac{2\lfloor\delta n\rfloor+1}{c+hn}.
$$

**Finite transfer lemma.** If

$$
(1-\theta)\lambda_C+\theta R\le 1,\qquad
(1-\delta)\lambda_C\le 1,\qquad
1-(1-h+\delta)\lambda_C\ge \theta P,\qquad \theta P\le 1,
$$

then $F_{n,b}$ is a sum of squares. One always has $R\le(2L+1)/c$. When $L\le b-1$ and $c\ge L+1$, one also has the bound

**(1)**

$$
R\le \frac{L}{c+L}+\sum_{k=0}^{L}\frac{1}{c+L+k}
\le \frac{L}{c+L}+\frac{L+1}{2}
\left(\frac{1}{c+L}+\frac{1}{c+2L}\right).
$$

**Proof.** For each $d$, index $W_{ij}$ by $u=\max(i,j)$ and $W_{pq}$ by $v=\max(p,q)$. Their four weights are $w_u,w_u+|d|,w_v,w_v+|d|$, and the numerator of the entry of $H_d$ is bounded above by $\min(u,v,n-u,n-v)$. Consequently,

**(2)**

```math
0\le (H_d)_{uv}\le
\sqrt{\frac{w_u}{w_u+|d|}\frac{w_v}{w_v+|d|}}\,C_{uv}
\le(1-|d|/n)C_{uv}.
```

Comparison of Rayleigh quotients using absolute values of the vector coordinates gives $\lambda_{\max}(H_d)\le(1-|d|/n)\lambda_C$. Also $C_{uv}\le 1/(n-\min(u,v))$, since the numerator is bounded by $n-\max(u,v)$.

For every mixed block with $|d|\le\delta n$, consider each pair $(i,j),(p,q)$ with $s=p-i=q-j\ge hn$. Apply the Plücker identity

$$
W_{ij}W_{pq}=W_{iq}W_{pj}+A_{ip}B_{jq}
$$

to a fraction $\theta$ of the term $`-2(H_d)_{(i,j),(p,q)}W_{ij}W_{pq}`$ of $F_{n,b}/2$. Each pair is used once. Its two replacements put Gram entries of magnitude $`\theta(H_d)_{(i,j),(p,q)}`$ on the pair $`W_{iq},W_{pj}`$ and on the pair $A_{ip},B_{jq}$. The mixed offsets of the replacements are $d-s$ and $d+s$, which both have absolute value at least $(h-\delta)n>\delta n$.

Let $H_d^{<h}$ keep the entries of $H_d$ with $|u-v|<hn$ and set the others to zero. In the blocks with $|d|\le\delta n$, the matrix subtracted from the identity is now $(1-\theta)H_d+\theta H_d^{<h}$. The absolute row sums of $H_d^{<h}$ are bounded by $R$, by the bound on $C_{uv}$ after (2). To see the first bound in (1), if $u\le b-L$ the row bound in the definition of $R$ is nondecreasing as $u$ rises to $b-L$. If $u\ge b-L$, extend the sum to $L$ and put $a=n-u\in[c,c+L]$. The resulting expression is $1-c/a+\sum_{k=0}^{L}1/(a+k)$, with derivative at least $(c-L-1)/a^2\ge0$. Its maximum is attained at $a=c+L$. For the second bound in (1), the function $k\mapsto 1/(c+L+k)$ is convex, so for $L>0$ its values lie below the chord between the two endpoints. Summing the chord values gives the bound. Equality holds when $L=0$. The largest eigenvalue of $(1-\theta)H_d+\theta H_d^{<h}$ is therefore at most $(1-\theta)\lambda_C+\theta R$.

Every replacement entry has magnitude at most $\theta/(c+hn)$. Indeed, $v=u+s\le b$, so $n-u\ge c+hn$ and (2) gives the bound. For a fixed receiving mixed wedge $W_{a,t}$ and a fixed source offset $d$, its only possible new partner is $W_{t+d,a-d}$. For a fixed $A_{ip}$, the only possible new partner at source offset $d$ is $B_{i-d,p-d}$. For a fixed $B_{jq}$ it is $A_{j+d,q+d}$. Thus the absolute row sum of the new Gram entries is at most $\theta P$ both on the receiving mixed wedges and on the same-sign wedges. Each symmetric perturbation has operator norm at most $\theta P$.

The intermediate mixed blocks, with $\delta n<|d|<(h-\delta)n$, receive no correction and are positive semidefinite by (2) and $(1-\delta)\lambda_C\le1$. The uncorrected Gram on the receiving mixed wedges has smallest eigenvalue at least $1-(1-h+\delta)\lambda_C$, and its perturbation has norm at most $\theta P$. The uncorrected same-sign Gram is the identity and its perturbation has the same bound. The mixed blocks with $|d|\le\delta n$ are positive semidefinite by $(1-\theta)\lambda_C+\theta R\le1$. The center-coordinate squares complete a positive semidefinite representative of $F_{n,b}/2$, and Gram factorization proves the claim.

### An explicit four-fifths bandwidth bound

Suppose $b/n\le 4/5$, $\lambda_C\le21/20$, and $n\ge689$. Use $h=4/25$, $\delta=1/20$, and $\theta=9/40$. If $b\le L$, then $b<hn$ and the natural certificate already applies because $\lambda_C\le b/c\le(4/25)/(1/5)<1$. For $b>L$, the inequality $c\ge n/5$ ensures $c\ge L+1$. Put $\ell=L/n$ and $\gamma=c/n$. Inequality (1) gives

$$
R\le \frac{\ell}{\gamma+\ell}
+\frac{\ell+1/n}{2}\left(\frac{1}{\gamma+\ell}+\frac{1}{\gamma+2\ell}\right)
\le \frac{32}{39}+\frac{5}{n}.
$$

Indeed, the part independent of $1/n$ increases with $\ell$ and decreases with $\gamma$, so it is bounded by its value at $(\ell,\gamma)=(4/25,1/5)$. The part proportional to $1/n$ is at most $1/(\gamma n)\le5/n$. The three Gram estimates are

$$
\begin{aligned}
(1-\theta)\lambda_C+\theta R
&\le 1-\frac{17}{10400}+\frac{9}{8n}\le1,\\
(1-\delta)\lambda_C &\le\frac{399}{400},\\
1-(1-h+\delta)\lambda_C &\ge\frac{131}{2000},\qquad
\theta P\le \frac{1}{16}+\frac{5}{8n}\le\frac{131}{2000}.
\end{aligned}
$$

### Completing the four-fifths theorem at finite orders

It suffices to certify $b=\lfloor4n/5\rfloor$ for $n\ge2$, since setting the outer diagonal variables to zero preserves every sum of squares. The preceding one-step comparison and the certified estimate $\Lambda(801/1000)<21/20$ give $\lambda_{\max}(C)<21/20$ for $n\ge1000$. The explicit transfer lemma therefore settles all such orders.

For $11\le n\le999$ we use the same transfer with $k=\lceil 3n/25\rceil$, $D=\lfloor7n/200\rfloor$, and $\theta=2/5$. The transferred pairs have spacing at least $k$ and source offset of absolute value at most $D$. Put $L=k-1$ and let $\bar R$ be the rightmost bound in (1). Write $T=\theta(2D+1)/(c+k)$. In these orders $k>2D$, $L\le b-1$ and $c\ge L+1$.

For fixed $u=\max(i,j)$ and $v=\max(p,q)$, the numerator of $(H_d)_{uv}$ is $\min(u-|d|,v-|d|,n-u,n-v)$ and its denominator is $\sqrt{w_uw_v(w_u+|d|)(w_v+|d|)}$. Hence increasing $|d|$ decreases entries and restricts the index set. The largest eigenvalue decreases weakly with $|d|$. In the transfer proof one may therefore use the following three sharper comparisons, with $H_d$ empty if $d\ge b$.

$$
\lambda_{\max}(H_0)<\frac{1-\theta\bar R}{1-\theta},\qquad
\lambda_{\max}(H_{D+1})<1,\qquad
\lambda_{\max}(H_{k-D})<1-T.
$$

The first bounds the modified source blocks. The second bounds the other unperturbed mixed blocks. The third leaves sufficient room for the added entries on the receiving blocks and implies $T<1$ on the same-sign blocks.

These are finite rational inequalities. For $d\ge0$, let $m=\min(b-d,\lfloor(n-d)/2\rfloor)$ and, for $1\le r\le m$, set

```math
W_r^{(d)}=\sum_{\substack{1\le j\le b-d\\ \min(j,n-d-j)=r}}
\frac{1}{(n-j)(n-d-j)} .
```

The factorization used for $C$ applies to $H_d$ with these weights. For $v>0$ the condition $\lambda_{\max}(H_d)<v$ is equivalent to positive definiteness of $`K^{-1}-\mathop{\mathrm{diag}}\nolimits(W_r^{(d)}/v)`$. Its pivots are the diagonal entries less the reciprocals of the preceding pivots, with no subtraction in the first row. The integer calculation rounds each subtracted term up to a multiple of $10^{-16}$, using the preceding pivot's lower bound in the reciprocal. Subtracting these rounded terms gives a lower bound on the current pivot. Positivity of the rounded pivots implies positivity of all exact pivots by induction. The three strict inequalities hold in each of the 989 orders. [Finite certificate verifier](../code/toeplitz/verify_finite.py)

For $2\le n\le10$, restriction of the known full-width sum of squares suffices. For $n=1$ the polynomial vanishes. This completes the theorem. In particular, at $b=4n/5$ for every positive multiple of five, the one-step lower bound and $\Lambda(4/5)\ge 2(4/5)^3=128/125$ prove that the natural Gram matrix is indefinite. [Zhu and Nie, §4](https://arxiv.org/pdf/2610.08980v3)

## Scope and open problems

For fixed $n$, write $b_{\rm SOS}(n)$ for the largest bandwidth with a polynomial sum of squares. Restriction gives an initial interval of admissible bandwidths, and the theorem gives $b_{\rm SOS}(n)\ge \min(n-1,\lfloor4n/5\rfloor)$. Zhu and Nie give $b_{\rm SOS}(n)\le n-2$ for all sufficiently large $n$. Their corner family retains the outermost diagonals, so transferring that obstruction to a band that removes those diagonals requires another argument. [Zhu and Nie, Theorem 2.1 and Proposition D.1](https://arxiv.org/pdf/2610.08980v3)

A companion proof transfers the corner obstruction to a fixed bandwidth ratio $a<1$ and gives $b_{\rm SOS}(n)\le\lfloor an\rfloor-1$ for all sufficiently large $n$. The exact value of $b_{\rm SOS}(n)$ and convergence of its ratio to $n$ remain open. [Laguerre transfer and upper bound](laguerre-band-obstruction.md) The four-fifths bound gives a sufficient positive range. Only the natural Gram cutoff has been determined up to one integer.

## References

1. Lajos László. “Sum of squares representation for the Böttcher–Wenzel biquadratic form.” *Acta Universitatis Sapientiae, Informatica* 4 (2012), 17–32. [arXiv:1207.6372](https://arxiv.org/abs/1207.6372)
2. Wenqi Zhu and Ping Nie. “Sum-of-Squares and Non-Sum-of-Squares Regimes for the Toeplitz Böttcher–Wenzel Form.” Preprint, version 3, 22 October 2026. [arXiv:2610.08980v3](https://arxiv.org/abs/2610.08980v3)

## Reproducing the two certificates

Run these commands from the repository root with Python 3.10 or later. Both use only the standard library.

```sh
python code/toeplitz/verify_threshold.py
python code/toeplitz/verify_finite.py
```
