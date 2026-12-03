# Trace-norm compactness for near-optimal Toeplitz SOS duals

**English** · [简体中文](toeplitz-dual-compactness.zh-CN.md)

Let $b_{\rm SOS}(n)$ denote the largest half-bandwidth at which the real Toeplitz Böttcher–Wenzel polynomial is a sum of squares. If $n\to\infty$ and $b/n\to a<1$, the least SOS multiplier tends to a continuous nondecreasing function $\gamma(a)$. The original coefficient corresponds to multiplier one. The limit of $b_{\rm SOS}(n)/n$ follows if the set $`\{a:\gamma(a)=1\}`$ is a single point. [Continuum variational theorem](toeplitz-sos-bandwidth-limit.md)

**Main result.** For each $a<1$ with $\gamma(a)\ge1$, every maximizing sequence of positive trace-one Plücker duals for the continuous problem is relatively compact in trace norm. In particular the supremum is attained. At any hypothetical unit-level interval this gives an exact necessary condition on an optimizer: its projected coupling to every single direction in the added band must vanish. The finite-order duals also have a compactness property after applying the two interpolation maps of the variational theorem.

All compactness and strict-gap assertions below are analytic. The uniform positive constant for simple wedges used in the extension formula is proved in the companion note. [Support, rank and variation of the dual tests](toeplitz-unit-level-duals.md)

## Trace-class attainment of the continuum SOS multiplier

For each $0<a<1$ with $\gamma(a)\ge1$, maximizing sequences of finite-dimensional real Plücker duals are relatively compact in trace norm. The continuum multiplier is therefore attained by a positive trace-class Plücker dual. The argument first estimates the multiplier for complex profiles viewed as a real coefficient space.

### Real SOS for complex coefficient profiles

Fix $0<a<1$, let $c=1-a$, and use depths $p=1-|s|\in[c,1]$ with two sign families. The coefficient space $\mathcal H_a^{\mathbb C}$ consists of complex $L^2$ profiles with the real part of its complex inner product. Define $T(x)$ on complex $L^2(0,1)$ by the kernel $x(r-t)/\sqrt{1-|r-t|}$. Let $\gamma_{\mathbb C}(a)$ be the least multiplier for which

```math
\lambda\|x\wedge_{\mathbb R}y\|^2-\tfrac12\|[T(x),T(y)]\|_{\rm HS}^2
```

is a real SOS on each finite-dimensional real coefficient subspace. Define the corresponding real coefficient multiplier $\gamma(a)$ by restricting the profiles to $L^2([-a,a];\mathbb R)$. The complex coefficient problem satisfies the following uniform bound.

```math
\frac{\gamma_{\mathbb C}(a)}2
\le u(a):=\max\{4(1-\sqrt{3/5}),\,\log(5/2),\,1-(1-a)^2\}<1.
```

In mixed wedges the scalar commutator kernel at fixed $q-p=q'-p'$ is

$$
h(p,q,p',q')=
\frac{\min(p,q,p',q',1-p,1-q,1-p',1-q')}{\sqrt{pqp'q'}} .
$$

Indeed the two opposite-sign shifts give two end intervals of equal length and opposite signs, as in the real problem. The two lengths contribute the factor two canceled by the half in the polynomial, and a complex inner product places a conjugate on the second wedge. Let $`\alpha,\beta\in\{0,1\}`$ be real and imaginary colors of the sign-positive and sign-negative labels. Write $W_{\alpha\beta}(p,q)$ for the corresponding real mixed wedge. The complex mixed wedge is $\sum_{\alpha,\beta}i^{\alpha+\beta}W_{\alpha\beta}(p,q)$. The coefficient matrix on the natural mixed colors is therefore $`A_{\alpha\beta,\gamma\delta}=\mathop{\mathrm{Re}}\nolimits(i^{\alpha+\beta-\gamma-\delta})`$. In the order $(00,01,10,11)$ it has eigenvalue two on the span of $(1,0,0,-1)$ and $(0,1,1,0)$ and vanishes on the orthogonal complement.

Take $R>1$. In the natural mixed kernel, orient pairs so $p'=p+\ell$, $q'=q+\ell$, $\ell>0$. Apply the real Plücker identity to all the terms with $\ell\ge(R-1)\max(p,q)$. This exchanges the two negative labels in the mixed product and produces a product of two same-sign wedges, one from each sign. The identity is valid for the colored real coordinates. The diagonal set $\ell=0$ has measure zero within these fiber integrals. We may first integrate the identity for bounded coefficient profiles. The boundedness estimates below then extend the equality of the quadratic forms on decomposable wedges to all $L^2$ profiles by density.

For the natural mixed terms kept in place, use $v=\max(p,q)$ on each fixed-difference fiber. The scalar kernel is at most $1/\max(v,v')$. For instance if $q\ge p$ and $q'\ge q$, then $p/p'\le q/q'$ and the numerator is at most $p$, giving this bound. The kept entries have $v/R<v'<Rv$. The Schur weight $v^{-1/2}$ yields the bound $4(1-R^{-1/2})$ for this scalar operator, since the integrals below and above $v$ each give $2(1-R^{-1/2})$. With the color matrix, the operator bound is $2\cdot 4(1-R^{-1/2})$.

The transferred mixed entries have equal depth sum $\sigma$. Index a receiving wedge by its positive depth $s$ and write the other depth as $\sigma-s$. An entry on positive depths $s,t$ is bounded by

$$
\frac{\min(s,t,\sigma-s,\sigma-t)}{\sqrt{s(\sigma-s)t(\sigma-t)}} .
$$

The permutation of depth variables changes the fixed-difference integrals into fixed-sum integrals with Jacobian one. The positivity of this bound allows us to drop the far restriction in estimating row sums. The Schur weight $\sqrt{s(\sigma-s)}$ gives a row sum at most $1-c^2$. Indeed the numerator has integral $s(\sigma-s)$ over $0<t<\sigma$. Partners must have $c\le t\le\sigma-c$ and $c\le s\le\sigma-c$, so omitting the two endpoint intervals removes exactly $c^2$. Also $s,\sigma-s\le1$.

The corresponding color coefficient, now ordered by row $(\alpha,\delta)$ and column $(\gamma,\beta)$, is $`\mathop{\mathrm{Re}}\nolimits(i^{(\alpha-\delta)-(\gamma-\beta)})`$. It has eigenvalue two on the span of $(1,0,0,1)$ and $(0,-1,1,0)$ and vanishes on the complement. This span is orthogonal to the range of the original natural mixed color matrix. Thus the two contributions on mixed wedges combine by the maximum of their operator bounds.

The same-sign cross term has fixed gap $\ell$ and indices $p,q$ on opposite signs. Its scalar kernel is bounded by $\min(p,q)/\sqrt{p(p+\ell)q(q+\ell)}$ on $p,q\le\ell/(R-1)$. In the corresponding symmetric Gram there are both off-diagonal blocks, which absorb the factor two from orienting the old mixed pair by $\ell>0$. The Schur weight is $\sqrt{p/(p+\ell)}$. After scaling $t=p/\ell$ and writing $U=1/(R-1)$, the weighted row sum is bounded by

$$
1-\log(1+t)/t+\log(1+U)-\log(1+t)\le\log(1+U).
$$

The inequality follows from $\log(1+t)(1+1/t)\ge1$. The cross color coefficient, on row $(\alpha,\gamma)$ and column $(\beta,\delta)$, is $`\mathop{\mathrm{Re}}\nolimits(i^{(\alpha-\gamma)+(\beta-\delta)})`$. It is the difference of the rank-one outer products of the two orthogonal real and imaginary color vectors of squared norm two, so its norm is two. The block operator on the two same-sign spaces has norm at most $2\log(R/(R-1))$. The change to coordinates $(p,\ell)$ in each same-sign wedge also has Jacobian one. These estimates apply to the normalized wedge spaces, with each same-sign pair oriented by its increasing depths.

The resulting quadratic form on wedges represents the commutator polynomial on every decomposable real wedge. Its restriction to each finite coefficient subspace is a real Gram representation of that polynomial. The three bounds, applied to the orthogonal color and sign spaces, dominate its top eigenvalue. Taking $R=5/3$ and subtracting this representation from the scalar wedge norm proves the displayed estimate. The inequalities $4(1-\sqrt{3/5})<1$ and $\log(5/2)<1$ follow from $3/5>9/16$ and $5/2<e$.

The same proof gives a gap uniform in $a$ even as $a$ approaches one. In the receiving fixed-sum block let $x=s/\sigma$, $y=t/\sigma$. For $x<y$ the transfer condition implies $y-x\ge(R-1)\max(x,1-y)\ge(R-1)(1-y+x)/2$. Thus for $R=5/3$ only $|x-y|\ge1/4$ is transferred. The full weighted numerator in scaled variables is $x(1-x)$. By reflection take $x\le1/2$. If $x\le3/8$, the omitted interval $[x,x+1/4]$ contributes $x/4$. If $3/8\le x\le1/2$, the omitted interval $[x-1/4,x]$ contributes $x/4-1/32$. Both contributions are at least $x(1-x)/4$, the second since $x^2\ge1/8$. The receiving scalar bound is therefore at most $3/4$. In particular

```math
\sup_{0\lt a<1}\frac{\gamma_{\mathbb C}(a)}2
\le u_*=\max\{4(1-\sqrt{3/5}),\log(5/2),3/4\}<1.
```

### Trace-norm compactness at multipliers at least one

**Theorem.** Fix $0<a<1$ with $\lambda=\gamma(a)\ge1$. For each $j$, let $B_j$ be a positive trace-one operator on the real wedge of a finite coefficient subspace of $V_a=L^2([-a,a];\mathbb R)$. Suppose it is a Plücker dual, meaning it annihilates every real symmetric Gram relation on that subspace whose quadratic form vanishes on all decomposable wedges. Extend $B_j$ by zero to $\bigwedge^2 V_a$. If its objectives $`\mathop{\mathrm{tr}}\nolimits(B_jC_a)`$ tend to $\lambda$, where $C_a$ is the real commutator Gram, the sequence is relatively compact in trace norm. Every accumulation point is a positive trace-class operator of trace one that annihilates all bounded symmetric wedge relations on $V_a$ and has commutator objective $\lambda$.

**Proof.** Fix $a<A<1$ and temporarily fix any $a<a'<A$. Let $\lambda'=\gamma(a')$ and $\mu=\gamma_{\mathbb C}(a')/2$. The complex bound gives $\mu\le u(A)<1$, with $u(A)$ independent of $a'$. Choose an even coefficient cutoff $0\le\zeta\le1$ supported inside $(-a',a')$, equal to one on $[-a,a]$. Work on a coefficient circle of length $L>4a'$, representing $V_a$ by zero extension. Let $\widehat C_\zeta$ be the complex commutator Gram on the antisymmetric complex tensor, with a factor $\zeta$ in each of its four coefficient variables. It is specified by the continuous, real kernel function $H(s,t,u)=K_\zeta(s,t,u,s+t-u)$ on three circle variables, with the last argument taken modulo $L$. Here $K_\zeta$ is the pointwise tensor kernel expressing the commutator Gram along the fixed signed-sum constraint. The circle sum agrees with the ordinary sum on the support of the cutoff, because $|s+t-u-v|\le4a'<L$ there.

For clarity, put $\omega(s)=1-|s|$ and set $\sigma(s,t)$ equal to $1$ for $s>0>t$, to $-1$ for $t>0>s$, and to zero otherwise. In the unitary embedding of real wedges as antisymmetric tensors the uncut kernel is

```math
K(s,t,u,v)=
\frac{\sigma(s,t)\sigma(u,v)\min_{x\in\{s,t,u,v\}}\{|x|,1-|x|\}}
{2\sqrt{\omega(s)\omega(t)\omega(u)\omega(v)}}.
```

Multiplying by $\zeta$ in each variable and extending by zero gives $K_\zeta$. The numerator vanishes at sign changes and the denominator is bounded away from zero on the cutoff support. Choose $\zeta$ continuous, so the resulting periodic kernel is continuous.

Approximate $H$ uniformly by real trigonometric polynomials on the three-dimensional torus, for instance by convolution with product Fejér kernels. A uniform kernel error $\epsilon$ gives operator norm error at most $L\epsilon$ on the tensor by a Schur bound along the fixed-sum fibers. For a trigonometric polynomial, the tensor Fourier matrix at row $(i,j)$ and column $(k,l)$ depends only on the frequencies $i-l,j-l,k-l$, since the fourth argument is $s+t-u$. In particular, its entries vanish unless all four indices differ by a bounded amount depending only on the approximant. We can take the approximating operators self-adjoint and real by symmetrizing. We can also compress to the antisymmetric tensors. Both operations preserve a finite bound on the differences of all four indices.

Let $\eta_0,\eta_1$ be even nonnegative Lipschitz functions on $\mathbb R$ with $\eta_0^4+\eta_1^4=1$, $\eta_0$ supported inside $[-2,2]$, and $\eta_1$ vanishing on $[-1,1]$. For integer frequency $k$ let $L_{\nu,N}$ multiply its Fourier coefficient by $\eta_\nu(k/N)$ and let $P_+$ project to strictly positive frequencies. For real $f\in V_a$, set

```math
E_{0,N} f=\zeta L_{0,N}f,\qquad
E_{1,N} f=\sqrt2\,\zeta P_+ L_{1,N}f .
```

The second target is $\mathcal H_{a'}^{\mathbb C}$ viewed as a real space. The first target is $V_{a'}$. Both maps are real linear, and $E_{0,N}$ has finite rank. Put $R_{\nu,N}=\bigwedge_{\mathbb R}^2 E_{\nu,N}$. The uncut second map has the same norm on each real vector as $L_{1,N}$, since the positive and negative Fourier norms agree and the zeroth coefficient vanishes. Multiplication by the cutoff only reduces norms. Tensor monotonicity for positive operators and $\sum_\nu \eta_\nu(i/N)^2\eta_\nu(j/N)^2\le1$ give

$$
\sum_{\nu=0}^1 R_{\nu,N}^*R_{\nu,N}\preceq I .
$$

For a trigonometric polynomial approximant, if a Fourier matrix coefficient is nonzero, its four indices differ by a bounded amount. The factor

$$
\sum_{\nu=0}^1
\eta_\nu(i/N)\eta_\nu(j/N)\eta_\nu(k/N)\eta_\nu(l/N)
$$

is then $1+o(1)$ uniformly as $N\to\infty$, by the Lipschitz property and the fourth-power identity at a single frequency. The row and column widths are bounded for each approximant, so this factor produces an $o(1)$ error in operator norm for that approximant. In the high term all indices have magnitude greater than $N$. For large $N$ they therefore have the same sign. The positive and negative blocks give equal quadratic values on real tensors, since the approximant is real and self-adjoint. To identify the high term on all wedge vectors, let $\rho$ map the real wedge of the realified complex coefficient space into its complex wedge by $\rho(u\wedge_{\mathbb R}v)=u\wedge_{\mathbb C}v$. This real-linear map has norm at most $\sqrt2$. Indeed, for a complex orthonormal basis $(e_j)$ use the real orthonormal basis consisting of $(e_j,ie_j)$. Each distinct index pair contributes four real coordinates, whose maps to the complex wedge coordinate have coefficients $1,i,i,-1$. The pairs $e_j,ie_j$ map to zero. In the identification of each wedge with its antisymmetric tensor space, on all real wedge vectors $z$ we have

$$
\rho R_{1,N}z=2(\zeta P_+L_{1,N}\otimes\zeta P_+L_{1,N})z .
$$

This holds first on decomposable wedges and then by real linearity and continuity. The commutator on the realified complex coefficient space factors through $\rho$ because the complex commutator is complex bilinear. The standard complex wedge commutator Gram has the kernel underlying $\widehat C_\zeta$. The displayed factor two consequently gives a factor four in its pulled-back energy. Taking one half of this energy gives the two equal sign contributions. Here the cutoffs in the displayed map are already included in $\widehat C_\zeta$ when the energy is evaluated on the circle.

These assertions first apply to the polynomial approximant. The uniform approximation and the Schur estimate, together with the bounded Fourier multipliers, transfer them to the actual kernel. Consequently for some $e_N\to0$ on the real wedge of $V_a$ we have

```math
\left\|C_a-R_{0,N}^*C_{a'}R_{0,N}
-\tfrac12 R_{1,N}^*C_{a',\mathbb C}R_{1,N}\right\|\le e_N .
```

Here $C_{a',\mathbb C}$ is the commutator Gram on the real wedge of the realified complex coefficient space. For fixed $a'$ and cutoff the error $e_N\to0$ is uniform on the unit sphere of the real wedge of $V_a$.

Every finite-dimensional test $B_j$ pushes to a positive dual on each finite-dimensional real image of its coefficient subspace under $E_{\nu,N}$. Even in the complex target this is a real coefficient space. Its Plücker relation pulls back to a relation on the original real subspace, since the real exterior square sends decomposable wedges to decomposable wedges. The finite-dimensional SOS condition thus bounds its trace pairing with the corresponding target commutator Gram by the target multiplier times its trace. Write $`t_{j,N}=\mathop{\mathrm{tr}}\nolimits(B_jR_{0,N}^*R_{0,N})`$. The window norm and Gram estimates imply

```math
\mathop{\mathrm{tr}}\nolimits(B_jC_a)\le \lambda' t_{j,N}+\mu(1-t_{j,N})+e_N .
```

Let $P_N$ be a finite-rank wedge projection containing the range of $R_{0,N}^*$, so $R_{0,N}^*R_{0,N}\preceq P_N$. Taking the upper limit of the mass outside $P_N$ gives

```math
\limsup_{j\to\infty}\mathop{\mathrm{tr}}\nolimits(B_j(I-P_N))
\le \frac{\lambda'-\lambda+e_N}{\lambda'-\mu}.
```

The denominator is at least $\lambda-u(A)>0$. By the continuity of the real multiplier, first choose $a'\downarrow a$ so that $\lambda'-\lambda$ is as small as required. Keeping this $a'$ fixed, choose $N$ to make $e_N$ small. The mass outside a suitable finite-rank projection is therefore arbitrarily small in upper limit. For positive trace-one operators the factorization through the square root shows

```math
\|B_j-P_NB_jP_N\|_1\le2\sqrt{\mathop{\mathrm{tr}}\nolimits(B_j(I-P_N))}.
```

The finite-dimensional compressions are relatively compact. The arbitrarily small tail bound and completeness of the trace class give relative trace-norm compactness of the sequence. The trace, positivity, the annihilation of each bounded Plücker relation, and the objective pass to a trace-norm limit. A bounded relation restricts to a relation on each finite coefficient subspace used by the tests, which verifies the stated annihilation condition. Taking a maximizing sequence gives attainment.

The same conclusion applies to sequences of positive trace-one trace-class duals annihilating all bounded symmetric wedge relations. Compress each test by the exterior square of an orthogonal projection onto a finite coefficient subspace. The compression is still feasible before trace normalization, because a vanishing quadric pulls back along that projection. For any fixed test these compressions on an increasing dense family of subspaces converge in trace norm, and their traces tend to one. For a sequence, choose such a compression separately for each test with normalized error tending to zero, then apply the finite-dimensional-test conclusion. This compactness result leaves open whether the attaining dual can obey all extension inequalities on a positive-length interval where $\gamma=1$.

## One-direction extension of a trace-class optimizer

Let $0<a<b<1$, put $U=V_a$, and choose a unit $e\in V_b\ominus U$. Write $X=\bigwedge^2 U$. Identify $\bigwedge^2(U\oplus\mathbb Re)=X\oplus U$ using $u\mapsto u\wedge e$ for the second summand. Let $C$ be the compression of the bounded commutator Gram at $b$ to this wedge space, with blocks indexed by $0,e$. Set $H=I_U-C_{ee}$. The uniform bound on decomposable wedges at $b$ gives $H\succeq\eta_b I_U$ for some $\eta_b>0$, since every $u\wedge e$ is decomposable.

A positive trace-class operator on a wedge space is dual feasible if all its finite coefficient compressions annihilate the Plücker relations. This is equivalent to annihilating every bounded self-adjoint vanishing quadric in the trace pairing. In fact, take increasing finite-dimensional coefficient spaces with dense union and let $P_n$ be the induced wedge projections. For trace-class $M$, $P_n M P_n\to M$ in trace norm by finite-rank approximation and strong convergence of $P_n$ to the identity. The compression of any bounded vanishing quadric is a finite-dimensional vanishing quadric. For the converse, extend a vanishing quadric on a finite coefficient space by zero to the full wedge space. Its value on $x\wedge y$ is the value on the exterior product of the two coefficient projections, so it still vanishes.

Fix a dual-feasible trace-class $B$ on $X$ and set $`\delta(B)=\mathop{\mathrm{tr}}\nolimits((I_X-C_{00})B)`$. For $R:U\to X$, put

```math
(\mathop{\mathrm{Alt}}\nolimits R)(u,v,w)
=\langle u\wedge v,Rw\rangle-\langle u\wedge w,Rv\rangle
+\langle v\wedge w,Ru\rangle .
```

Take a Hilbert–Schmidt map $Y:U\to(\ker B)^\perp$ satisfying

```math
\mathop{\mathrm{Alt}}\nolimits(B^{1/2}YH^{-1/2})=0 .
```

Write $\mathcal K_B$ for its solution space and $\Pi_{\mathcal K_B}$ for the associated orthogonal projection. Closedness follows from convergence in operator norm under Hilbert–Schmidt convergence. Over all dual-feasible trace-class extensions $M$ on $X\oplus U$ with leading block $B$, the minimum of $`\mathop{\mathrm{tr}}\nolimits((I-C)M)`$ is

```math
\delta(B)-
\left\|\Pi_{\mathcal K_B}\bigl(B^{1/2}C_{0e}H^{-1/2}\bigr)\right\|_{\rm HS}^{\,2}.
```

To prove this, write an extension in blocks as $`M=\bigl(\begin{smallmatrix}B&R\\R^*&E\end{smallmatrix}\bigr)`$. If $M\succeq0$, positivity gives $`|\langle v,Ru\rangle|^2\le\|B^{1/2}v\|^2\langle u,Eu\rangle`$. For each $u$ the resulting bounded functional of $B^{1/2}v$ on $`\mathop{\mathrm{ran}}\nolimits B^{1/2}`$ extends to $(\ker B)^\perp$, where it is represented by a unique $Tu$. These representatives define a linear map with $R=B^{1/2}T$ and $T^*T\preceq E$. Since $E$ is positive trace class, $T$ is Hilbert–Schmidt and $D=E-T^*T$ is positive trace class. Conversely, any Hilbert–Schmidt $T:U\to(\ker B)^\perp$ and positive trace-class $D$ give a positive trace-class extension with $R=B^{1/2}T$ and $E=T^*T+D$. This follows by factoring the extension with $D=0$ as the Gram of the row operator $(B^{1/2},T)$.

In a finite coefficient space inside $U\oplus\mathbb Re$ containing $e$, the new Plücker relations have one index along $e$. Their only condition on these blocks is $`\mathop{\mathrm{Alt}}\nolimits R=0`$. Every finite coefficient space is contained in one obtained by adjoining $e$ to a finite subspace of $U$, so the equivalence of the finite and bounded tests above gives dual feasibility precisely under that condition. Set $Y=TH^{1/2}$ and $A=B^{1/2}C_{0e}H^{-1/2}$. The trace pairing becomes

```math
\delta(B)+\|Y\|_{\rm HS}^2-2\langle A,Y\rangle_{\rm HS}
+\mathop{\mathrm{tr}}\nolimits(HD),\qquad Y\in\mathcal K_B,\quad D\succeq0 .
```

It attains its minimum at $Y=\Pi_{\mathcal K_B}A$ and $D=0$.

A strictly negative minimum gives a finite-dimensional witness. Compress the minimizing $M$ to wedges of increasing finite coefficient spaces inside $U\oplus\mathbb Re$ containing $e$. The compressions remain dual feasible and converge in trace norm, so the pairing with $I-C$ is strictly negative for some compression. Conversely, a finite-dimensional witness on $U\oplus\mathbb Re$ extends by zero to a trace-class test there. Its leading block is a feasible old $B$ and the minimum for that $B$ is strictly negative. Thus the coefficient-one form fails to be SOS on some finite subspace of this one-direction extension if and only if some old $B$ gives a strictly negative minimum.

Now take $\gamma(a)=1$ and let $B$ be a trace-one optimizer guaranteed by trace-class attainment. Then $\delta(B)=0$. For any added direction $e$, a nonzero $\Pi_{\mathcal K_B}(B^{1/2}C_{0e}H^{-1/2})$ gives a strictly negative finite test at coefficient one and hence $\gamma(b)>1$. Consequently a plateau with $\gamma(a)=\gamma(b)=1$ requires this coupling to vanish for every such $e$ and every old optimizer. Whether a suitable $e$ always yields nonzero coupling remains open.

### Limits of finite-order duals on a unit-level interval

Suppose $0<a<a'<1$, $\gamma(a)=\gamma(a')=1$, and $b_n/n\to a$. Let $B_n$ be any trace-one normalized discrete Plücker duals with $`\mathop{\mathrm{tr}}\nolimits(B_n C_n)\to1`$, where $C_n$ is the discrete commutator Gram on wedges. Choose the real cutoff $0\le\zeta\le1$, supported inside $(-a',a')$ and equal to one on a neighborhood of $[-a,a]$. Use the two real windows of the continuum multiplier proof, with Schwartz kernels $\phi_0,\phi_1$. Their coefficient maps and exterior maps are

```math
E_{\nu,n}u(s)=\sqrt n\,\zeta(s)
\sum_{|i|\le b_n}(-1)^{\nu i}u_i\phi_\nu(ns-i),
\qquad
R_{\nu,n}=\bigwedge^2 E_{\nu,n},\qquad \nu=0,1.
```

By the established window comparison, $\sum_\nu R_{\nu,n}^* R_{\nu,n}\preceq I$ and $`\|C_n-\sum_\nu R_{\nu,n}^* C_{a'}R_{\nu,n}\|\to0`$. Put $B_{\nu,n}=R_{\nu,n}B_nR_{\nu,n}^*$, which are finite-rank feasible duals on the larger continuum wedge space, before trace normalization. Their traces $t_{\nu,n}$ and objectives $`m_{\nu,n}=\mathop{\mathrm{tr}}\nolimits(B_{\nu,n}C_{a'})`$ obey

$$
0\le m_{\nu,n}\le t_{\nu,n},\qquad
\sum_\nu m_{\nu,n}\longrightarrow1,\qquad
\sum_\nu t_{\nu,n}\le1 .
$$

In particular the total trace tends to one and each $t_{\nu,n}-m_{\nu,n}$ tends to zero. Pass to a subsequence with $t_{\nu,n}\to t_\nu$ for each $\nu$. If $t_\nu>0$, then $B_{\nu,n}/t_{\nu,n}$ is a maximizing sequence at $\gamma(a')=1$. The trace-class compactness result gives a subsequence converging in trace norm. If $t_\nu=0$, then $B_{\nu,n}\to0$ in trace norm by positivity. Taking a common subsequence gives two trace-class limits $B_\nu$ with respective traces and objectives $t_\nu$ and $\sum_\nu t_\nu=1$.

These limits are supported on $\bigwedge^2 V_a$. To verify this, let $Q_\epsilon$ project the coefficient space $V_{a'}$ onto $a+\epsilon<|s|\le a'$, for any $0<\epsilon<a'-a$. Eventually $|i|\le b_n$ implies $|ns-i|\ge n\epsilon/2$ on that set. The Hilbert–Schmidt bound

```math
\|Q_\epsilon E_{\nu,n}\|^2
\le n\sum_{|i|\le b_n}\int_{a+\epsilon<|s|\le a'}
|\phi_\nu(ns-i)|^2\,ds
\longrightarrow0
```

follows from Schwartz decay and $b_n=O(n)$. For $P_\epsilon=I-Q_\epsilon$, the difference $R_{\nu,n}-(\bigwedge^2P_\epsilon)R_{\nu,n}$ tends to zero in operator norm by expanding the tensor products and using $`\|E_{\nu,n}\|\le1`$. Thus $B_\nu=(\bigwedge^2P_\epsilon)B_\nu(\bigwedge^2P_\epsilon)$ by trace-norm convergence. Letting $\epsilon\downarrow0$ in these projections gives the assertion. Every bounded Plücker relation pairs to zero with each limit by trace-norm continuity. Each nonzero limit, normalized by its trace, therefore attains $\gamma(a)=1$ on $V_a$.

## The remaining question

If the unit level contains $[a,b]$ with $a<b$, a trace-class optimizer supported on the old band $[-a,a]$ attains the same value on the larger band. The exact extension formula requires a vanishing projected coupling for each admissible new direction. To deduce strict increase immediately to the right of $a$, it would suffice to violate that condition for arbitrarily small band enlargements. We have not excluded simultaneous vanishing at such an optimizer. The leading-order window limits also leave open the sign of the finite multiplier minus one. Thus the exact bandwidth ratio still lacks an unconditional limit theorem.
