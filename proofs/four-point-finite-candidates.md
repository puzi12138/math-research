# A finite set of candidate weights for each four-point support

**English** · [简体中文](four-point-finite-candidates.zh-CN.md) · [Fixed-support decision and witness span](four-point-fixed-support-decision.md)

**Theorem.** Fix integers $`0<u<v<w`$. One can effectively construct a finite set $`E_{u,v,w}`$ of real algebraic pairs with the following property. If $`X,Y`$ are independent, finitely supported integer-valued random variables, $`X`$ has support $`\{0,u,v,w\}`$, and $`X+Y`$ is uniform on its support, the two internal weights of $`X`$, divided by its probability at zero, belong as a pair to $`E_{u,v,w}`$. The construction takes only the three exponents as input. It allows both weights to vary and places no bound on the degree of the other factor. Membership in the resulting set is a necessary condition for realization.

## Normalization and the first missing coefficient

Translate the minimum of $`Y`$ to zero and divide each probability generating polynomial by its own constant coefficient. Independence and the unique representation of the smallest sum give

```math
C=P_{s,t}B,\qquad P_{S,T}=1+Sx^u+Tx^v+x^w,\qquad c_n=[x^n]C\in\{0,1\}.
```

Indeed, both factors have constant coefficient 1, so all their coefficients lie in $`[0,1]`$. Their leading coefficients multiply to 1, hence each equals 1. We have $`0<s,t\le1`$. Both are algebraic integers, by expressing the coefficients of the monic divisor $`P_{s,t}`$ in terms of roots of the monic integral $`C`$. Ascending coefficient comparison gives $`b_n=[x^n]B\in\mathbb Z[s,t]`$. When $`s=t=1`$, it gives $`b_n\in\{0,1\}`$ throughout.

Restrict $`B,C`$ to degrees divisible by $`\gcd(u,v,w)`$ and divide those exponents and the exponents of $`P`$ by this divisor. The resulting product identity has the same weights and constant terms, so we may assume $`\gcd(u,v,w)=1`$. If $`u+v=w`$, the term $`x^w b_0`$ fills $`c_w`$, which forces $`b_u=b_v=0`$. Degree $`u`$ gives $`s=1`$. The recurrence below $`v`$ gives integral cofactor coefficients. Thus at $`v`$, the only fractional contribution could be $`t`$, and $`t=1`$ follows. Take $`E_{u,v,w}=\{(1,1)\}`$ in this case.

Henceforth $`u+v\ne w`$. Given a length $`L`$, enumerate all binary prefixes $`f_0=1,f_1,\ldots,f_{L-1}`$ and set

```math
F=\sum_{j\lt L} f_j x^j+\frac{x^L}{1-x},\qquad V=(1-x)F,\qquad G_n(S,T)=[x^n]F/P_{S,T}.
```

Here $`G_n`$ is an integral polynomial, set to zero at negative indices. Match the prefix to an actual $`C`$ and let $`N\ge L`$ be the first index with $`c_N=0`$. Such an index exists since $`C`$ is finite. Up to degree $`N-1`$ the coefficients of $`F/P_{s,t}`$ are those of $`B`$. At degree $`N`$ all four nonnegative contributions to $`c_N`$ vanish, so

**(1)**

```math
G_{N-u}(s,t)=G_{N-v}(s,t)=G_{N-w}(s,t)=0.
```

## A finite union of curves

For each residue class modulo $`u`$ choose a representative $`d=qv+\ell w`$ with $`q,\ell\ge0`$. Such representatives exist by the gcd condition. When $`n=d+ku`$ and $`k\ge0`$, formal expansion gives

```math
[S^kT^q]G_n=(-1)^{k+q}\binom{k+q}{q}[x^{\ell w}]F(1+x^w)^{-k-q-1}.
```

The last coefficient is a polynomial of degree $`\ell`$ in $`k`$, whose highest term comes from $`f_0=1`$. It depends on only the first $`\ell w+1`$ digits of $`F`$. Taking maxima over their finitely many values and all residues gives an effective $`L_0`$ such that $`G_{N-u}`$ is a nonzero polynomial for every $`N\ge L_0`$, uniformly in the binary sequence. Choose $`L\ge L_0`$.

Set $`J_F=\mathop{\mathrm{Res}}\nolimits_x(P_{S,T},V)`$. Over $`\mathbb C`$ its factors, apart from a nonzero constant, are the affine linear forms $`1+S\zeta^u+T\zeta^v+\zeta^w`$ for the roots $`\zeta`$ of $`V`$, counted with multiplicity. Each $`\zeta\ne0`$ since $`V(0)=1`$. This also covers constant $`V`$, for which the resultant is a nonzero constant.

We give an effective upper threshold above which $`J_F(s,t)`$ must vanish. For every embedding of $`\mathbb Q(s,t)`$ into $`\mathbb C`$, the conjugate $`P`$ still divides $`C`$, so all its roots have modulus less than 2 by dominance of the highest term of a monic binary polynomial on $`|x|\ge2`$. Their elementary symmetric sums bound both conjugate parameters by $`R_0=3^w`$. Non-symmetry provides an exponent $`j_0\in\{u,v\}`$ whose reflection $`w-j_0`$ is absent. Let $`a`$ be its positive weight. If more than half its conjugate values, counted over the embeddings, had modulus below $`R_0^{-1}`$, their product with the remaining values of modulus at most $`R_0`$ would have modulus below 1. Its nonzero integer norm therefore implies that at least half the embeddings have $`|\sigma(a)|\ge R_0^{-1}`$.

Put $`\delta=(4\cdot6^w)^{-1}`$, $`c=1-\delta`$ and $`r=c^{1/w}`$. Each of these embeddings has a root of modulus less than $`r`$. Otherwise all subset products of root moduli would lie in $`[c,c^{-1}]`$, since the full product is 1. The conjugate-reciprocal polynomial $`P^*(x)=x^w\overline{P(1/\bar x)}`$ is monic, and root products $`z`$ and $`1/\bar z`$ differ by at most $`c^{-1}-c<3\delta`$. The elementary symmetric sums of each degree for $`P,P^*`$ would therefore differ by at most $`2^w 3\delta<3^{-w}`$. This contradicts their difference $`|\sigma(a)|`$ at $`j_0`$.

Write $`W=\sum_j |[x^j]V|2^j\ge1`$. In every embedding the resultant has modulus at most $`W^w`$. In at least half the embeddings there is a root $`\alpha`$ with $`|\alpha|<r`$. Since $`C(\alpha)=0`$ and $`F-C`$ has zero coefficients before $`N`$ and binary coefficients thereafter,

```math
|V(\alpha)|=|(1-\alpha)(F-C)(\alpha)|\le\frac{2r^N}{1-r}\le\frac{2w}{\delta}r^N .
```

Multiply by $`W^{w-1}`$ for the remaining roots. Choose an integer $`h`$ with $`(2w/\delta)W^{2w-1}c^h<1`$ and put $`N_F=wh`$. For $`N\ge N_F`$ the norm of the algebraic integer $`J_F(s,t)`$ has modulus less than 1, hence $`J_F(s,t)=0`$. For $`L\le N<N_F`$, equation (1) supplies the nonzero polynomial $`G_{N-u}`$. These two ranges give a finite union of effectively computable algebraic curves containing every realizable pair.

## Boundary weights

If $`t=1`$, the resultant on this line is a nonzero univariate polynomial because each linear factor retains a nonzero coefficient of $`S`$. For early gaps we also need a predecessor nonzero after restriction. For each residue modulo $`u`$ choose $`d=iv+jw`$ with $`0\le i,j<u`$ in that residue. Let $`d_*`$ be their maximum, $`J=\lfloor d_*/v\rfloor`$, and $`K=J2^{J+1}`$. For $`n=d+ku\ge d_*+uK`$, expansion gives

```math
(-1)^k[S^k]G_n(S,1)=\sum_{j=0}^{J}(-1)^j\binom{k+j}{j}q_j,\qquad
q_j=[x^d]F(x)(x^v+x^w)^j .
```

Here $`0\le q_j\le2^j`$, and the representation of $`d`$ and $`f_0=1`$ ensure some $`q_j>0`$. If $`j_*`$ is its largest positive-coefficient index, the term is alone when $`j_*=0`$. Otherwise, for $`j<j_*`$ the ratio of the binomial factors to the one at $`j_*`$ is at most $`J/(k+1)`$. The sum of absolute lower terms divided by the leading binomial factor is strictly less than $`2^{J+1}J/(k+1)\le1`$, while $`q_{j_*}\ge1`$. Thus $`G_n(S,1)\ne0`$. Start with $`L\ge d_*+uK+u`$ to handle every early gap by $`G_{N-u}(S,1)`$. Taking the finite union of the roots obtained in the two ranges settles this boundary. For $`s=1`$, use representatives modulo $`v`$ built from $`u,w`$, use $`J=\lfloor d_*/u\rfloor`$, and use $`G_{N-v}(1,T)`$. The coefficient of $`T`$ in each restricted resultant factor is $`\zeta^v\ne0`$.

## A predecessor that does not vanish identically on a given curve

Let $`\mathcal D`$ be any irreducible complex curve from the first reduction that meets the real open square $`(0,1)^2`$. We show there is an effective $`L_{\mathcal D}`$ such that, for every binary $`F`$ with $`f_0=1`$ and every $`N\ge L_{\mathcal D}`$, at least one of the three polynomials in (1) is nonzero on $`\mathcal D`$ as a polynomial function.

A nonconstant coordinate projection of the curve attains all but finitely many complex values, as follows by solving its defining polynomial away from the zeros of a leading coefficient. Thus a coefficient of $`P`$ can become arbitrarily large on the curve. Its product of root moduli stays 1, so its least root modulus can become arbitrarily small. Take a smooth parameter disk where that modulus is less than $`1/2`$ and less than the modulus of any constant root. A root constant on a disk is constant on the entire irreducible curve, by its linear equation in $`S,T`$. Shrink the disk at a point with the maximum number of distinct roots there. Disjoint contours and Rouché's theorem keep multiplicities fixed, and the contour integral for each cluster sum gives holomorphic root functions. Avoid equal-modulus loci of nonconstant ratios of distinct roots: each is closed with empty interior by the open mapping theorem. Thus the roots tied for least modulus at the chosen point have the form $`cr`$ with fixed $`|c|=1`$ throughout a neighborhood and a nonconstant root function $`r`$.

All rows $`(1,c^u,c^v,c^w)`$ annihilate $`(1,Sr^u,Tr^v,r^w)`$. The latter vectors span at least two dimensions since their first coordinate is 1 and their last is nonconstant. Hence the rows have rank at most two. If there are three or more distinct roots tied for least modulus, their last three coordinates give distinct points (by the gcd condition) on an affine line through $`(1,1,1)`$. Parameterize it by $`(1,1,1)+z(a_1,a_2,a_3)`$. Each varying coordinate imposes the circle $`|1+za_i|=1`$ on $`z`$. Three common points force all these circles to coincide, and their centers $`-1/a_i`$ then coincide. Hence all varying coordinates agree. At any row different from the one for $`c=1`$, subtract the equations $`P(cr)=P(r)=0`$. The terms among $`Sr^u,Tr^v,r^w`$ belonging to varying coordinates sum to zero, and the other terms sum to $`-1`$. Exactly two coordinates vary: no single term is identically zero, and there must be a remaining term.

If the $`u`$ coordinate is fixed, the two relations give $`S=-r^{-u}`$ and $`T=-r^{w-v}`$. Thus $`S^{w-v}T^u=(-1)^{w-v+u}`$ holds on the entire curve by irreducibility, which is impossible at its point in $`(0,1)^2`$. A fixed $`v`$ coordinate similarly forces $`T^{w-u}S^v=(-1)^{w-u+v}`$. A fixed $`w`$ coordinate forces $`r^w=-1`$, contrary to nonconstancy. This excludes three tied roots.

At a multiple least root $`r`$, differentiation with respect to $`x`$ adds the row $`(0,u,v,w)`$ to the annihilator. A third-order root also adds $`(0,u(u-1),v(v-1),w(w-1))`$. These two rows and $`(1,1,1,1)`$ are independent. A double root tied with another distinct root would force $`(c^u-1,c^v-1,c^w-1)`$ to be a nonzero multiple of $`(u,v,w)`$, yielding three distinct collinear points on the unit circle. Thus the least-modulus roots have one of three forms: one simple root, one double root, or two simple roots.

An algebraic point on $`\mathcal D`$ with one of these patterns can be found effectively. Specify all roots with multiplicities by coefficient identities. Specify the common least modulus $`\rho<1/2`$, and strict inequalities for every other modulus, by real polynomial equalities and inequalities on real and imaginary parts. The curve is defined over algebraic numbers. The existence just proved guarantees an algebraic solution by real closed field quantifier elimination.

Fix this point. Choose $`\rho<r_0<1`$ below all other root moduli. For every binary $`F`$ in question, $`|F(z)|\ge(1-2\rho)/(1-\rho)>0`$ on $`|z|=\rho`$, while $`|F(z)|\le1/(1-r_0)`$ on $`|z|\le r_0`$. Subtract the principal parts of $`F/P`$ at the least roots. Cauchy's estimate bounds the remaining coefficients uniformly by $`O(r_0^{-n})`$. For a single simple root $`z`$ the leading term is $`Az^{-n}`$ with $`|A|`$ bounded below uniformly. For a single double root it is $`((n+1)A+D)z^{-n}`$ with $`|A|`$ bounded below and $`|D|`$ bounded above using the bounds on $`F,F'`$. In each case $`G_n`$ is nonzero at this fixed point for every sufficiently large $`n`$, uniformly in $`F`$.

For two simple roots $`z_1,z_2`$ the vector of the three predecessors multiplied by $`\rho^N`$ has main term

```math
\begin{pmatrix}z_1^u&z_2^u\\z_1^v&z_2^v\\z_1^w&z_2^w\end{pmatrix}
\begin{pmatrix}A_1(\rho/z_1)^N\\A_2(\rho/z_2)^N\end{pmatrix}
```

with error $`O((\rho/r_0)^N)`$. The matrix has rank two. Otherwise the $`u,v,w`$ powers of $`z_2/z_1`$ coincide, and comparing $`P(z_1)=P(z_2)=0`$ makes their common value 1. The gcd condition would give $`z_1=z_2`$. A left inverse and the uniform positive lower bounds on $`|A_i|`$ now bound the norm of the main term away from zero. All constants here can be bounded effectively at the algebraic point: on $`|z|=r_0`$ use the product of the positive radial distances to the roots as a lower bound for $`|P(z)|`$, and bound $`|F'(z)|`$ by $`(1-r_0)^{-2}`$. This yields $`L_{\mathcal D}`$.

## From curves to finitely many points

For each $`\mathcal D`$, start again with $`L\ge\max(L_0,L_{\mathcal D})`$ and enumerate the associated prefixes. For the finitely many early gap indices take a predecessor from (1) whose restriction to $`\mathcal D`$ is nonzero, using exact polynomial division to identify one. Its intersection with $`\mathcal D`$ is finite. For arbitrarily late gaps use $`J_F`$. Its zero set is a union of fixed-root lines, hence meets any nonlinear $`\mathcal D`$ in finitely many points. This also applies when $`\mathcal D`$ is a line carrying no constant root. It remains to give an effective late-gap test on a line carrying a constant root $`\zeta`$.

The line equation is $`T=-\zeta^{u-v}S-\zeta^{-v}(1+\zeta^w)`$. On a realizable line $`\zeta`$ is an algebraic integer unit because the realized polynomial is monic with integral algebraic coefficients and constant term 1. The constant roots are found by taking the monic gcd $`D`$ of the two coefficient polynomials of this pencil in $`S`$. They are simple in the coefficient of $`S`$, since its nonzero roots satisfy $`x^{v-u}=\zeta^{v-u}`$. Thus all constant roots differ from $`\zeta`$ by roots of unity. Discard lines with a nonunit constant root. In a number field $`K`$ containing the constant roots, the line equation gives $`T(S)\in\mathcal O_K[S]`$. Monic division gives

```math
\widehat P_S=P_{S,T(S)}/D\in\mathcal O_K[S][x],\qquad
\widehat J(S)=\mathop{\mathrm{Res}}\nolimits_x(\widehat P_S,V).
```

Here $`m=\deg_x\widehat P_S\ge1`$ since the pencil varies. Its lack of constant roots makes $`\widehat J`$ nonzero, and $`\widehat J(s)`$ is an algebraic integer at every realizable point.

If an embedding of $`K`$ has $`|\sigma(\zeta)|>1`$, then $`|\sigma(D(0))|>1`$. For *every* extension of this embedding to $`K(s)`$ the product of the root moduli of the monic residual factor is $`|\sigma(D(0))|^{-1}`$. Consequently a residual root has modulus at most $`\eta=|\sigma(D(0))|^{-1/m}<1`$. These extensions account for exactly $`1/[K:\mathbb Q]`$ of all embeddings of $`K(s)`$. In every embedding, $`|\widehat J(s)|`$ is bounded by $`W^m`$ since its root factors come from $`C`$. For the specified fraction the bound improves to $`2\eta^N W^{m-1}/(1-\eta)`$ by the same tail estimate as before. Choose $`N`$ so large that this bound times $`(W^m)^{[K:\mathbb Q]-1}`$ is less than 1. The integer norm then forces $`\widehat J(s)=0`$.

If no embedding has $`|\sigma(\zeta)|>1`$, the unit norm forces modulus 1 at every embedding. The same holds for every root of $`D`$. At least half the embeddings of $`K(s)`$ still have a root of $`P`$ of modulus less than the original radius $`c^{1/w}`$, since each embedding of $`\mathbb Q(s,t)`$ has the same number of extensions. These roots belong to $`\widehat P`$. Repeat the half-embedding norm bound using $`m`$ root factors and that same radius. This gives an effective threshold beyond which $`\widehat J(s)=0`$ in this case as well.

On each such line the finitely many early indices use (1), now with the threshold for $`\widehat J`$; every later index uses the one nonzero univariate $`\widehat J`$. Finally take the union over the finitely many curves, prefixes and boundary cases, retaining the real points in $`(0,1]^2`$. All intersections, factorizations and comparisons involved concern algebraic numbers or polynomials over them. This completes the construction for the fixed support. The set may contain pairs that admit no finite nonnegative cofactor, and it varies with the three exponents.
