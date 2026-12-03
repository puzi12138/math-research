# A fixed-bandwidth order comparison for the Toeplitz Böttcher–Wenzel form

**English** · [简体中文](toeplitz-fixed-band-order.zh-CN.md)

For real $n\times n$ Toeplitz matrices $X,Y$ with offsets $-b,\ldots,b$, write

```math
D_{n,b}=\|X\|_F^2\|Y\|_F^2-\langle X,Y\rangle_F^2,\qquad
\Phi_{n,b}=D_{n,b}-\tfrac12\|XY-YX\|_F^2 .
```

Let $b_{\rm SOS}(n)$ be the largest half-bandwidth for which $\Phi_{n,b}$ is a sum of squares of real polynomials in the diagonal coefficients. Setting coefficients to zero gives the same property at every smaller bandwidth. Write $P\succeq_{\rm SOS} Q$ if $P-Q$ is a polynomial sum of squares.

**Theorem.** Put $A_0=124/125$, $A_1=99201/100000$, $N_0=500000$ and $\kappa=3/2000$. For every $n\ge N_0$ and $b/n\le A_1$, comparison in the same raw coefficients gives

**(1)**

```math
\Phi_{n,b}-\Phi_{n-1,b}
\succeq_{\rm SOS}\kappa\sum_{-b\le i\lt j\le b}(2n-|i|-|j|)\,z_{ij}^{\,2},
\qquad z_{ij}=x_i y_j-x_jy_i .
```

In particular, SOS at order $n-1$ implies SOS at order $n$ at the same bandwidth throughout this range. If the bandwidth ratio $b_{\rm SOS}(n)/n$ fails to converge, its lower limit is at least $A_1>0.992$. Thus a lower limit at most $124/125$ guarantees convergence. These constants bound the region in which nonconvergence is possible. The value of the limiting bandwidth, and unconditional convergence at the original coefficient, remain open.

**Input from the continuum result.** Let $\gamma_{n,b}$ be the least $\lambda\ge0$ for which $\Phi_{n,b}+(\lambda-1)D_{n,b}$ is SOS. For every $b/n\to a<1$ with $n\to\infty$, the least multiplier converges to a continuous, nondecreasing function $\gamma(a)$. The set $`\{\gamma=1\}`$ is a nonempty closed interval $[a_-,a_+]\subset(4/5,1)$ and contains all accumulation points of $b_{\rm SOS}(n)/n$. The previously established condition for convergence was a lower limit strictly below approximately $0.93328608$. We use these results only to deduce the asymptotic conclusion from (1). [Prior continuum theorem](toeplitz-sos-bandwidth-limit.md)

## A fixed-bandwidth comparison between consecutive orders

Use the same raw Toeplitz coefficients at orders $n$ and $n-1$. Assume $0\le b\le n-2$, put $c=n-b$, and write $w_i=n-|i|$. For the nonzero offsets, use depths $r,s,R,S$ in $`I=\{c,\ldots,n-1\}`$. Let $W_{rs}$ be the wedge of the positive offset of depth $r$ with the negative offset of depth $s$. Let $U_{r,r+\ell}$ and $V_{s,s+\ell}$ be the positive-positive and negative-negative wedges in increasing depth order.

For two opposite shifts, their commutator is supported on the two ends of one output diagonal, with opposite signs. The end intervals have common length equal to the minimum of the two magnitudes and their two depths. On a fixed output diagonal the intervals at either end are nested, so half the Frobenius pairing is the smaller of the two lengths. Same-sign shifts commute. The raw commutator Gram has entries only between mixed pairs with $s-r=S-R$. On such a class, the entry at $(r,s),(R,S)$ is the minimum of the four depths and the four magnitudes. When the order decreases to $n-1$, the depths decrease by one and the magnitudes stay fixed. For $r\le R$ we also have $s\le S$, so the entry is $\min(\min(r,s), n-\max(R,S))$ at order $n$. It decreases by one exactly when $\min(r,s)+\max(R,S)\le n$. This sum is $r+S=R+s$, regardless of which sign has the smaller depths. The same criterion holds with the two pairs reversed. The diagonal wedge metric changes by $w_iw_j-(w_i-1)(w_j-1)=w_i+w_j-1$. Thus the exact polynomial identity is

**(F1)**

```math
\begin{aligned}
\Phi_{n,b}-\Phi_{n-1,b}
&=\sum_{i\lt j}(w_i+w_j-1)z_{ij}^2-Q,
\\ Q&=\sum_{\substack{r,s,R,S\in I\\s-r=S-R}}
\mathbf 1_{\{r+S\le n\}}W_{rs}W_{RS}.
\end{aligned}
```

The signed labels in the first sum include zero. Its commutator entries vanish at both orders.

Choose $\theta_\ell\in[0,1]$ for each integer $\ell\ge0$. For $\ell>0$, transfer the fraction $\theta_\ell$ of each off-diagonal product in $Q$ using

**(F2)**

$$
W_{rs}W_{r+\ell,s+\ell}
=W_{r,s+\ell}W_{r+\ell,s}
+U_{r,r+\ell}V_{s,s+\ell}.
$$

Split the diagonal terms between the first two sums below with fractions $1-\theta_0$ and $\theta_0$. The mixed products created by the transfer have fixed depth sum $\sigma=r+s+\ell\le n$, and each off-diagonal pair of that sum occurs once before accounting for the two orders of its factors. As a polynomial in the Toeplitz coefficients, $Q=Q_{\rm diff}+Q_{\rm sum}+Q_{\rm same}$, where

**(F3)**

```math
\begin{aligned}
Q_{\rm diff}
&=\sum_{\substack{r,s,R,S\in I\\s-r=S-R}}
(1-\theta_{|r-R|})\mathbf 1_{\{r+S\le n\}}W_{rs}W_{RS},
\\ Q_{\rm sum}
&=\sum_{\substack{r,s,R,S\in I\\r+s=R+S}}
\theta_{|r-R|}\mathbf 1_{\{r+s\le n\}}W_{rs}W_{RS},
\\ Q_{\rm same}
&=2\sum_{\ell\ge1}\theta_\ell
\sum_{\substack{r,r+\ell,s,s+\ell\in I\\r+s+\ell\le n}}
U_{r,r+\ell}V_{s,s+\ell}.
\end{aligned}
```

In (F3) divide each mixed matrix entry by $\sqrt{(r+s)(R+S)}$. Divide the entry joining the two same-sign wedges of gap $\ell$ by $\sqrt{(2r+\ell)(2s+\ell)}$. Dropping the indicators and extending the depths to every integer from $\lceil n/125\rceil$ to $n-1$ gives entrywise nonnegative comparison matrices for $b/n\le A_0$. A symmetric matrix dominated entrywise in absolute value by a nonnegative symmetric matrix has at most its operator norm, by applying the quadratic form to the absolute values of the coordinates. The fixed-gap rectangular block for the two sign families has norm at most $\theta_\ell L_\ell$ with $`L_\ell=\sum_{r:\,r,r+\ell\ {\rm retained}}(2r+\ell)^{-1}`$, by weighted Cauchy–Schwarz. It remains to control these coefficients and the sum of the two mixed matrices. All subsequent finite calculations concern these larger matrices.

## Finite upper bounds for the normalized matrices

Set $H=500$, $P=8$, $J=496$, $K=992$, $R=10^7$, and $T=10^4$.
Use half-open cells with indices

$$
j=\left\lfloor H|r-s|/n\right\rfloor,\qquad
k=\left\lfloor H(r+s)/n\right\rfloor-P .
$$

The depth constraints give $0\le j<J,\ j\le k<K-j$.
Indeed, the scaled difference is at most $(r+s)/n-2/125$ and strictly less than $2-(r+s)/n$.
Take $a_i=\lceil R/(P+i)\rceil$ and

```math
L(q)=\frac{1}{2R}\sum_{i=q}^{K-1-q}a_i\qquad(0\le q\lt J).
```

For a fixed nonnegative gap $\ell$ with cell $j=\lfloor H\ell/n\rfloor$, the normalized sum $L_\ell$ is at most $(1+2H/n)L(j)$. The admissible sum indices are $j,\ldots,K-1-j$. Within any such cell the raw sums $2r+\ell$ range along an integer sequence of step two, so there are at most $n/(2H)+1$ terms. Each reciprocal is at most $H/[n(P+i)]\le H a_i/(nR)$.

Define a nondecreasing step function $\Theta$ for scaled gaps. Its first breakpoint is $q=0$, its subsequent breakpoints follow $q\mapsto q+\lceil(q+P)/8\rceil$, and the breakpoint at $q$ sets the level

$$
\min\left(T,\left\lfloor\frac{T(199/200)}{L(q)}\right\rfloor\right)/T
$$

on the interval beginning at $q/H$. Stop at level one or when $q\ge J$. Put $\theta_\ell=\Theta(\ell/n)$ and denote the increase at each positive breakpoint by $\Delta_q$. Since $L(q)$ is nonincreasing, each same-sign coefficient $\theta_\ell L_\ell$ is at most $(1+2H/n)(199/200)$.

For an array $w$ that is positive on the valid cells and zero elsewhere, set $v_{rs}=w_{j,k}/\sqrt{r+s}$. Write $\Theta_{\max}$ for the last level. For the mixed matrix of equal differences, its row applied to $v$, divided by $(r+s)^{-1/2}$, is at most $(1+2H/n)(Aw)_{j,k}$, where

```math
(Aw)_{j,k}=
\frac{1}{2R}\sum_{i=0}^{K-1}
a_iw_{j,i}
\left(1-\Theta_{\max}
+\sum_q\Delta_q\mathbf1_{\{|i-k|\le 2q\}}\right).
```

The raw sums again have step two. The scaled gap is half the distance between the two scaled sums. If their cells satisfy $|i-k|\ge2q+1$, their gap exceeds $q/H$. The corresponding jump can then be omitted when bounding the residual coefficient $1-\Theta$ above.

For the mixed matrix of equal sums, the same row quotient is at most $(1+2H/n)(Bw)_{j,k}$, where

```math
(Bw)_{j,k}=
\frac{1}{2(P+k)}\sum_{i=0}^{J-1}w_{i,k}
\left(
2\Theta_{\max}
-\sum_q\Delta_q\left[
\mathbf1_{\{|i-j|\le2q-1\}}+\mathbf1_{\{i+j\le2q-2\}}
\right]
\right).
```

Split the target signed differences into two branches according to their sign relative to the source. The two branches can both include zero when taking the upper bound. Within each branch the absolute differences have step two. The scaled gap is half the distance between the two absolute differences on the same-sign branch and half their sum on the opposite-sign branch. The inequalities in the two indicators force the corresponding gap to be strictly below $q/H$. On either branch, counting each cell by $n/(2H)+1$ and using the lower bound $n(P+k)/H$ for the fixed raw sum gives the common factor.

## Exact comparison and the resulting margin

The companion program builds $\Theta$ and starts from the integer $2\cdot10^6$ on each valid cell. Each step replaces the array by $\lceil Aw\rceil+\lceil Bw\rceil$ on those cells. It uses prefix sums to evaluate the displayed expressions, with the denominators $2RT$ and $2T(P+k)$. The reciprocal rounding is upward, the transfer-level rounding is downward to enforce its same-sign bound, and each multiplication uses the exact levels and jumps obtained from that rounding.

After six steps the program obtains a positive array $w$. Its seventh step verifies
$\lceil Aw\rceil+\lceil Bw\rceil\le(497/500)w$ on all 246512 valid cells. There are 21 positive jump breakpoints. The program `verify_gap_schur.py` runs with ordinary Python and no external packages.

For each $n\ge500000$, both normalized block bounds are below $499/500$, since

```math
(1+2H/n)\max\{199/200,497/500\}<499/500.
```

For the symmetric, nonnegative mixed matrix $M$, the row inequality gives $Mv\le(499/500)v$ with $v>0$. The Schur bound follows by applying $2|x_i x_j|\le(v_j/v_i)x_i^2+(v_i/v_j)x_j^2$ to its quadratic form. The same-sign estimate is already an SOS inequality.

## A margin at the endpoint

The finite array also applies just beyond $A_0$. This lets us treat equality in the condition on the lower limit. Set

$$
p=1/125,\qquad q=799/100000,\qquad
\rho=(1-p)/(1-q)=99200/99201 .
$$

Suppose $b/n\le A_1=1-q$. Replace each scaled nonzero depth $x=r/n$ by $x'=\rho x+1-\rho$. The possible depths now belong to $[p,1)$. Define the cells from the new depths and take $\theta_\ell=\Theta(\rho\ell/n)$. Affine change preserves equal differences, equal sums and the identities that express the gap as half the distance of the two signed differences or the two sums. Each cell on each branch has at most $n/(2\rho H)+1$ entries, since the step in the transformed sum or signed difference is $2\rho/n$.

For $x\ge q$ the inequality $x'/x\le p/q$ bounds every reciprocal of a true sum by $p/q$ times the reciprocal of the transformed sum. Keep the factor $1/\sqrt{r+s}$ in the Schur vector and use the new cells for $w$. The two grid estimates above then hold with $1+2H/n$ replaced by $(p/q)(1/\rho+2H/n)$. The mixed and same-sign blocks in (F3) consequently have norm at most

$$
\frac{199}{200}\frac pq\left(\frac1\rho+\frac{1000}{500000}\right)
=\frac{98902403}{99076000}.
$$

The $-1$ in the wedge metric change in (F1) costs at most $1/(2qn)\le1/7990$ after normalization by $w_i+w_j$. The available coefficient is therefore at least

$$
1-\frac{98902403}{99076000}-\frac1{7990}
=\frac{161197}{99076000}>\frac3{2000}.
$$

The central label has only its diagonal metric term. Subtracting the right side of (1) leaves a positive semidefinite Gram after (F2), which proves (1).

## From consecutive orders to the limit

For fixed $b$, abbreviate $\Phi_{j,b}$ and $D_{j,b}$ by $\Phi_j,D_j$. Orthogonality of the raw Toeplitz shifts gives $D_j=\sum_{i<l}(j-|i|)(j-|l|)z_{il}^2$. Let $n>m\ge N_0$ and $b/m\le A_1$. At order $j$, the coefficient in the sum on the right of (1) exceeds the coefficient of $D_j-D_{j-1}$ by one. Summing (1) thus gives

**(2)**

$$
\Phi_n-\Phi_m\succeq_{\rm SOS}\kappa(D_n-D_m)
\succeq_{\rm SOS}\delta D_n,\qquad
\delta=\kappa[1-(m/n)^2].
$$

Indeed $(m-|i|)/(n-|i|)\le m/n$ for every retained offset. Put $`t=\max\{1,\gamma_{m,b}\}`$. The identity

$$
\begin{aligned}
\Phi_n+(t-\delta-1)D_n
={}&[\Phi_m+(t-1)D_m]+[\Phi_n-\Phi_m-\delta D_n]\\
 &+(t-1)(D_n-D_m)
\end{aligned}
$$

expresses the left side as a sum of three SOS polynomials. Hence $`\gamma_{n,b}\le\max\{1,\gamma_{m,b}\}-\delta`$.

Take $0<a<s\le A_1$, $b=\lfloor an\rfloor$ and $m=\lceil an/s\rceil$, so $b/m\le s$. Passing to the multiplier limits at both sequences of orders gives, whenever $\gamma(a)\ge1$,

**(3)**

$$
\gamma(s)\ge\gamma(a)+\kappa[1-(a/s)^2].
$$

The right side exceeds one, which forces the maximum at the smaller order in the limiting inequality to be $\gamma(s)$. If $\gamma(a)=1$ at any $a<A_1$, (3) and monotonicity give $\gamma(s)>1$ for every $a<s<1$. In particular a positive-length unit level interval must have $a_-\ge A_1$. Since $a_-\le\liminf_n b_{\rm SOS}(n)/n$, a lower limit strictly below $A_1$, including equality to $124/125$, forces $a_-=a_+$ and convergence.

Unconditional convergence remains open. The companion notes derive necessary conditions for a positive-length interval where the limiting multiplier equals one. [Rank and variation of dual tests](toeplitz-unit-level-duals.md) · [Trace-norm compactness](toeplitz-dual-compactness.md)

Run the following commands from the repository root with Python's assertions enabled. The first certificate uses the standard library. The second independently checks all grid cells by direct kernel multiplication with NumPy integers and verifies that the intermediate arithmetic stays in range. [Standard-library certificate](../code/toeplitz/verify_gap_schur.py) · [Independent matrix check](../code/toeplitz/recheck_gap_schur_matrix.py)

```sh
python code/toeplitz/verify_gap_schur.py
python code/toeplitz/recheck_gap_schur_matrix.py
```
