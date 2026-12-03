# A continuum variational problem for the SOS bandwidth of Toeplitz matrices

**English** · [简体中文](toeplitz-sos-bandwidth-limit.zh-CN.md)

> A later fixed-bandwidth comparison strengthens the convergence condition below. The bandwidth ratio converges whenever its lower limit is strictly below $0.99201$. [Fixed-bandwidth theorem and certificates](toeplitz-fixed-band-order.md) · [Dual tests at multiplier one](toeplitz-unit-level-duals.md) · [Trace-norm compactness](toeplitz-dual-compactness.md)

Let $X,Y$ be real $n\times n$ Toeplitz matrices whose diagonal coefficients at offsets $|i|>b$ vanish. Denote their Böttcher–Wenzel polynomial by

```math
F_{n,b}=2\bigl(\|X\|_F^2\|Y\|_F^2-\langle X,Y\rangle_F^2\bigr)-\|XY-YX\|_F^2 .
```

Write $b_{\rm SOS}(n)$ for the largest $b$ for which this polynomial is a sum of squares of real polynomials. Setting diagonal coefficients to zero shows that the admissible bandwidths form an initial interval.

**Main result.** Replace the coefficient $2$ by $2\lambda$ and take the smallest nonnegative $\lambda$ admitting a polynomial SOS representation. At every proportional bandwidth $b/n\to a<1$, this minimum converges to a continuous, nondecreasing function $\gamma(a)$. We identify it with a single variational problem on real truncated convolution operators. The inclusion of all SOS Gram representations, including their Plücker freedom, is essential to this statement.

**Consequence at the original coefficient.** The accumulation points of $b_{\rm SOS}(n)/n$ all lie in the closed interval on which $\gamma=1$. If that interval has positive length, its left endpoint is at least $`A_*\approx0.93328608`$, where $`A_*`$ is defined below. In particular, the bandwidth ratio converges if its lower limit is less than $`A_*`$. The existence of a nontrivial level interval at or above $`A_*`$ and the behavior of the exact finite test there remain unresolved.

The upper comparison for the multiplier uses two real Fourier windows whose fourth powers add to one. A second, finite-order comparison moves each noncentral diagonal toward zero as the matrix order decreases and amplifies a dual violation. The last section constructs a non-SOS increment for this same change of order, at a fixed ratio below one. This identifies a limitation of extending the comparison by proving positivity of its increment for all bandwidths.

## Convergence of the least SOS multiplier

Write $`V_{n,b}=\mathbb R^{\{-b,\ldots,b\}}`$ with its Euclidean norm. In this section the Toeplitz generators are normalized individually. Let $S_i$ be the $n\times n$ matrix with ones on diagonal $i$ and zero elsewhere, and let $A_i=S_i/\sqrt{n-|i|}$. For $x\in V_{n,b}$, write $A(x)=\sum_i x_iA_i$. Define $\gamma_{n,b}$ to be the smallest $\gamma\ge0$ such that

```math
\gamma\|x\wedge y\|^2-\tfrac12\|[A(x),A(y)]\|_F^2
```

is a real polynomial sum of squares. Thus $\gamma_{n,b}\le1$ is the SOS condition in the bandwidth question. The value at $b=0$ is $0$.

For $0<a<1$ use $V_a=L^2([-a,a];\mathbb R)$. Write $\omega(s)=1-|s|$ and extend coefficient functions by zero outside $[-a,a]$. Given $x\in V_a$, let $T(x)$ be the Hilbert–Schmidt operator on $L^2(0,1)$ with kernel $x(r-t)/\sqrt{\omega(r-t)}$. Then $x\mapsto T(x)$ preserves the inner product, since each difference $s$ occurs on a segment of length $\omega(s)$. Define $\gamma(a)$ as the least $\gamma\ge0$ such that

```math
\gamma\|x\wedge y\|^2-\tfrac12\|[T(x),T(y)]\|_{\rm HS}^2
```

is SOS on every finite-dimensional linear subspace of $V_a$, in any linear coordinates on that subspace. Set $\gamma(0)=0$.

**Proposition.** The function $\gamma(a)$ is nondecreasing and Lipschitz on every $[0,A]$ with $A<1$. For every sequence of integer orders $n\to\infty$ and half-bandwidths $0\le b\le n-1$ with $b/n\to a<1$,

$$
\gamma_{n,b}\longrightarrow\gamma(a).
$$

In particular, every fixed $a$ with $\gamma(a)<1$ gives eventual SOS at $b=\lfloor an\rfloor$, and every fixed $a$ with $\gamma(a)>1$ gives eventual non-SOS. A level interval on which $\gamma(a)=1$ is the remaining issue for inferring convergence of the exact bandwidth threshold from this proposition.

### Commutator Gram kernels

Embed a wedge as an antisymmetric tensor by $e_i\wedge e_j\mapsto(e_i\otimes e_j-e_j\otimes e_i)/\sqrt2$. Use the analogous embedding into $L^2([-a,a]^2)$ in the continuous setting. Let $C_n$ and $C_\infty$ be the operators of the commutator terms $`\frac12\|[\cdot,\cdot]\|^2`$ in these tensor coordinates, extended by zero on symmetric tensors. For signed labels $s,t$ let $\sigma(s,t)=1$ if $s>0>t$, let $\sigma(s,t)=-1$ if $t>0>s$, and set it to zero otherwise. For $|s|,|t|,|u|,|v|<1$ define

$$
K(s,t,u,v)=
\frac{\sigma(s,t)\sigma(u,v)
\min(|s|,|t|,|u|,|v|,1-|s|,1-|t|,1-|u|,1-|v|)}
{2\sqrt{\omega(s)\omega(t)\omega(u)\omega(v)}} .
$$

This kernel is Lipschitz on $[-A,A]^4$ for $A<1$. The factor $\min(|s|,|t|,|u|,|v|)$ in the upper bound for the numerator controls it across each sign change, and the denominator is bounded away from zero. In ordered tensor coordinates the entries of $C_n$ are

```math
(C_n)_{ij,kl}=\frac1n K(i/n,j/n,k/n,l/n)\,\mathbf 1_{\{i+j=k+l\}}.
```

Indeed each entry is $\langle[A_i,A_j],[A_k,A_l]\rangle_F/4$. Two commutators are orthogonal unless their diagonal labels add to the same offset. At that offset the two end intervals in the commutator have opposite signs and their common length is $\min(|i|,|j|,n-|i|,n-|j|)$ for opposite-sign generators. The Frobenius pairing is twice the smaller of the two such lengths times the orientation signs and the four normalization factors.

The continuous pairing has the same kernel integrated against the sum constraint $s+t=u+v$. More precisely, with tensors extended by zero, its bilinear form is

```math
\int_{\mathbb R^3} K(s,t,u,s+t-u)\,z(s,t)\,z'(u,s+t-u)\,ds\,dt\,du .
```

To see this, put $d=r-v$ for the output point $(r,v)$ of a commutator kernel. Its expression in the tensor $z$ is

```math
\tfrac12\int \frac{z(s,d-s)}{\sqrt{\omega(s)\omega(d-s)}}
\bigl(\mathbf1_{\{0\le r-s\le1\}}-\mathbf1_{\{0\le r-(d-s)\le1\}}\bigr)\,ds
```

when representing $[T(x),T(y)]/\sqrt2$. Here $r$ and $r-d$ range in $[0,1]$. The two indicators agree for same-sign labels. For $s>0>t=d-s$, their difference equals $-1$ on the first interval and $+1$ on the last interval of length $\min(|s|,|t|,1-|s|,1-|t|)$ in the allowed $r$ range, and is zero elsewhere. Exchanging $s,t$ negates it. Integrating a product of two such functions in $r$ gives the stated pairing. These formulas also give boundedness, by the Schur bound on each fixed-sum interval, whose length is at most $2A$ for labels in $[-A,A]$.

### The continuous multiplier and the lower bound

On each finite-dimensional coefficient space the SOS condition is closed. In an SOS of the quartic, each summand before squaring has degree at most two, since highest-degree real squares cannot cancel. Vanishing on $x=0$ and on $y=0$ forces each summand to be bilinear, and vanishing on $x=y$ makes it alternating. An SOS therefore has a PSD Gram matrix on wedge coordinates. Its diagonal indexed by $i<j$ is the coefficient of $x_i^2y_j^2$. A convergent sequence of quartics bounds these diagonals, and PSD bounds each off-diagonal entry by the geometric mean of the corresponding diagonal entries. Taking a convergent subsequence of Grams proves closedness. A bounded positive commutator Gram gives a common upper bound for the multiplier on all finite subspaces. Closedness on each subspace gives attainment of each infimum, including the one defining $\gamma(a)$.

For $a>0$, under the unitary from $L^2([-1,1])$ to $V_a$ sending $x(s)$ to $a^{-1/2}x(s/a)$, the continuous commutator Gram kernel on the fixed reference space is $a K(as,at,au,av)$ with the same sum constraint. At $a=0$ take the zero Gram on the reference space. The factor $a$ for positive $a$ follows from the three integration variables and four inverse square-root factors. This kernel varies uniformly by $O_A(|a-a'|)$. The fiberwise Schur bound gives the same operator bound. If two commutator Grams on a common space differ by at most $\epsilon$ in operator norm, a multiplier certificate for either plus $\epsilon$ times the wedge identity gives a certificate for the other. Apply this on every finite subspace to prove Lipschitz continuity. Restriction gives monotonicity.

Suppose $n\to\infty$ and $b/n\to a>0$. For all $f\in V_a$, extended by zero, use the same linear sampling map

```math
(J_n f)_i=\sqrt n\int_{(i-1/2)/n}^{(i+1/2)/n}f(s)\,ds,\qquad |i|\le b .
```

The cells are disjoint, so Cauchy–Schwarz gives $`\|J_n\|\le1`$. For a smooth profile compactly supported in $(-a,a)$, all cells meeting the support are included eventually. On the physical grid cells indexed by $r,t$, the step kernel of $A(J_n f)$ equals the average of $f$ over the coefficient cell centered at $(r-t)/n$, divided by $\sqrt{\omega((r-t)/n)}$. It converges in Hilbert–Schmidt norm to $T(f)$ by uniform continuity on a compact interval inside $(-1,1)$, with both profiles zero away from that interval. Isometry of the matrix and continuum kernel representations, the contraction bound and density extend this convergence to every $f\in V_a$. For any fixed finite list of profiles the pairwise inner products converge, as do the commutators in Hilbert–Schmidt norm, by $`\|UV\|_{\rm HS}\le\|U\|_{\rm HS}\|V\|_{\rm HS}`$. Along a subsequence with a finite multiplier lower limit, pull back the discrete SOS quartics by $`J_n`$ to the span of this list. Coefficientwise convergence and closedness give the continuous certificate there. This proves $`\gamma(a)\le\liminf\gamma_{n,b}`$, with the inequality immediate for an infinite lower limit or for $a=0$.

### The upper bound by two real Fourier windows

Fix $a'>a$ with $a'<1$, and choose a real Lipschitz cutoff $0\le\zeta\le1$ supported in $(-a',a')$ and equal to $1$ on a neighborhood of $[-a,a]$. Choose real even smooth $2\pi$-periodic functions $\eta_0,\eta_1$ such that $\eta_0$ vanishes near $\pi$, $\eta_1$ vanishes near $0$, and $\eta_0^4+\eta_1^4=1$. For example take two nonnegative smooth bumps with these properties and jointly positive, then divide each by the fourth root of the sum of their fourth powers. Let $\phi_0,\phi_1$ be the inverse Fourier transforms, with inversion factor $1/(2\pi)$, of $\eta_0(\theta)$ and $\eta_1(\theta+\pi)$ respectively on $(-\pi,\pi)$, extended by zero to $\mathbb R$. They are real even Schwartz functions. Define real maps to $V_{a'}$ by

```math
E_0 u(s)=\sqrt n\,\zeta(s)\sum_i u_i\phi_0(ns-i),\qquad
E_1 u(s)=\sqrt n\,\zeta(s)\sum_i (-1)^i u_i\phi_1(ns-i).
```

Ignoring $\zeta$, Plancherel gives squared norm multipliers $\eta_0^2,\eta_1^2$ on the discrete frequency circle, with the $\pi$ shift in the second from $(-1)^i$. Multiplying by $\zeta$ can only decrease the norm. On ordered tensors this gives

$$
\sum_{\nu=0}^1 (E_\nu\otimes E_\nu)^*(E_\nu\otimes E_\nu)\preceq I.
$$

For this inequality extend the inputs by zero to $\ell^2(\mathbb Z)$ and use tensor monotonicity for positive operators. The sum of the two Fourier multipliers at $(\theta,\psi)$ is $\sum_\nu\eta_\nu(\theta)^2\eta_\nu(\psi)^2\le1$ by Cauchy–Schwarz. The inequality restricts to antisymmetric tensors.

For the commutator pullback, first omit the checkerboard sign and let $\phi$ be either inverse transform. Put $K_\zeta(s,t,u,v)=K(s,t,u,v)\zeta(s)\zeta(t)\zeta(u)\zeta(v)$ and extend it by zero. This is globally Lipschitz. With $r=i+j-k-l$, the pullback entry is

```math
\frac1n\int_{\mathbb R^3}
K_\zeta\!\left(\frac{i+x}{n},\frac{j+y}{n},\frac{k+z}{n},
\frac{l+x+y-z+r}{n}\right)
\phi(x)\phi(y)\phi(z)\phi(x+y-z+r)\,dx\,dy\,dz .
```

Evaluating $K_\zeta$ at $(i,j,k,l)/n$ in place of its displayed arguments gives entrywise error at most $`\mathop{\mathrm{Lip}}\nolimits(K_\zeta)e_r/n^2`$, where

```math
e_r=\int_{\mathbb R^3} (|x|+|y|+|z|+|x+y-z+r|)
|\phi(x)\phi(y)\phi(z)\phi(x+y-z+r)|\,dx\,dy\,dz .
```

The sum $\sum_{r\in\mathbb Z}e_r$ is finite. In fact the periodizations of $|\phi(t)|$ and $|t\phi(t)|$ are uniformly bounded since $\phi$ is Schwartz, and the remaining factors are integrable. A fixed row has at most $2b+1$ column pairs for each $r$. Thus the error has norm $O_{a',\zeta}(n^{-1})$ by the absolute row sum bound for symmetric matrices.

The main integral of the four $\phi$ factors is $(\phi^{*4})(r)$ since $\phi$ is even. This is the $`r`$th Fourier coefficient of the appropriate fourth power. The checkerboard for $E_1$ inserts $(-1)^{i+j+k+l}=(-1)^r$, undoing its $\pi$ shift. Summing the main coefficients therefore gives $`\mathbf1_{\{r=0\}}`$ from the fourth-power partition of unity. Eventually $\zeta$ equals $1$ on all the inputs, so

```math
\left\|C_n-\sum_{\nu=0}^1(E_\nu\otimes E_\nu)^*C_\infty(E_\nu\otimes E_\nu)\right\|
=O_{a',\zeta}(n^{-1}).
```

Put $R_\nu=\bigwedge^2 E_\nu$, $`G=\sum_\nu R_\nu^*R_\nu`$ and $`\Delta=C_n-\sum_\nu R_\nu^* C_\infty R_\nu`$ on wedges. Pull back an SOS on each finite image space $E_\nu V_{n,b}$ at $\lambda=\gamma(a')$ and add. To obtain the discrete polynomial at $`\lambda+\|\Delta\|`$, add the wedge quadratic form with matrix

```math
\lambda(I-G)+\|\Delta\|I-\Delta\succeq0 .
```

Indeed $G\preceq I$ and $\Delta$ is self-adjoint. This construction uses only certificates on the two finite image spaces. It gives $\limsup\gamma_{n,b}\le\gamma(a')$ for each fixed $a'>a$. Letting $a'\downarrow a$ by continuity proves the proposition.

## The level set that controls the exact bandwidth

The convergence just proved is uniform for $0\le b/n\le A$ for every $A<1$. Otherwise a sequence with discrepancies bounded below would have a subsequence on which $b/n$ converges, contradicting the proposition and continuity of $\gamma$. For the upper estimate alone, one can take a cutoff with transition width $\delta$, equal to one on the grid band and with Lipschitz constant $O(1/\delta)$. The preceding Schur estimate then costs $O_A(1/(n\delta))$. The enlargement of the continuum bandwidth costs $O_A(\delta)$ by local Lipschitz continuity, so taking $\delta=n^{-1/2}$ gives a uniform one-sided error of order $n^{-1/2}$.

For $a>0$, the function $\gamma(a)$ also has a dual variational description. On each finite-dimensional subspace $U\subset V_a$ with an orthonormal basis, let $K_U$ be the compression to $\bigwedge^2 U$ of the continuum commutator Gram. Let $\mathcal A_U$ map a symmetric matrix $D$ to the polynomial $\langle D(x\wedge y),x\wedge y\rangle$. Then

```math
\gamma(a)=\sup_{\substack{U\subset V_a\\2\le\dim U<\infty}}
\ \max_{\substack{B\succeq0,\ \mathop{\mathrm{tr}}\nolimits B=1\\ B\perp\ker\mathcal A_U}}
\mathop{\mathrm{tr}}\nolimits(BK_U).
```

Indeed the cone $\mathbb S_++\ker\mathcal A_U$ is closed by the diagonal argument above. The kernel consists of the quadratic Plücker relations. Group products of two minors by their multiset of four labels. With repeated labels there is at most one nonzero product. With four distinct labels the three pairings have the standard three-term relation, and two pairings are linearly independent by taking the four columns to be $(e_1,e_1,e_2,e_2)$ and $(e_1,e_2,e_1,e_2)$, where $e_1,e_2$ form the standard basis of $\mathbb R^2$. Thus there is exactly one relation per quadruple. The cone dual is the positive semidefinite cone intersected with the orthogonal complement of $\ker\mathcal A_U$ for the trace inner product. Separating $\lambda I-K_U$ from the cone, and normalizing the nonzero positive semidefinite separator to trace one, gives the formula on $U$. Taking the supremum gives the stated variational problem.

Both comparisons can also be read on individual dual tests. For any linear coefficient map $E$ and any dual test $B$, its pushforward $`RBR^*`$, $`R=\bigwedge^2 E`$, is PSD and annihilates every relation on the target because a vanishing quadric pulls back by $`R`$ to a vanishing quadric on the source. In the window comparison, take any trace-one discrete test $`B`$ and set $`B_\nu=R_\nu B R_\nu^*`$ on $U_\nu=E_\nu V_{n,b}$. Then $`\sum_\nu\mathop{\mathrm{tr}}\nolimits B_\nu=\mathop{\mathrm{tr}}\nolimits(BG)\le1`$, and

```math
\mathop{\mathrm{tr}}\nolimits(BC_n)\le\sum_\nu\mathop{\mathrm{tr}}\nolimits(B_\nu K_{U_\nu})+\|\Delta\|
\le\gamma(a')+\|\Delta\|.
```

Conversely, fix a finite $U\subset V_a$ and any trace-one test $B$ on $\bigwedge^2 U$. Put $R_n=\bigwedge^2(J_n|_U)$. Inner-product convergence on a basis gives $R_n^*R_n\to I$. Convergence of the basis commutators and their inner products gives $`R_n^*C_n R_n\to K_U`$, both in operator norm on this fixed space. Thus $`R_n B R_n^*`$ has trace tending to one and, after trace normalization, its discrete objective tends to $`\mathop{\mathrm{tr}}\nolimits(BK_U)`$. The supremum over $U$ requires no common optimizer.

The earlier four-fifths proof gives $\gamma(4/5)<1$. In its explicit fractional Plücker certificate, the limiting margins for the source, intermediate and receiving mixed blocks are respectively at least $17/10400$, $1/400$, and $131/2000-1/16=3/1000$. The same-sign and zero-label blocks have greater margins. At $b=\lfloor4n/5\rfloor$ the finite Gram thus has smallest eigenvalue at least $17/10400-9/(8n)$. Subtract this multiple of the identity at each sufficiently large order and pass to the multiplier limit to obtain $\gamma(4/5)\le1-17/10400$. The fixed-ratio negative result supplies $a_{\rm hi}<1$ with $\gamma(a_{\rm hi})>1$: its truncated Hankel profiles on two corners are a finite-dimensional continuous non-SOS restriction. Write $g_x^\pm$ for the two truncated Hankel profiles, supported on $[1/q,q]$. Reverse the second corner coordinate on the interval of length $2q$, then dilate unitarily to $(0,1)$. The coefficient profile in our normalization is $`2q\sqrt{\omega(s)}\,g_x^{\mathop{\mathrm{sgn}}\nolimits(s)}(2q(1-|s|))`$ for $s\ne0$, with value zero at $s=0$. Its support lies in $1/2\le |s|\le a_{\rm hi}=1-1/(2q^2)$. Closedness on that fixed subspace gives a strict multiplier gap. [Four-fifths certificate](banded-toeplitz-bw.md) · [Fixed-ratio obstruction](laguerre-band-obstruction.md)

Define

```math
a_-=\sup\{a<1:\gamma(a)<1\},\qquad
a_+=\inf\{a<1:\gamma(a)>1\}.
```

By monotonicity and continuity, $`\gamma^{-1}(\{1\})=[a_-,a_+]`$ with $4/5<a_-\le a_+<a_{\rm hi}<1$. Below $a_-$ the strict inequality gives eventual SOS. Above $a_+$ the strict reverse inequality gives eventual non-SOS. Restriction in bandwidth therefore gives

$$
a_- \le \liminf_n\frac{b_{\rm SOS}(n)}{n}
\le \limsup_n\frac{b_{\rm SOS}(n)}{n}\le a_+ .
$$

Equality of the endpoints is sufficient for convergence. If the interval has positive length, even uniform multiplier convergence by itself gives no sign for $\gamma_{n,b}-1$ in its interior. The same argument works for a general target coefficient $\lambda$ in the interior of the range of $\gamma$. The corresponding bandwidth threshold has a limit except possibly at levels with a positive-length level interval. There are at most countably many such levels, since the interiors of their level intervals are pairwise disjoint.

The endpoints themselves have an exact interpretation. Let $`b_\lambda(n)=\max\{b:\gamma_{n,b}\le\lambda\}`$. For $0<\varepsilon<1$ take the inner limit at the fixed coefficient $1\pm\varepsilon$. For either choice of $\mathop{\rm Lim}=\liminf$ or $\limsup$,

$$
\lim_{\varepsilon\downarrow0}\mathop{\rm Lim}_{n\to\infty}\frac{b_{1-\varepsilon}(n)}n=a_-,
\qquad
\lim_{\varepsilon\downarrow0}\mathop{\rm Lim}_{n\to\infty}\frac{b_{1+\varepsilon}(n)}n=a_+ .
$$

For the first equality, every $a<a_-$ satisfies $\gamma(a)<1-\varepsilon$ for all sufficiently small $\varepsilon>0$, while every $a>a_-$ satisfies $\gamma(a)>1-\varepsilon$ for every $\varepsilon>0$. Apply the strict finite-order implications and take the endpoints. For the second equality use $\gamma(a)\le1$ to the left of $a_+$ and $\gamma(a)>1$ to its right. These iterated limits allow an arbitrarily small change of the multiplier before passing to the exact threshold.

## Amplifying a small SOS violation by changing the order

Use the finite analogue of the dual formula above on the Euclidean coefficient space of the normalized shifts. A dual matrix is feasible before trace normalization if it is PSD and annihilates the kernel of the wedge-to-polynomial map. Pushing it forward by the exterior square of a coefficient map preserves these two properties: the pullback of any vanishing quadric still vanishes on decomposable wedges. We use both the orthogonally normalized shifts, with commutator Gram $K$, and the raw Toeplitz coefficients, with wedge norm metric $`\mathop{\mathrm{diag}}\nolimits(w_iw_j)`$ and $w_i=n-|i|$.

Write $L_A=\tfrac12\log(1/(1-A))$ and $M_A=A/(2-A)=\tanh L_A$. Let $`L_*>1`$ be the unique solution of $`(L_*-1)^2=1-\tanh L_*`$, and set $`A_*=1-e^{-2L_*}`$. At $L=1$ the left side is smaller, while for large $L$ it is larger. On $(1,\infty)$ the two sides are respectively strictly increasing and strictly decreasing, giving a unique crossing. This threshold is approximately $0.93328608$ and is strictly above $0.93$. For the latter claim, $e^{8/3}>\sum_{k=0}^7(8/3)^k/k!>100/7$, so $L_{0.93}<4/3$. If $L_{0.93}>1$, its squared excess above one is less than $1/9<14/107=1-M_{0.93}$.

**Finite comparison.** Fix $1/2<A<A_*$ and put

$$
\theta=\frac{L_A}{2L_A-M_A},\qquad
\kappa=\tfrac12(1-\theta L_A),
\qquad
C_A=\frac{\sqrt2}{(1-A)^2}.
$$

Here $0<\theta<1$ since $L_A>\tanh L_A$. Also $\theta L_A<1$, by $L_A^2<2L_A-M_A$. This inequality is equivalent to $(L_A-1)^2<1-M_A$ when $L_A>1$ and follows directly from $M_A<L_A$ when $L_A\le1$.

There is an $n_0(A)$ such that for every $n\ge n_0(A)$ the following holds. Suppose $b/n\le A$ and $k$ is an integer with $1\le k<b$ and $k\le\kappa(n-b)$. Set

$$
E=\gamma_{n,b}-1+\kappa\frac{k}{n}-C_A\left(\frac{k}{n}\right)^{3/2}.
$$

If $E>0$, then $\gamma_{n-2k,b-k}\ge 1+E$.

**Proof.** The normalized commutator blocks have entries

$$
K_{(i,j),(p,q)}
=\frac{\min(i,j,n-i,n-j,p,q,n-p,n-q)}
{\sqrt{(n-i)(n-j)(n-p)(n-q)}}\quad
(i-j=p-q),
$$

where $(i,j)$ indexes $z_{+i,-j}$ and all indices are positive. Other commutator entries are zero. Let $P$ retain only labels with $|i|>k$. In each mixed offset block at most $k$ rows are lost, and every entry in one of those rows is at most $k/(n-b)^2$. Each block has at most $b$ rows. The Frobenius bound on each block gives

```math
\|K-PKP\|\le \frac{k\sqrt{2bk}}{(n-b)^2}
\le C_A(k/n)^{3/2}.
```

Indeed $P$ is the wedge projection induced by deleting coefficient labels. Project a normalized dual optimizer by $B\mapsto PBP$. This has trace at most one and satisfies Plücker orthogonality. If the right-hand estimate for $`\gamma_{n,b}-\|K-PKP\|`$ is positive, the projected optimizer has positive trace and can be renormalized. Hence the restricted threshold is at least $\gamma_{n,b}-C_A(k/n)^{3/2}$ whenever this lower bound is positive. In the stated situation it is positive since $E>0$ and $\kappa k/n<1$.

Use unscaled wedges $z_{ij}=x_i y_j-x_jy_i$ on the retained labels. Write $c=n-b$. Change the order to $n-2k$ and map $\pm i$ to $\pm(i-k)$. Both the diagonal weights $w_{\pm i}=n-i$ and the mixed commutator lengths $t_{ij}=\min(i,j,n-i,n-j)$ decrease by $k$. This uses $i,j>k$ and $c>k$, which hold by the assumptions. The commutator offset $i-j$ stays fixed, and for each pair in an offset block its raw Gram entry decreases by $k$, since $\min(t_{ij}-k,t_{pq}-k)=\min(t_{ij},t_{pq})-k$. Thus, writing $F'$ for the new Böttcher–Wenzel form after relabelling, the exact difference is

$$
\tfrac12(F_{n,b}|_P-F')=k\left[D(z)-k\sum_{i<j}z_{ij}^2\right],
\quad
D(z)=\sum_{i<j}(w_i+w_j)z_{ij}^2-\sum_d\left(\sum_{i-j=d}z_{+i,-j}\right)^2 .
$$

We claim that $D(z)-\kappa\sum_{i<j}(w_i+w_j)z_{ij}^2$ is SOS. To prove this, number each of the two sign families by their depths $r=n-i$ in the interval $[c,h]\cap\mathbb Z$, where $h=n-k-1$. Write $W_{rs}$ for mixed wedges, and $U_{r,r+\ell}$ and $V_{s,s+\ell}$ for same-sign wedges, with increasing depth order. The Plücker identity gives

$$
W_{rs}W_{r+\ell,s+\ell}
=W_{r,s+\ell}W_{r+\ell,s}+U_{r,r+\ell}V_{s,s+\ell}.
$$

Every off-diagonal product in a mixed sum on a fixed difference $s-r$ occurs once in the form on the left with $\ell>0$. The first product on the right runs once over all off-diagonal mixed products on fixed sums. Adding the unchanged diagonal terms yields

```math
\sum_d\left(\sum_{s-r=d}W_{rs}\right)^2
=
\sum_\sigma\left(\sum_{r+s=\sigma}W_{rs}\right)^2
+2\sum_{\ell\ge1}\left(\sum_rU_{r,r+\ell}\right)
                 \left(\sum_sV_{s,s+\ell}\right).
```

Apply the displayed identity to the fraction $\theta$ of the original square sum. For the remaining fraction, weighted Cauchy–Schwarz on each fixed-difference class bounds the mixed squares by

$$
L_n\sum_{r,s}(r+s)W_{rs}^2,\qquad
L_n=\frac{1}{2c}+\frac12\log\frac{n}{c}.
$$

Indeed, by swapping the signs if necessary, each class has $s=r+|d|$ and $\sum_r(2r+|d|)^{-1}\le L_n$. For a fixed sum $\sigma$, the ratio of the number of pairs $r+s=\sigma$ to $\sigma$ is at most $(h-c+1)/(h+c)$. Counting the pairs on either side of $\sigma=h+c$ gives this maximum. Thus the transferred mixed square sum is dominated by $M_n\sum_{rs}(r+s)W_{rs}^2$, where $M_n=(n-c)/(n+c-1)$. For the same-sign classes use $u^2+v^2-2uv=(u-v)^2$ and apply weighted Cauchy–Schwarz to each gap $\ell$. Its constant is

$$
\sum_{r=c}^{h-\ell}\frac{1}{2r+\ell}
\le L_n.
$$

Each use of Cauchy–Schwarz is the positive semidefiniteness of a diagonal quadratic form minus a rank-one form and yields a polynomial SOS. The combined bounds require only coefficients $(1-\theta)L_n+\theta M_n$ on the mixed wedges and $\theta L_n$ on the same-sign wedges. Uniformly in all admissible $b,k$, we have $L_n\le L_A+1/[2(1-A)n]$ and $M_n\le A/(2-A-1/n)$. Hence both coefficient upper limits are bounded by $(1-\theta)L_A+\theta M_A=\theta L_A$. For all sufficiently large $n$ both coefficients are at most $1-\kappa$, proving the claim.

Finally $k\le\kappa c$ and $w_i+w_j\ge2c$ imply that the difference $`\tfrac12(F_{n,b}|_P-F')`$ dominates $`\tfrac12\kappa k\sum_{i\lt j}(w_i+w_j)z_{ij}^2`$ in the SOS order. Moreover $w_i+w_j\ge (2/n)w_iw_j$. Take a trace-one dual optimizer $B_{\rm norm}$ on the retained normalized variables. Put $`T=\mathop{\mathrm{diag}}\nolimits\sqrt{w_iw_j}`$. In raw coordinates the dual is $B_{\rm raw}=T^{-1}B_{\rm norm}T^{-1}$, whose pairing with $T^2$ equals one. This change preserves Plücker orthogonality since $T$ is the exterior square of $`\mathop{\mathrm{diag}}\nolimits\sqrt{w_i}`$. The raw dual evaluates $\tfrac12 F'$ at most as

$$
1-\gamma_{n,b}+C_A(k/n)^{3/2}-\kappa k/n=-E.
$$

Let $\tau$ be its pairing with the new diagonal metric $`\mathop{\mathrm{diag}}\nolimits((w_i-k)(w_j-k))`$. This metric is positive definite and bounded by $T^2$, so $0<\tau\le1$. Dividing the raw dual by $\tau$ normalizes it for the new metric. Extend it by zero to any missing labels. Its value on $F'/2$ is at most $-E/\tau$, hence $\gamma_{n-2k,b-k}\ge1+E/\tau\ge1+E$.


### Conditional convergence at coefficient one

Suppose $`1/2\lt a\lt A_*`$ and $`\gamma(a)=1`$. Choose $`A`$ strictly between $`a`$ and $`A_*`$. For $b=\lfloor an\rfloor$ and $k=\lfloor\varepsilon n\rfloor$ with fixed $\varepsilon>0$, multiplier convergence gives $\gamma_{n,b}=1+o(1)$. Take $`\varepsilon<\min\{a/2,\kappa(1-A),(\kappa/(2C_A))^2\}`$. For this fixed choice, the integer conditions hold for all sufficiently large $n$, the new order tends to infinity, and $E\to\kappa\varepsilon-C_A\varepsilon^{3/2}>0$. Consequently the comparison applies, and multiplier convergence at the new orders gives

```math
\gamma\!\left(\frac{a-\varepsilon}{1-2\varepsilon}\right)
\ge 1+\kappa\varepsilon-C_A\varepsilon^{3/2}>1.
```

The new limiting ratio exceeds $a$ by $(2a-1)\varepsilon/(1-2\varepsilon)$. Given any $a<c<1$, choose a fixed $\varepsilon$ so small that the new limiting ratio is below $c$. The displayed inequality and monotonicity then give $\gamma(c)>1$. In particular if $`a_-\lt A_*`$, apply the result at $`a_-`$ to obtain $`a_-=a_+`$. Since $`a_-\le\liminf_n b_{\rm SOS}(n)/n`$, a lower limit strictly below $`A_*`$ guarantees convergence. Equivalently, if the lower and upper limits differ, both are at least $A_*$ and belong to the same positive-length level interval of $\gamma$.

## A non-SOS depth increment on a fixed proportional window

There is an obstruction to proving inter-order monotonicity by declaring every depth-shrink increment to be a sum of squares. It is already present for corner-supported matrices whose retained diagonal depths lie in a fixed proportional window bounded away from zero.

We use the continuum Hankel corner realization. For a fixed pair of finite real variable vectors $x$ and $y$, let $x^\sigma(u)$ and $y^\sigma(u)$, $`\sigma\in\{+,-\}`$, denote profiles on $(0,\infty)$ obtained by applying the same profile map linearly to the corresponding variables. Initially take them to be the bounded piecewise smooth profiles furnished by the truncated Laguerre construction, with common support inside a fixed compact interval $[c_0,C]$, $0<c_0<C$. The associated block operators are

```math
A_x=\begin{pmatrix}0&H_{x^-}\\H_{x^+}&0\end{pmatrix},
\qquad (H_fh)(s)=\int_0^\infty f(s+t)h(t)\,dt .
```

Choose the profiles so that the polynomial $\Phi(x,y)=F(A_x,A_y)/2$ is non-SOS. Such a choice follows directly from the finite-rank Laguerre lift of Zhu–Nie's corner obstruction and the closedness argument in the preceding fixed-ratio result. In particular only finitely many real variables are involved.

Write $Z_{\sigma,\tau}(p,q)=x^\sigma(p)y^\tau(q)-y^\sigma(p)x^\tau(q)$, and $W=Z_{+,-}$. For profiles supported in $[0,C]$ define the quartic

```math
\begin{aligned}
\mathcal D(x,y)={}&\frac12\sum_{\sigma,\tau\in\{+,-\}}
\int_0^\infty\int_0^\infty
(p+q)\,Z_{\sigma,\tau}(p,q)^2\,dp\,dq
\\ &-\int_{\mathbb R}
\left(\int_0^\infty W(u+d_+,u+d_-)\,du\right)^2\,dd ,
\end{aligned}
```

where $d_+=\max(d,0)$ and $d_-=\max(-d,0)$. The factor $1/2$ in the first line counts each exterior-product pair once. This quartic is the continuum depth increment.

For $t\ge0$ let $x_t^\sigma(p)=x^\sigma(p+t)$ and $y_t^\sigma(p)=y^\sigma(p+t)$ for $p>0$. The following exact identity holds coefficient by coefficient in the fixed variables.

**(D1)**

```math
\Phi(x,y)=\int_0^\infty \mathcal D(x_t,y_t)\,dt .
```

To verify the first term, the Hilbert–Schmidt inner product of Hankel operators is $`\langle H_f,H_g\rangle_{\rm HS}=\int_0^\infty p f(p)g(p)\,dp`$. The weighted exterior-product identity therefore gives

```math
\|A_x\|_{\rm HS}^2\|A_y\|_{\rm HS}^2-\langle A_x,A_y\rangle_{\rm HS}^2
=\frac12\sum_{\sigma,\tau}\int\!\!\int pq Z_{\sigma,\tau}(p,q)^2\,dp\,dq .
```

Apply $`pq=\int_0^{\min(p,q)}(p+q-2t)\,dt`$ and then substitute $p\mapsto p+t$, $q\mapsto q+t$. For the other term, the diagonal blocks of the commutator have kernels, up to sign and transposition,

```math
(s,v)\longmapsto\int_0^\infty W(s+r,v+r)\,dr.
```

Their squared Hilbert–Schmidt norms coincide. Setting $s=t+d_+$, $v=t+d_-$ shows that

```math
\frac12\|[A_x,A_y]\|_{\rm HS}^2
=\int_0^\infty\int_{\mathbb R}
\left(\int_0^\infty W(u+t+d_+,u+t+d_-)\,du\right)^2\,dd\,dt .
```

This proves (D1).

The polynomial $\mathcal D$ is continuous in the $L^2(0,C)$ norm of each coefficient profile, in the finite-dimensional coefficient space of quartics. Indeed, tensor products of two $L^2$ functions depend continuously on the factors in $L^2((0,C)^2)$. Multiplication by the bounded weight $p+q$ poses no problem. For the second term, put $`(KW)(d)=\int_0^\infty W(u+d_+,u+d_-)\,du`$. Cauchy–Schwarz along each diagonal yields

```math
\|KW\|_{L^2(\mathbb R)}^2\le C\|W\|_{L^2((0,C)^2)}^2.
```

Thus $\mathcal D(x_t,y_t)$ is also coefficientwise continuous in $t$, by continuity of translations in $L^2$ upon extending the profiles by zero. It vanishes for $t>C$.

All the quartics here vanish for $x=0$, $y=0$ and $x=y$. In their fixed finite variables, any SOS representation must use alternating bilinear forms, hence a positive semidefinite wedge Gram matrix. This is a closed convex cone of polynomials. Closedness follows because each wedge Gram diagonal is an isolated polynomial coefficient, and the PSD inequality bounds every off-diagonal entry by the geometric mean of two diagonals. If every $\mathcal D(x_t,y_t)$ were SOS, coefficientwise Riemann sums and closedness would make (D1) SOS, a contradiction. It follows that one $`t_*`$ gives a non-SOS polynomial $`\mathcal D(x_{t_*},y_{t_*})`$. The support of its profiles may reach zero. Trim each profile to $[\varepsilon,C]$. These trimmings converge in $L^2$ as $\varepsilon\downarrow0$, so continuity and closedness ensure that for some fixed $\varepsilon>0$ the trimmed polynomial is still non-SOS. This proves the existence of a non-SOS continuum depth increment with support in a fixed window $[c,C]$, $c>0$. The profiles can be kept bounded and piecewise smooth.

### Discrete consequence

For integer depths $1,\ldots,M$ on each side, define the discrete derivative by

**(D2)**

```math
D_M=\sum_{\{(\sigma,p),(\tau,q)\}}(p+q-1)z_{\sigma p,\tau q}^{\,2}
-\sum_{d\in\mathbb Z}
\left(\sum_{u\ge1} W_{u+d_+,u+d_-}\right)^2 ,
```

where the first sum runs over unordered distinct signed labels, out-of-range coefficients are zero and $W_{pq}=z_{+p,-q}$. The corner form $\Phi_M=F_M/2$ has the exact discrete decomposition

**(D3)**

$$
\Phi_M(x,y)=\sum_{t=0}^{M-1}D_{M-t}(x_{>t},y_{>t}).
$$

The notation $x_{>t}$ means deleting all depths at most $t$ and relabelling $p$ by $p-t$ on both sides. Indeed, the Hankel corner commutator has diagonal-pair kernel $\min(p,q,p',q')$. This equals the number of integer thresholds $t\ge0$ below all four depths. The weighted wedge coefficient $pq$ equals $\sum_{t=0}^{\min(p,q)-1}(p+q-2t-1)$.

For the fixed non-SOS continuum increment above, set $h=C/M$ and sample its profiles at $p h$, $1\le p\le M$. On this fixed variable space the restriction of $h^3 D_M$ to the sampled profiles converges coefficientwise to $\mathcal D$. The first term is a double Riemann sum with weight $ph+qh-h$. In the second term write the scaled square as

$$
h\sum_d\left(h\sum_{u\ge1}
W((u+d_+)h,(u+d_-)h)\right)^2 .
$$

For a real lag $s$, take $d=\lfloor s/h\rfloor$ and view the integrand as a step function in $s$. The inner sum converges to the corresponding integral for each fixed $s$, since the profiles are piecewise smooth with finitely many jumps. Equivalently this follows from dominated convergence on each $u$-cell, as the arguments differ from the limiting ones by at most $2h$. The lag step functions are uniformly bounded and supported in a common compact interval. Dominated convergence in $s$ establishes the claimed limit.

Consequently the sampled restriction is non-SOS for all sufficiently large $M$. Its only nonzero depths satisfy $p\ge\lceil c/h\rceil>1$ and $p\le M$. Consider Toeplitz order $n=2M$, so its two corner blocks are disjoint. Put $b=n-\lceil c/h\rceil$ and replace the matrix order by $n-2$, each retained signed magnitude $i=n-p$ by $i-1$ and each retained depth $p$ by $p-1$. The new bandwidth is $b-1$. Because all the retained depths exceeded $1$, the corner form difference under this relabelling is exactly $D_M$ by (D3). Hence along these orders the proposed positive-increment comparison

$$
F_{n,b}/2-F_{n-2,b-1}/2
$$

already has a non-SOS restriction to the specified corner variables. Moreover $b/n\to1-c/(2C)<1$. This is an obstruction to an SOS certificate for every increment of that particular inter-order comparison. It does not determine whether the SOS feasibility sets themselves are monotone or whether their critical bandwidth ratios converge.

## Scope of the convergence result

The two-window transfer gives a unique limiting multiplier for every fixed proportional bandwidth and every sequence of orders. It gives the exact bandwidth limit at each coefficient whose level set is a point. For the original coefficient, the left endpoint of any positive-length level set at height one is at least $`A_*`$. At $`A=A_*`$ the linear margin $\kappa$ vanishes. A proof that excludes such a level set, or a comparison that controls the finite test inside one, is still required for unconditional convergence. The increment obstruction rules out a universal SOS proof for the particular depth change used here.

The [exact finite checks](../code/toeplitz/verify_bandwidth_order_change.py) reproduce the coefficient comparison, the Plücker rearrangement and the discrete corner decomposition at small orders. The asymptotic assertions use the proofs above. The full-width problem and its established finite-order comparisons are due to László and to Zhu and Nie. [László, §5](https://arxiv.org/abs/1207.6372) · [Zhu and Nie, §§2 and 4](https://arxiv.org/pdf/2610.08980v3)

~~~sh
python code/toeplitz/verify_bandwidth_order_change.py
~~~
