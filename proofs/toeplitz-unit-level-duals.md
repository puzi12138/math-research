# Dual tests at the unit level of the Toeplitz SOS multiplier

**English** · [简体中文](toeplitz-unit-level-duals.zh-CN.md)

For two real Toeplitz matrices $X,Y$ of order $n$ and half-bandwidth $b$, let $\gamma_{n,b}$ be the smallest $\lambda\ge0$ for which

```math
\lambda\bigl(\|X\|_F^2\|Y\|_F^2-\langle X,Y\rangle_F^2\bigr)-\tfrac12\|[X,Y]\|_F^2
```

is a polynomial sum of squares in their diagonal coefficients. The original problem asks whether $b_{\rm SOS}(n)/n$ converges, where $`b_{\rm SOS}(n)=\max\{b:\gamma_{n,b}\le1\}`$. For every sequence $n\to\infty$, $b/n\to a<1$, the previous note proves $\gamma_{n,b}\to\gamma(a)$. The nondecreasing continuous function $\gamma$ is the least multiplier for the corresponding real truncated convolution problem on every finite-dimensional coefficient space. Its unit level is an interval $[a_-,a_+]$ with $4/5<a_-\le a_+<1$, and it contains all accumulation points of the exact bandwidth ratio. [Continuum multiplier and conditional convergence](toeplitz-sos-bandwidth-limit.md)

We obtain necessary conditions for a nontrivial unit-level interval by studying the duals that attain or approach its value. The conclusions below and their estimates hold by proof for all parameters in their stated ranges.

- A positive semidefinite Plücker dual of rank $r$ uses at most $2r$ coefficient directions. This sharp algebraic bound and a uniform gap from low-rank Toeplitz kernels imply that rank-one and rank-two dual tests have objective at most $1-\eta_A$ at all continuum bandwidths $a\le A<1$, for some $\eta_A>0$.
- In the positive and negative offset decomposition we compute the exact cost of completing a mixed dual block. Adding one coefficient direction to an arbitrary finite subspace also admits an exact sign test, obtained by minimizing over all admissible completions. At a unit-level interval the coupling to each added direction must satisfy a uniform bound in terms of the deficit of the old test.
- Suppose $\gamma=1$ on $[a,a+h_0]$ for some $a>1/2$ and $h_0>0$ with $a+h_0<1$. Then every sequence of asymptotically optimal finite-order duals at $b/n\to a$ satisfies two first-order identities. A cubic estimate for deleting central offsets permits an additional second-order test involving the mass of commutator lags near zero.

In the finite-dimensional dual formula used throughout, $C$ denotes the Gram of the squared commutator divided by two in orthonormal coefficient coordinates. The objective is $`\mathop{\mathrm{tr}}\nolimits(BC)`$ on positive semidefinite $B$ of trace one that annihilate all quadratic relations among the coordinates of $x\wedge y$. The three-term Plücker relations span these quadrics. In raw diagonal coordinates, the trace normalization pairs $B$ with the wedge norm metric instead. The earlier note proves both formulas by separation of a closed finite-dimensional cone.

## Coefficient support of a finite-rank Plücker dual

Let $V$ be a finite-dimensional real inner-product space. A Plücker dual on $\bigwedge^2 V$ is a positive semidefinite operator $B$ that satisfies $`\mathop{\mathrm{tr}}\nolimits(BD)=0`$ whenever $D$ is a symmetric operator whose quadratic form vanishes on every decomposable bivector $x\wedge y$.

**Proposition.** Write $B=\sum_{j=1}^r z_jz_j^*$, where $`r=\mathop{\mathrm{rank}}\nolimits B`$, and define $\beta:V\times V\to\mathbb R^r$ by $`\beta(x,y)_j=\langle z_j,x\wedge y\rangle`$. If $`m=\max_{x\in V}\mathop{\mathrm{rank}}\nolimits\beta(x,\cdot)`$, there is a subspace $U\subset V$ of dimension at most $2m\le 2r$ with $`\mathop{\mathrm{im}}\nolimits B\subset\bigwedge^2 U`$.

**Proof.** Fix $x,y,u,v\in V$. The three-term Plücker quadric formed from the six pairings of $z$ with the wedges of these vectors vanishes for decomposable $z$. This follows by expanding the two-by-two minors of the matrix whose columns are the pairings of the two factors of $z$ with $x,y,u,v$. Pairing the quadric with $B$ gives

$$
\langle\beta(x,y),\beta(u,v)\rangle
-\langle\beta(x,u),\beta(y,v)\rangle
+\langle\beta(x,v),\beta(y,u)\rangle=0 .
$$

The assertion holds with $`U=\{0\}`$ if $m=0$. Otherwise choose $x$ attaining $m$. Set $K=\ker\beta(x,\cdot)$, $W=K^\perp$, and $`I=\mathop{\mathrm{im}}\nolimits\beta(x,\cdot)`$. The map $A=\beta(x,\cdot)|_W:W\to I$ is invertible, and $x\in K$ by alternation.

For any $y\in V$, write the map $\beta(x+ty,\cdot)$ in the decompositions $V=W\oplus K$ and $\mathbb R^r=I\oplus I^\perp$ as

```math
\begin{pmatrix}A+tP&tQ\\ tR&tS\end{pmatrix}.
```

For small $|t|$ the upper left block is invertible. The full rank is at most $m$, so the Schur complement $tS-t^2R(A+tP)^{-1}Q$ vanishes. Dividing by $t$ and letting $t\to0$ gives $S=0$, hence $\beta(y,K)\subset I$. For $u,v\in K$ the displayed Plücker identity then gives $\langle\beta(x,y),\beta(u,v)\rangle=0$ for every $y\in V$. Since $\beta(u,v)\in I$, this yields $\beta(K,K)=0$.

For $u\in K$ let $S_u=A^{-1}\beta(u,\cdot)|_W$. Equip $W$ with the inner product $\langle w,w'\rangle_A=\langle Aw,Aw'\rangle$. For $u,v\in K$ and $w,w'\in W$, the Plücker identity and $\beta(K,K)=0$ give

$$
\langle S_u w,S_v w'\rangle_A=\langle S_u w',S_v w\rangle_A .
$$

Taking $v=x$, so that $S_x=I_W$, shows that all $S_u$ are self-adjoint for this inner product. The general identity now shows that $S_uS_v$ is self-adjoint, so $S_uS_v=S_vS_u$. These real commuting self-adjoint maps are simultaneously diagonalizable. Their span consequently has dimension at most $m=\dim W$. The kernel $K_0$ of the linear map $u\mapsto S_u$ from $K$ thus has codimension at most $m$ in $K$. For $u\in K_0$ we have $\beta(u,W)=0$ and $\beta(u,K)=0$. Each $z_j$ therefore belongs to $\bigwedge^2(K_0^\perp)$, and $\dim K_0^\perp\le 2m$.

**Application to the multiplier tests.** A trace-one test of rank at most $r$ at any finite Toeplitz order, or on any finite coefficient subspace in the continuous problem, can be regarded as a test on a coefficient subspace $U$ of dimension at most $2r$. Regard $B$ as an operator $B_U$ on $\bigwedge^2 U$. Its rank and trace agree with those of $B$. A vanishing quadric on $U$ pulls back to a vanishing quadric on $V$ along the exterior square of the orthogonal projection onto $U$, so $B_U$ is again Plücker feasible. If $C$ is the commutator Gram and $C_U$ its compression to $\bigwedge^2 U$, the objective satisfies $`\mathop{\mathrm{tr}}\nolimits(B_U C_U)=\mathop{\mathrm{tr}}\nolimits(BC)`$. Conversely, a feasible test on $U$ extends by zero to a feasible test on $V$, since each vanishing quadric restricts to one on $U$. Thus the supremum over all tests of rank at most $r$ can be taken on coefficient subspaces of dimension at most $2r$ in either problem.

The dimension bound is sharp for the abstract cone. For $r\ge1$, take $z_j=e_{2j-1}\wedge e_{2j}$ in $\mathbb R^{2r}$ for $1\le j\le r$. The operator $r^{-1}\sum_j z_jz_j^*$ is feasible of rank $r$. Any $U$ with $z_j\in\bigwedge^2 U$ for every $j$ contains all $2r$ coordinate vectors, by contracting the individual bivectors with coordinate vectors.

### Equality and rank-three tests

If a trace-one dual of rank $r$ has minimal coefficient support of dimension $2r$, it is a convex combination of projectors onto unit decomposable bivectors. To see this, work on the minimal support. Its common radical $`\{u:\beta(u,V)=0\}`$ is zero. In the proof above $m=r$, and $u\mapsto S_u$ maps $K$ isomorphically onto the full space of diagonal operators in a common eigenbasis $e_1,\ldots,e_r$, chosen orthonormal for $\langle\cdot,\cdot\rangle_A$. Put $f_i=Ae_i$, an orthonormal basis of $\mathbb R^r$. The coordinates $\ell_i(u)$ defined by $\beta(u,e_i)=\ell_i(u)f_i$ are independent linear functionals on $K$. For distinct $i,j,k$ apply the Plücker identity to $u,e_i,e_j,e_k$ and choose $u$ with $\ell_i(u)=1$, $\ell_j(u)=\ell_k(u)=0$. It gives $\langle f_i,\beta(e_j,e_k)\rangle=0$. Thus the two-form $\omega_i=\langle f_i,\beta\rangle$ vanishes on pairs from the hyperplane $`K+\mathop{\mathrm{span}}\nolimits\{e_j:j\ne i\}`$. Let $\alpha_i$ be the linear functional that vanishes there and satisfies $\alpha_i(e_i)=1$. Then $\omega_i=\alpha_i\wedge\omega_i(e_i,\cdot)$, so its corresponding bivector is decomposable. The orthonormal change to the $f_i$ components preserves $B$. The squared norms of these factors sum to its trace, giving the convex combination.

All trace-one duals supported in at most four coefficient dimensions are also convex combinations of decomposable projectors. In dimension at most three each bivector is decomposable. In dimension four let $q(z)$ be the scalar coefficient of $z\wedge z$ with respect to a unit volume form. In a factorization of $B$, the real symmetric form on the factor space given by $t\mapsto q(\sum_j t_jz_j)$ has trace zero by Plücker feasibility. Any real symmetric trace-zero form has an orthonormal basis on which its diagonal vanishes. Choose a unit vector with value zero by continuity between eigendirections of opposite signs if the form is nonzero, and iterate on its orthogonal complement, whose compression has trace zero. Rotating the factors to this basis preserves $B$ and makes every exterior square zero. Each resulting bivector is decomposable, as follows from the two-by-two block form of a real skew matrix. Consequently, rank at most two always reduces to decomposable projectors, and a rank-three test outside their convex hull has minimal coefficient support exactly five.

Such a rank-three test exists in the abstract cone. Let $V$ be the five-dimensional space of traceless real symmetric $3\times3$ matrices with the Frobenius inner product. For $w\in\mathbb R^3$, write $J_w v=w\times v$ and $A_w Q=J_wQ-QJ_w$. The operator $A_w$ is skew-adjoint on $V$ by cyclicity of trace. Identify it with the bivector $z_w$ through $\langle z_w,Q\wedge P\rangle=\langle A_wQ,P\rangle$. The map $w\mapsto z_w$ is equivariant for rotations, acting on $V$ by conjugation. Every nonzero $w$ rotates to a multiple of $e_3$. A traceless symmetric matrix commuting with $J_{e_3}$ has zero off-block entries between the rotation plane and its axis, and its restriction to the plane is a scalar. The kernel of $A_{e_3}$ therefore has dimension one. Hence $A_w$ has rank four for $w\ne0$. The three bivectors $z_{e_i}$ are linearly independent and their span contains no nonzero decomposable bivector.

The four-vector $\sum_{i=1}^3 z_{e_i}\wedge z_{e_i}$ is invariant under rotations by equivariance and orthogonal mixing of the $e_i$. The rotation action on $V$ preserves orientation by continuity from the identity, so Hodge duality identifies its invariant four-vectors with its invariant vectors. An invariant symmetric matrix has the same quadratic-form value on every unit vector in $\mathbb R^3$, so it is scalar, and trace zero forces it to vanish. This proves $\sum_i z_{e_i}\wedge z_{e_i}=0$.

The vanishing exterior sum ensures the full set of dual relations. To check this, group degree-two products of bivector coordinates by their multiset of four coordinate labels. These groups have distinct multidegrees under $z_{ij}=x_i y_j-x_j y_i$. A group with repeated labels has at most one nonzero product, so contributes no relation. With four distinct labels there are three pairings and their usual three-term Plücker relation. Taking the four columns of $(x,y)$ to be $(e_1,e_1,e_2,e_2)$ or $(e_1,e_2,e_1,e_2)$ as vectors of $\mathbb R^2$ shows that two pairings are independent. Thus these three-term identities span the kernel, and $\sum_i z_{e_i}\wedge z_{e_i}=0$ annihilates every one of them. Normalizing $\sum_i z_{e_i}z_{e_i}^*$ by its trace gives a feasible rank-three dual. A positive combination of decomposable projectors with this range would require every summand to lie in that range, which contains no nonzero decomposable bivector.

## A uniform gap for low-rank tests

Fix $0<A<1$. For a real profile $f\in L^2([-A,A])$, extended by zero, let $T(f)$ have integral kernel $f(s-t)/\sqrt{1-|s-t|}$ on $(0,1)^2$. Then $`\|T(f)\|_{\rm HS}=\|f\|_2`$, since the level set at difference $`d`$ has length $`1-|d|`$ in the coordinate $`t`$. In the notation of the continuum multiplier problem, $`C_a`$ represents $`\tfrac12\|[T(x),T(y)]\|_{\rm HS}^2`$ on wedges, and $\gamma(a)$ is the supremum of its values on trace-one positive semidefinite Plücker duals in all finite coefficient subspaces of $L^2([-a,a])$.

### Uniform separation from operators of fixed rank

Andersson and Carlsson characterize exactly finite-rank truncated convolution operators. The uniform distance estimate below also controls sequences of varying profiles. [Andersson and Carlsson](https://doi.org/10.1007/s00020-015-2217-6)

**Lemma.** For every integer $r\ge0$ there is $d(A,r)>0$ such that for all unit profiles $f\in L^2([-A,A])$ and all bounded operators $R$ of rank at most $r$,

```math
\|T(f)-R\|_{\rm HS}\ge d(A,r).
```

**Proof.** The case $r=0$ follows from isometry. For $r\ge1$, suppose unit profiles $f_j$ and rank-at-most-$`r`$ operators $R_j$ have $`\|T(f_j)-R_j\|_{\rm HS}\to0`$. After taking a subsequence the probability measures $`|f_j(d)|^2\,dd`$ converge weakly on $`[-A,A]`$ to a probability measure $`\mu`$. Put $`d_*=\max\mathop{\mathrm{supp}}\nolimits\mu`$.

The interval $`(\max(0,-d_*),\min(1,1-d_*))`$ has length at least $1-A$. Choose $r+1$ intervals $J_1,\ldots,J_{r+1}$ of length $2h$ inside it, in increasing order with successive centers at least $4h$ apart. This is possible for a sufficiently small fixed $h>0$. Put $I_k=J_k+d_*$, so that both families lie in $(0,1)$. Denote the corresponding multiplication projections in the output and input by $P_k$ and $Q_k$. For every $k$ the diagonal block has

```math
\|P_k T(f_j)Q_k\|_{\rm HS}^{\,2}
=\int_{-A}^{A}\frac{(2h-|d-d_*|)_+}{1-|d|}\,|f_j(d)|^2\,dd
\longrightarrow m>0 .
```

Indeed the weight is continuous on $[-A,A]$ and positive on a neighborhood of the support point $`d_*`$. For $`k>\ell`$, every difference $`s-t`$ on $`I_k\times J_\ell`$ is at least $`d_*+2h`$. The full energy at those differences tends to zero by the closed-set bound for weak convergence, since $\mu$ is supported at differences at most $d_*$. Hence $`\|P_k T(f_j)Q_\ell\|_{\rm HS}\to0`$.

For each $k$, $P_kR_jQ_k$ has rank at most $r$ and Hilbert–Schmidt norm at least $\sqrt m/2$ for all sufficiently large $j$. Its operator norm is then at least $\sqrt m/(2\sqrt r)$. Choose unit singular vectors in the input $J_k$ and output $I_k$ giving this nonnegative matrix coefficient. For large $j$ the corresponding diagonal scalar coefficient of $T(f_j)$ is at least $\sqrt m/(3\sqrt r)$ by the assumed approximation. The two families of chosen vectors are orthonormal because the respective intervals are disjoint. Compress $T(f_j)$ using these input and output vectors to an $(r+1)\times(r+1)$ matrix. The entries are bounded by one, the diagonal is bounded below as above, and all entries below the diagonal tend to zero. A subsequence converges to an invertible triangular matrix. In the same scalar coordinates the compressed $R_j$ has rank at most $r$ and differs by a matrix tending to zero. Closedness of the rank-at-most-$`r`$ matrices gives a contradiction. $\square$

### Strict Böttcher–Wenzel bound on simple wedges

For real Hilbert–Schmidt operators $X,Y$ let $\sigma_1(X),\sigma_2(X)$ be the two largest singular values, including zeros as necessary. Then

```math
\|[X,Y]\|_{\rm HS}^2
\le 2\bigl(\sigma_1(X)^2+\sigma_2(X)^2\bigr)\|Y\|_{\rm HS}^2 .
```

The matrix inequality is Wenzel's strengthened commutator bound. [Lu, equation (8)](https://lu.math.uci.edu/pdfs/publications/2011-2015/32.pdf)

Here is a finite-dimensional proof. Write $\mathcal J(Y)=Y^{\mathsf T}$ and $`D=\mathcal J\,\mathop{\mathrm{ad}}\nolimits_X`$, where $`\mathop{\mathrm{ad}}\nolimits_X(Y)=[X,Y]`$. The identities $`\mathop{\mathrm{ad}}\nolimits_X^*=\mathop{\mathrm{ad}}\nolimits_{X^{\mathsf T}}`$ and $`\mathop{\mathrm{ad}}\nolimits_{X^{\mathsf T}}\mathcal J=-\mathcal J\mathop{\mathrm{ad}}\nolimits_X`$ give $D^*=-D$ and $`D^*D=\mathop{\mathrm{ad}}\nolimits_X^*\mathop{\mathrm{ad}}\nolimits_X`$. If the largest eigenvalue of $D^*D$ is positive, its eigenspace is $D$-invariant because $D^*D=-D^2$. On that eigenspace $D^2$ is a negative multiple of the identity, so its real dimension is at least two. Use a singular value decomposition $X=U\Sigma V^{\mathsf T}$ and choose a unit vector $Y$ in this eigenspace satisfying the one homogeneous constraint

$$
(V^{\mathsf T}YV)_{11}=(U^{\mathsf T}YU)_{11}.
$$

Set $L=V^{\mathsf T}YV$ and $M=U^{\mathsf T}YU$. The $(1,1)$ entry of $U^{\mathsf T}[X,Y]V=\Sigma L-M\Sigma$ vanishes. For each other pair $(i,j)$, Cauchy–Schwarz gives

$$
|\sigma_i L_{ij}-\sigma_j M_{ij}|^2
\le(\sigma_i^2+\sigma_j^2)(|L_{ij}|^2+|M_{ij}|^2)
\le(\sigma_1^2+\sigma_2^2)(|L_{ij}|^2+|M_{ij}|^2).
$$

Both $L$ and $M$ have unit Frobenius norm, and this $Y$ attains the commutator operator norm for the fixed $X$. If the largest eigenvalue is zero the commutator map vanishes. For Hilbert–Schmidt operators, compress both factors to increasing finite-dimensional subspaces with dense union. These compressions converge in Hilbert–Schmidt norm. Their commutators converge in the same norm by $`\|UV\|_{\rm HS}\le\|U\|_{\rm HS}\|V\|_{\rm HS}`$, and the first two singular values converge by operator-norm continuity.

Write $\eta_A=d(A,2)^2>0$. Apply the separation lemma to the first two singular terms of a unit $T(f)$ to get $\sigma_1(T(f))^2+\sigma_2(T(f))^2\le1-\eta_A$. For arbitrary profiles $x,y$, subtract from $T(y)$ its Hilbert–Schmidt projection onto $T(x)$, which leaves the commutator unchanged. The singular-value bound scales quadratically in $T(x)$. With the Euclidean wedge normalization $`\|x\wedge y\|^2=\|x\|^2\|y\|^2-\langle x,y\rangle^2`$, the profile-to-operator isometry gives

```math
\tfrac12\|[T(x),T(y)]\|_{\rm HS}^2\le(1-\eta_A)\|x\wedge y\|^2 .
```

This also holds when $T(x)=0$. In particular, $1-\eta_A$ uniformly bounds the commutator objective on unit simple wedges at all bandwidths $a\le A$.

### Necessary condition at the unit level

Let $a\le A$ with $\gamma(a)=1$. For any finite $U\subset L^2([-a,a])$ write $C_U$ for the compression of $C_a$ to $\bigwedge^2U$. Let $B$ be a trace-one feasible Plücker dual on this space. Suppose $0\preceq D\preceq B$ and $D$ is a sum of rank-at-most-two feasible Plücker duals before trace normalization. By the preceding lemma and the simple-wedge bound,

```math
\mathop{\mathrm{tr}}\nolimits(DC_U)\le(1-\eta_A)\mathop{\mathrm{tr}}\nolimits D .
```

The difference $B-D$ is PSD and still annihilates the Plücker relations. The characterization of $\gamma(a)$ gives $`\mathop{\mathrm{tr}}\nolimits((B-D)C_U)\le1-\mathop{\mathrm{tr}}\nolimits D`$. Consequently

```math
1-\mathop{\mathrm{tr}}\nolimits(BC_U)\ge\eta_A\mathop{\mathrm{tr}}\nolimits D .
```

This estimate is uniform in $U$. For every sequence of trace-one tests with objective tending to one, the trace of any such summand $D$ must tend to zero. In particular, sufficiently close tests have rank at least three. The estimate applies to the part of a feasible dual generated by simple wedges. Controlling the remaining feasible duals is still required for a strict comparison of the unit-level multiplier under bandwidth enlargement.

## The mixed block of the Plücker dual

Let $U=U_+\oplus U_-$ be a finite-dimensional orthogonal sum of positive- and negative-offset coefficient spaces in $L^2([-a,a])$, with each side nonzero. Such spaces suffice in the supremum defining $\gamma(a)$, since any finite-dimensional space is contained in the sum of the spans of its positive and negative restrictions. Use the exterior decomposition

$$
\bigwedge^2 U=\bigwedge^2 U_+\oplus(U_+\otimes U_-)\oplus\bigwedge^2 U_- .
$$

The commutator Gram vanishes on the two same-sign summands. Write $C$ for its compression to $U_+\otimes U_-$. The coefficient involution which changes the sign of $U_-$ preserves the commutator Gram and the dual cone, so a dual matrix may be averaged with its image under this involution. This removes the couplings from the mixed block to the same-sign blocks, preserving the trace and objective. Let $X\succeq0$ denote its mixed block before trace normalization. In orthonormal bases, index a mixed wedge with the positive label first. The Plücker equations with two labels of each sign require the cross block between $\bigwedge^2 U_+$ and $\bigwedge^2 U_-$ to be

$$
(\Gamma X)_{ij,k\ell}=X_{ik,j\ell}-X_{i\ell,jk},
\qquad i<j,\quad k<\ell .
$$

This follows by pairing the dual with $z_{ij}z_{k\ell}-z_{ik}z_{j\ell}+z_{i\ell}z_{jk}$, where $i,j$ are positive labels and $k,\ell$ are negative labels. Equations with three labels of one sign vanish after the averaging. Equations with four labels of one sign apply only to the diagonal block on that sign. Since the quadratic Plücker relations span the kernel of the wedge Gram map, these conditions suffice.

For a cross block $Y$, define $\mu(Y)$ to be the minimum of $`\mathop{\mathrm{tr}}\nolimits P+\mathop{\mathrm{tr}}\nolimits Q`$ subject to

```math
\begin{pmatrix}P&Y\\Y^{\mathsf T}&Q\end{pmatrix}\succeq0
```

and to $P,Q$ each annihilating the Plücker relations on its own sign. The minimum exists. Large scalar identities for $P,Q$ are feasible, since every Plücker relation has zero Gram diagonal. The constraints are closed and trace bounds make the positive semidefinite feasible set bounded. Accordingly the exact least SOS multiplier on $U$ is

```math
\max_{X\succeq0,\ X\ne0}
\frac{\mathop{\mathrm{tr}}\nolimits(CX)}{\mathop{\mathrm{tr}}\nolimits X+\mu(\Gamma X)} .
```

Indeed, any averaged dual with nonzero mixed block has trace at least the displayed denominator. Conversely a minimizing completion of the same-sign blocks gives a dual of exactly that trace. A dual with zero mixed block has objective zero, already bounded by the displayed maximum since $C\succeq0$.

### Rank one and a necessary condition on near optimizers

Suppose $X=ww^{\mathsf T}$ and identify $w\in U_+\otimes U_-$ with a matrix $W:U_-\to U_+$. Then $\Gamma X=\bigwedge^2 W$. For any feasible completion of a cross block $Y$, a polar factor $J$ of $Y$ satisfies $`\|J\|\le1`$ and $`\mathop{\mathrm{tr}}\nolimits(J^{\mathsf T}Y)=\|Y\|_*`$. Pairing the completion with the positive semidefinite block matrix with diagonal identities and cross block $`-J`$ gives $`\mathop{\mathrm{tr}}\nolimits P+\mathop{\mathrm{tr}}\nolimits Q\ge2\|Y\|_*`$.

For $Y=\bigwedge^2 W$, the singular value decomposition of $W$ gives singular vectors on both sides that are simple wedges, with singular values $s_i s_j$ for $i<j$, where $s_i$ are the singular values of $W$. If these singular wedges are $u_{ij}$ and $v_{ij}$, the sum of the positive semidefinite matrices

```math
s_i s_j
\begin{pmatrix}u_{ij}\\v_{ij}\end{pmatrix}
\begin{pmatrix}u_{ij}\\v_{ij}\end{pmatrix}^{\mathsf T}
```

over $i<j$ completes $Y$ with trace $2\sum_{i<j}s_i s_j$. Its diagonal blocks annihilate the pure Plücker relations because their summands are outer products of simple wedges. Thus

```math
\mathop{\mathrm{tr}}\nolimits X+\mu(\Gamma X)
=\sum_i s_i^2+2\sum_{i\lt j}s_i s_j
=\|W\|_*^2 .
```

Let $\rho$ be the supremum of $\langle C(u\otimes v),u\otimes v\rangle$ over unit $u\in U_+$ and $v\in U_-$. Writing $w=\sum_i s_i u_i\otimes v_i$ and applying the triangle inequality to $C^{1/2}w$ gives $`\mathop{\mathrm{tr}}\nolimits(CX)\le\rho\|W\|_*^2`$ for rank-one $X$. In particular the rank-one ratio above is at most $\rho$, which is at most one by the Böttcher–Wenzel inequality.

For general $X\succeq0$, define $\nu(X)$ as the infimum of $`\sum_j\|W_j\|_*^2`$ over finite decompositions $X=\sum_j w_j w_j^{\mathsf T}$, where $W_j$ is the matrix associated with $w_j$. The rank-one bound and subadditivity of $\mu$, obtained by adding feasible completions, give

```math
\mathop{\mathrm{tr}}\nolimits(CX)\le\rho\,\nu(X),
\qquad
\mathop{\mathrm{tr}}\nolimits X+\mu(\Gamma X)\le\nu(X).
```

If $\rho\le\rho_0<1$ with a uniform $\rho_0>0$, then a sequence of mixed blocks whose exact ratios tend to one must satisfy

```math
\liminf\frac{\nu(X)}{\mathop{\mathrm{tr}}\nolimits X+\mu(\Gamma X)}
\ge \frac1{\rho_0}.
```

Thus their same-sign completion cost must decrease by a uniform amount relative to the cost of completing each rank-one term separately. The inequalities give a necessary condition for near optimizers at height one.

For any fixed $A<1$ the simple-wedge bound above supplies a common $\rho_0<1$ at every $a\le A$. If needed, increase $1-\eta_A$ slightly to make this upper bound positive.

## An exact test for a one-dimensional extension

Let $U$ be a finite-dimensional coefficient space and $e$ a unit coefficient vector orthogonal to $U$. Write $C$ for the commutator Gram on $\bigwedge^2(U\oplus\mathbb Re)$, with the commutator squared norm divided by two. Identify $\bigwedge^2(U\oplus\mathbb Re)=\bigwedge^2 U\oplus U$ by $u\mapsto u\wedge e$ on the second summand. Use block subscripts $00,0e,e0,ee$ in this decomposition, and assume $H=I_U-C_{ee}\succ0$.

Call a symmetric matrix on a wedge space dual feasible if it is positive semidefinite and annihilates all Plücker relations. For any dual-feasible $B$ on $\bigwedge^2 U$, put $`\delta(B)=\mathop{\mathrm{tr}}\nolimits((I-C_{00})B)`$. For a map $R:U\to\bigwedge^2U$, define

```math
(\mathop{\mathrm{Alt}}\nolimits R)(u,v,w)
=\langle u\wedge v,Rw\rangle-\langle u\wedge w,Rv\rangle
+\langle v\wedge w,Ru\rangle .
```

Let $\mathcal K_B$ be the linear subspace of maps $`Y:U\to\mathop{\mathrm{ran}}\nolimits B`$ satisfying $`\mathop{\mathrm{Alt}}\nolimits(B^{1/2}YH^{-1/2})=0`$, and let $\Pi_{\mathcal K_B}$ denote its orthogonal projection for the Hilbert–Schmidt inner product. The least value of the enlarged form $I-C$ on any dual feasible extension with leading block $B$ is exactly

```math
\delta(B)-\left\|\Pi_{\mathcal K_B}\bigl(B^{1/2}C_{0e}H^{-1/2}\bigr)\right\|_{\rm HS}^{\,2}.
```

Indeed a positive semidefinite block extension is precisely a matrix with off-diagonal block $B^{1/2}T$ and bottom block $T^*T+D$, where $`T:U\to\mathop{\mathrm{ran}}\nolimits B`$ and $D\succeq0$. Positivity first forces the off-diagonal block into $`\mathop{\mathrm{ran}}\nolimits B`$. Completing the square on that range gives the stated form of the bottom block. The new Plücker relations have three indices in $U$ and one along $e$, so their only constraint on this extension is $`\mathop{\mathrm{Alt}}\nolimits(B^{1/2}T)=0`$. Pairing with $I-C$, then putting $Y=TH^{1/2}$, gives

```math
\delta(B)+\|Y\|_{\rm HS}^2
-2\langle B^{1/2}C_{0e}H^{-1/2},Y\rangle_{\rm HS}
+\mathop{\mathrm{tr}}\nolimits(HD),\qquad Y\in\mathcal K_B .
```

The minimum takes $D=0$ and $Y=\Pi_{\mathcal K_B}(B^{1/2}C_{0e}H^{-1/2})$. By finite-dimensional SOS cone duality, the enlarged form on $U\oplus\mathbb Re$ is non-SOS if and only if the displayed residual is strictly negative for some old dual feasible $B$. One may take $`\mathop{\mathrm{tr}}\nolimits B=1`$, since $B=0$ gives residual zero and the residual is positively homogeneous.

Consequently, if $\gamma(a)=\gamma(b)=1$ with $a<b$, every finite $U\subset V_a$, every unit $e\in V_b\ominus U$ with $H\succ0$, and every trace-one old test $B$ satisfy

```math
\left\|\Pi_{\mathcal K_B}\bigl(B^{1/2}C_{0e}H^{-1/2}\bigr)\right\|_{\rm HS}^{\,2}\le\delta(B).
```

In particular the projected coupling tends to zero along any sequence of old tests with $\delta(B)\to0$, even when $U$ and $e$ vary. A lower bound on this coupling that exceeds the old deficit would rule out a plateau. A single extension direction gives an exact test on its own enlarged space. Adding several directions at once introduces relations with two or more new indices, and the criterion does not assert that any violation admits a one-dimensional extension witness.

Here $H\succeq\eta_A I$ whenever $U$ and $e$ lie in $V_A$ with $A<1$. Indeed every vector in the second summand is a simple wedge $u\wedge e$.

## Necessary first variations on a unit-level interval

Suppose $1/2<a<1$ and $\gamma=1$ on $[a,a+\eta]$ for some $\eta>0$ with $a+\eta<1$. This includes the left endpoint of any nontrivial unit-level interval. Take any sequences of integer orders $n\to\infty$ and half-bandwidths $b/n\to a$. The following two moment limits hold for every sequence of normalized Plücker duals whose commutator objective tends to one.

Use raw diagonal coefficients and divide the two natural Gram matrices of $F_{n,b}/2$ by $n^2$. Write $c_i=1-|i|/n$, $`N=\mathop{\mathrm{diag}}\nolimits(c_i c_j)`$ on wedges, and $H_n$ for the raw commutator Gram in this scaling. The nonzero entries of $H_n$ are on mixed pairs $W_{ij}=z_{+i,-j}$, $i,j>0$. For $i-j=p-q$ those entries equal

$$
(H_n)_{(i,j),(p,q)}
=\frac{\min(i,j,p,q,n-i,n-j,n-p,n-q)}{n^2}.
$$

Let $v_d$ have entry one on the mixed wedges with $i-j=d$ and zero elsewhere. Put

```math
R=\frac1n\sum_d v_dv_d^{\mathsf T},\qquad
D_n=\mathop{\mathrm{diag}}\nolimits(c_i+c_j)-R .
```

Define $R_{\rm lo}$ by keeping precisely the entries of $R$ for which
$\min(i,j,p,q)\le\min(n-i,n-j,n-p,n-q)$. Within a fixed-difference block this is the condition $i+q\le n$, since the largest and smallest of the four magnitudes add to $i+q=p+j$. Pair matrices by $`\langle A,B\rangle=\mathop{\mathrm{tr}}\nolimits(AB)`$. If $B_n$ is any positive semidefinite Plücker dual with $\langle B_n,N\rangle=1$ and $\langle B_n,H_n\rangle\to1$, then

$$
\langle B_n,D_n\rangle\longrightarrow0,
\qquad
\langle B_n,R_{\rm lo}\rangle\longrightarrow0 .
$$

### Cubic small-label loss for near-maximizing duals

Fix $a<A<1$. In this proof $n$ is large enough that $b/n\le A$. Set $K=N^{-1/2}H_nN^{-1/2}$ and $\widehat B=N^{1/2}B_nN^{1/2}$, so $`\mathop{\mathrm{tr}}\nolimits\widehat B=1`$. The congruence preserves Plücker dual feasibility because $N^{1/2}$ is the exterior square of the coefficient map $`\mathop{\mathrm{diag}}\nolimits(\sqrt{c_i})`$. Define $g_n=\gamma_{n,b}$ and $e_n=g_n-\langle\widehat B,K\rangle\ge0$. Multiplier convergence gives $g_n\to1$ and $e_n\to0$.

For a fixed sufficiently small $h>0$ let $k=\lfloor hn\rfloor$ and $s=k/n$. Let $P$ be the wedge projection induced by retaining only coefficient labels with $|i|>k$, and set $Q=I-P$. In each mixed difference block at most $k$ of the at most $b$ rows are excluded, because the smaller magnitude in a fixed-difference block ranges over successive positive integers. Every entry touching one of these rows is at most $k/(n^2(1-A)^2)$ in absolute value. Frobenius bounds on these blocks, followed by the maximum over blocks, yield

```math
\|QKP\|\le C_A h^{3/2},\qquad \|QKQ\|\le C_A h^2
```

for a constant $C_A$ depending only on $A$. Define $`\tau=\mathop{\mathrm{tr}}\nolimits(Q\widehat BQ)`$. The trace pairing of $P\widehat B P$ with $K$ is at most $g_n(1-\tau)$, by restricting the coefficient space and using dual feasibility. The discarded diagonal block contributes at most $C_A h^2\tau$. Positive semidefiniteness implies

```math
\|P\widehat BQ\|_1
\le \|P\widehat B^{1/2}\|_{\rm HS}\|\widehat B^{1/2}Q\|_{\rm HS}
=\sqrt{(1-\tau)\tau},
```

where $`\|\cdot\|_1`$ is the trace norm. Consequently

$$
(g_n-C_Ah^2)\tau
\le e_n+2C_Ah^{3/2}\sqrt{\tau}.
$$

For a fixed sufficiently small $h$ and all large $n$, the coefficient on the left is at least $1/2$. By completing the square, $\tau\le 4e_n+16C_A^2 h^3$. The commutator pairing lost in the projection has absolute value at most
$C_Ah^2\tau+2C_Ah^{3/2}\sqrt{\tau}$. With $B_P=PB_nP$, which is a raw dual on the retained labels, this gives

$$
\big|\langle B_P,N-H_n\rangle\big|\le O_A(h^3)+o_{n\to\infty}(1)
$$

for fixed $h$. The same factorization also gives $`\|\widehat B-P\widehat BP\|_1\le\tau+2\sqrt{\tau}`$. The operators $`N^{-1/2}D_nN^{-1/2}`$ and $`N^{-1/2}R_{\rm lo}N^{-1/2}`$ have uniformly bounded operator norms. Indeed the diagonal part of the former has entries at most $2/(1-A)$, and the absolute row sums for either normalized $R$ matrix are at most $A/(1-A)^2$. Thus restoring the discarded labels changes either claimed moment by at most $O_A(h^{3/2})+o_{n\to\infty}(1)$.

### Comparing the two signed variations

Keep $h>0$ fixed and sufficiently small that all limiting bandwidth ratios used below belong to $(0,a+\eta]$. By monotonicity their limiting multipliers are at most one. In all comparisons $`\varepsilon\in\{-1,1\}`$, $s\to h$, and $k<\min(b,n-b)$ eventually. The map on retained labels is $\pm i\mapsto\pm(i+\varepsilon k)$ for $i>k$. Coefficient relabelling and zero extension preserve the positive semidefinite Plücker dual condition, since pulling back a quadratic form that vanishes on decomposable wedges again gives such a form. Continue to use the old denominator $n^2$ in all raw Gram matrices. Every new norm Gram $N'$ pairs with the transported $B_P$ by an amount bounded uniformly in $n$ because $`\mathop{\mathrm{tr}}\nolimits(B_P)\le (1-A)^{-2}`$ and all new diagonal weights divided by $n$ are bounded. Thus the comparison with the new optimal multiplier gives

$$
\langle B_P,N'-H'\rangle
\ge (1-\gamma_{n',b'})\langle B_P,N'\rangle
\ge -o_{n\to\infty}(1)
$$

for each fixed $h$ and sign. Here $N',H'$ are pulled back to the retained old labels.

First use $n'=n+2\varepsilon k$, $b'=b+\varepsilon k$. The new limiting ratio is $(a+\varepsilon h)/(1+2\varepsilon h)$, which tends to $a$ as $h\downarrow0$. All four depths and all four magnitudes in each retained mixed Gram entry change by $\varepsilon k$. Fixed differences are preserved. Each norm factor changes by $\varepsilon s$ after division by $n$. Therefore on the retained wedges,

$$
N'-H'=N-H_n+\varepsilon sD_n+s^2 I .
$$

The two signs, the cubic bound on the projected pairing, and $`\mathop{\mathrm{tr}}\nolimits(B_P)\le (1-A)^{-2}`$ give

$$
\limsup_{n\to\infty}|\langle B_P,D_n\rangle|\le O_A(h) .
$$

Restoring the deleted labels and then taking $h\downarrow0$ proves $\langle B_n,D_n\rangle\to0$.

Now use $n'=n$, $b'=b+\varepsilon k$, so the new limiting ratio is $a+\varepsilon h$. Write $R_{\rm hi}=R-R_{\rm lo}$. The minimum of the four magnitudes changes by $\varepsilon k$ and the minimum of the four depths by $-\varepsilon k$. Keeping the original minimum branch yields $H'=H_n+\varepsilon s(R_{\rm lo}-R_{\rm hi})+E$, where $E$ can have an entry only if $|i+q-n|\le2k$. In such an entry the branch error is at most $2k/n^2$. For fixed $(i,j)$ and fixed difference, $i+q$ ranges over successive integers as the partner $(p,q)$ varies. Hence the absolute row sums give $`\|E\|\le 2k(4k+1)/n^2`$. Each norm factor changes by $-\varepsilon s$, so the exact comparison is

$$
N'-H'=N-H_n-\varepsilon s(D_n+2R_{\rm lo})+s^2 I-E .
$$

Now $|\langle B_P,E\rangle|\le O_A(h^2)+o_{n\to\infty}(1)$. The two signs imply $\limsup_{n\to\infty}|\langle B_P,D_n+2R_{\rm lo}\rangle|\le O_A(h)$. Restoring the deleted labels and taking $h\downarrow0$ proves the second moment limit, by the first.

## A second-order necessary condition for a unit plateau

Suppose $0<a<q<1$ and $\gamma(a)=\gamma(q)=1$. Let $b_n/n\to a$ as $n\to\infty$. Use dimensionless raw coordinates with diagonal weights $c_i=1-|i|/n$ and metric $`N_n=\mathop{\mathrm{diag}}\nolimits(c_ic_j)`$ on exterior coordinates. The raw matrix $G_n$ of the half squared commutator has entry $n^{-1}\min(\ell_{ij},\ell_{pq})$ on each mixed block $i-j=p-q$, where $i,j,p,q$ are positive and $\ell_{ij}=\min(i,j,n-i,n-j)/n$. It vanishes on the other blocks. Thus $N_n-G_n$ is the Gram matrix of $F_{n,b_n}/(2n^2)$ in the original diagonal coefficients.

Choose optimal dual matrices $B_n\succeq0$ with $\langle B_n,N_n\rangle=1$ and Plücker orthogonality. They can be taken invariant under reflection of the coefficient labels, since reflection preserves the objective and metric. They can also be taken supported on the nonzero labels. Indeed, for large $n$ the optimum is positive, and projecting away the zero label leaves the commutator objective unchanged. Renormalization would improve it if the projection removed positive metric pairing.

Let $T_{m,n}$ and $T_{p,n}$ be the ordinary trace of $B_n$ on the mixed and pure sign wedges, respectively, and let $T_n=T_{m,n}+T_{p,n}$. On the positive pure wedges put

$$
S_n=\sum_{0<i<j}(B_n)_{ij,ij},\qquad
P_n=\sum_{0<i<j}c_ic_j(B_n)_{ij,ij},\qquad
L_n=\sum_{0<i<j}(c_i+c_j)(B_n)_{ij,ij}.
$$

The same quantities on the negative pure wedges equal $S_n,P_n,L_n$ by reflection. In particular $2S_n=T_{p,n}$. For a fixed integer $d$ let $j_{n,d}$ be the sum of the entries of $B_n$ over both row and column indices in the mixed block $i-j=d$. Define the finite measure

```math
\mu_n=\frac1n\sum_d j_{n,d}\,\delta_{d/n}.
```

Every subsequence admits a further subsequence along which the scalar quantities and $\mu_n$ converge, the latter weakly. Denote the limits by $T_m,T_p,T,P,L$ and $\mu$, with $T=T_m+T_p$. Then $\mu$ is supported on $[-a,a]$, is even, and satisfies $0\le d\mu/dd\le T$ almost everywhere. Every such limit satisfies

**(1)**

```math
\liminf_{h\downarrow0}\frac{1}{2h^2}
\int_{\mathbb R}(2h-|d|)_+\,d\mu(d)
\ \ge\ T_m-T_p+\frac{L^2}{P}.
```

The quotient is defined to be zero when $P=0$. In particular $L^2/P\le T_m+3T_p$. Omitting the sign rescaling in the proof gives (1) with just $T_m-T_p$ on the right.

**Bound on a lag block.** For any feasible PSD matrix $B$ supported on the nonzero labels, let $\mathcal L(z_\alpha z_\beta)=B_{\alpha,\beta}$ on products of wedge coordinates. Write $W_{ij}=z_{+i,-j}$, $U_{ip}=z_{+i,+p}$ and $V_{jq}=z_{-j,-q}$, all with their displayed orientations. Orthogonality to Plücker relations gives

$$
\mathcal L(W_{ij}W_{pq})
=\mathcal L(W_{iq}W_{pj})+\mathcal L(U_{ip}V_{jq}).
$$

Sum over $i-j=p-q=d$. On that set the two maps $(i,p)\mapsto(i,p-d)$ and $(i,p)\mapsto(p,i-d)$ are injective into all mixed pairs. By PSD Cauchy–Schwarz for the two arrays, the absolute sum of the first term is at most $T_m(B)$. For the pure term, the map from $(i,p)$ to $(i-d,p-d)$ is likewise injective, and each unordered pair is counted twice. Thus its absolute sum is at most $2\sqrt{T_+(B)T_-(B)}\le T_p(B)$, where $T_\pm(B)$ are the pure traces on the two signs. The lag sum is nonnegative because it is the evaluation of a square under a PSD matrix. This gives $0\le j_{n,d}\le T_n$. Fix $A$ with $a<A<1$. The normalization bounds $T_n\le(1-A)^{-2}$ for all large $n$, so the measures are bounded and supported in a common compact interval. Reflection makes the measures even. For every continuous compactly supported nonnegative $\psi$,

```math
\int\psi\,d\mu_n\le T_n\frac1n\sum_{d\in\mathbb Z}\psi(d/n).
```

The limit gives domination by $T$ times Lebesgue measure. The supports shrink to $[-a,a]$, which proves all the claimed measure properties.

**Trimming at a fixed test radius.** Fix $h>0$ sufficiently small that $a+h<q$, put $k=\lfloor hn\rfloor$ and $h_n=k/n$, and retain only labels with $|i|>k$. Write $\Pi$ for the induced exterior projection. In normalized coordinates $\widehat B_n=N_n^{1/2}B_n N_n^{1/2}$ has trace one. The cubic trimming estimate gives $`x=\mathop{\mathrm{tr}}\nolimits((I-\Pi)\widehat B_n)=O_A(h_n^3)`$ for these optimizers. Set $\widetilde B_n=\Pi B_n\Pi/(1-x)$. It is feasible with metric pairing one and remains reflection invariant. Its objective differs from the original optimum by $O_A(h_n^3)$, so

$$
\limsup_{n\to\infty}\langle\widetilde B_n,N_n-G_n\rangle\le O_A(h^3).
$$

The constants here and below can be chosen for all sufficiently small $h$. The scalar traces and weighted diagonal sums change by $O_A(h_n^3)$, since $\Pi$ commutes with $N_n$, the original discarded raw trace is at most $(1-A)^{-2}x$, and normalization changes the retained trace by a factor $1/(1-x)$. The same bound applies to $L_n^2/P_n$. To see this, write $m=1-A$. On the cone $S\ge0$, $P\ge m^2S$ and $0\le L\le 2S$, the partial derivatives of $L^2/P$ with respect to $L,P$ are bounded, and the quotient extends continuously at $P=0$ by its bound $4S/m^2$. Therefore it is Lipschitz on that cone.

For a bounded lag test $f$, the raw matrix for $`\int f\,d\mu_n`$ has entries $f(d/n)/n$ on each mixed lag block and zero elsewhere. After conjugation by $N_n^{-1/2}$ its entries are bounded in absolute value by $`\|f\|_\infty/[n(1-A)^2]`$. Each mixed block has at most $`b_n`$ rows, of which at most $`k`$ are discarded. Its retained and discarded diagonal blocks have operator norms $`O_A(\|f\|_\infty)`$ and $`O_A(\|f\|_\infty h_n)`$ by row sums. The block between retained and discarded indices has norm $`O_A(\|f\|_\infty\sqrt{h_n})`$ by its Frobenius bound. The corresponding off-diagonal blocks of $\widehat B_n$ have trace norm at most $\sqrt{x(1-x)}$ by factoring $\widehat B_n$ and using Hilbert–Schmidt Cauchy–Schwarz. The diagonal block trace lost to projection is $x$, equal to the trace added to the retained block by renormalization. Thus, for the trimmed measure $\widetilde\mu_n$,

```math
\left|\int f\,d(\widetilde\mu_n-\mu_n)\right|
\le O_A(\|f\|_\infty h_n^2).
```

In particular, for $f(d)=(2h_n-|d|)_+$ the error is $O_A(h_n^3)$.

**Centered translation.** At order $n$ send the retained positive magnitudes $i$ to $i+k$ and negative magnitudes $j$ to $j-k$. Also consider the reverse translation $k\mapsto-k$. Both substitutions yield feasible raw duals on bandwidth at most $b_n+k$ by exterior pushforward. A mixed lag $d$ moves to $d+2k$ under the first translation. The pair length equals $\min(m_{ij},1-m_{ij})-|d|/(2n)$ with $m_{ij}=(i+j)/(2n)$. The mean is unchanged, so every length, and hence the minimum of two lengths in a block, changes by $(|d|-|d+2k|)/(2n)$. The corresponding expression for the reverse translation has $d-2k$. Averaging the translated metrics changes each mixed diagonal weight by $-h_n^2$ and each pure diagonal weight by $h_n^2$. Therefore, without rescaling, the average of the two translated evaluations at multiplier one equals

```math
\langle\widetilde B_n,N_n-G_n\rangle
+h_n^2(\widetilde T_{p,n}-\widetilde T_{m,n})
+\frac12\int(2h_n-|d|)_+\,d\widetilde\mu_n(d).
```

One may additionally rescale positive coefficients by $r>0$ and negative coefficients by $r^{-1}$ after each translation. Mixed wedges and their commutator objective are unchanged. For the first translation the two pure contributions become
$r^4(\widetilde P_n-h_n\widetilde L_n+h_n^2\widetilde S_n)$
and $r^{-4}(\widetilde P_n+h_n\widetilde L_n+h_n^2\widetilde S_n)$. Their minimum over $r$ is

$$
2\sqrt{(\widetilde P_n+h_n^2\widetilde S_n)^2-h_n^2\widetilde L_n^2}
=2\widetilde P_n+h_n^2
\left(2\widetilde S_n-\frac{\widetilde L_n^2}{\widetilde P_n}\right)
+O_A(h_n^4\widetilde S_n).
$$

The same minimum holds for the reverse translation. If $\widetilde P_n=0$ both contributions vanish. Otherwise the expansion follows by factoring out $\widetilde P_n$, using $\widetilde P_n\ge (1-A)^2\widetilde S_n$ and $\widetilde L_n\le2\widetilde S_n$, and applying Taylor's theorem to the square root on a fixed neighborhood of one. The minimizing scalings remain bounded above and below for small $h$ because each shifted weight lies between fixed positive multiples of the original weight.

By multiplier convergence, $\gamma_{n,b_n+k}\to\gamma(a+h)=1$. The pairings of the translated and rescaled duals with their target metric are uniformly bounded. Each evaluation at multiplier one is at least $(1-\gamma_{n,b_n+k})$ times its target metric pairing, so the lower limit of their average is nonnegative. Use the last two displayed formulas, pass to the chosen subsequence at fixed $h$, and replace the trimmed quantities by the original ones with the preceding errors. This gives

```math
0\le h^2\left(T_p-T_m-\frac{L^2}{P}\right)
+\frac12\int(2h-|d|)_+\,d\mu(d)+O_A(h^3).
```

The same subsequential limits are used for every fixed $h$, since the estimates compare to the untrimmed sequence before taking $n\to\infty$. Dividing by $h^2$ and then taking $h\downarrow0$ proves (1). Finally, the triangular function in (1) has integral $4h^2$ against Lebesgue measure, so the left side is at most $2T$. This gives the stated scalar inequality.

## What remains at coefficient one

The simple-wedge gap makes the matrix $H$ in the one-direction extension test uniformly positive on every fixed band bounded away from one. Suppose that for every possible left endpoint $a$ and arbitrarily small $h>0$ one could find a finite $U\subset V_a$, an old test and an added unit direction in $V_{a+h}\ominus U$ for which the squared projected coupling exceeds the old deficit. The extension formula would then give $\gamma(a+h)>1$ along $h\downarrow0$, forcing $a_-=a_+$. The support and mixed-block estimates narrow the class of tests in which to look for such a coupling. The variation identities give independent necessary conditions on a plateau for optimizers taken through all finite orders.

We have not proved a lower bound on the coupling for the remaining higher-rank tests, an inconsistency among the stationary conditions, or a sign-selection rule for finite orders inside a possible plateau. Thus unconditional convergence of $b_{\rm SOS}(n)/n$ remains open. All claims of this note follow from the displayed estimates and finite-dimensional algebra or Hilbert space arguments. No inference depends on finite-size experiments.
