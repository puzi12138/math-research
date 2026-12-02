# Zero density of real caps on separated cubic graphs

**English** · [简体中文](cubic-density.zh-CN.md) · [Caps in four-dimensional lattice boxes](grid-capacity.md)

Let $`p>3`$ be prime, write $`P=\{0,\ldots,p-1\}`$, and denote the representative of $`r\in\mathbb F_p`$ in $`P`$ by $`[r]_p`$. Choose a nonsquare $`d\in\mathbb F_p^\times`$ and a polynomial $`g(z)=az^3+bz^2+cz+h`$ over $`\mathbb F_p`$ with $`a\ne0`$. For $`X=(x,y)`$ put $`Q(X)=x^2-dy^2`$ and form the integer graph

```math
H_g=\{(X,z,[Q(X)+g(z)]_p):X\in P^2,\ z\in P\}\subset\mathbb R^4.
```

A *real cap* is a set containing no three distinct points on a real affine line. Write $`r_3(k)`$ for the largest size of a subset of $`\{1,\ldots,k\}`$ containing no nonconstant three-term arithmetic progression.

**Theorem.** For $`k=\lfloor p^{1/100}\rfloor`$ and every real cap $`S\subseteq H_g`$,

**(1)**

```math
\left(\frac{|S|}{p^3}\right)^2\le C\,\frac{r_3(k)}{k},
```

where $`C`$ is absolute. In particular, for every $`\varepsilon>0`$ there is a $`p_0(\varepsilon)`$ such that for every prime $`p\ge p_0(\varepsilon)`$, every choice of $`d,g`$ above, and every subset of at least $`\varepsilon p^3`$ graph points, three of its points in distinct $`z`$-layers are collinear over $`\mathbb R`$. The coefficients may vary with $`p`$, and points may be chosen individually in every layer. The density conclusion uses Roth's theorem $`r_3(k)=o(k)`$. [K. F. Roth, *On Certain Sets of Integers* (1953), publication record](https://api.crossref.org/works/10.1112/jlms/s1-28.1.104)

## 1. An integer arc through two selected endpoints

Write $`B(X,u)=xu_1-dyu_2`$. Work first with $`p`$ large enough that $`k\ge16`$ and $`3k<p`$. Fix an integer $`k/4\le t\le k/2`$. Group the selected points by the residues of all four integer coordinates modulo $`3t`$. Take an ordered pair $`P_i=(X_i,z_i,w_i)`$ in the same group. To place it at parameters $`t,-2t`$, set

```math
u=\frac{X_1-X_2}{3t},\qquad e=\frac{z_1-z_2}{3t},\qquad
A=\frac{2X_1+X_2}{3},\qquad Z=\frac{2z_1+z_2}{3}.
```

These are integers or integer vectors, with $`A\in P^2`$ and $`Z\in P`$. Let $`s`$ be the representative of $`ae^3\bmod p`$ in $`[-(p-1)/2,(p-1)/2]`$. Count the pair if $`e\ne0`$, $`3aZ+b\ne0\bmod p`$, and

**(2)**

```math
Q(u)+(3aZ+b)e^2=0\pmod p,\qquad |s|\le p/k^3.
```

The actual endpoint heights determine the integers

```math
D=\frac{w_1-w_2}{3t}-3t^2s,\qquad
W=w_1-tD-t^3s=\frac{2w_1+w_2}{3}+2t^3s.
```

The arc $`\Gamma(j)=(A+ju,Z+je,W+jD+j^3s)`$ then satisfies $`\Gamma(t)=P_1`$ and $`\Gamma(-2t)=P_2`$ as equalities in $`\mathbb Z^4`$. Expanding $`Q(A+ju)+g(Z+je)`$ modulo $`p`$, condition (2) cancels the quadratic coefficient, and the cubic coefficient is $`s`$. The remaining affine difference vanishes at two distinct field parameters, hence

**(3)**

```math
D\equiv 2B(A,u)+g'(Z)e,\qquad W\equiv Q(A)+g(Z)\pmod p.
```

The endpoint formulas also give $`|e|,\|u\|_\infty\le2p/k`$, $`|D|\le3p/k`$, and $`-p/4\le W\le5p/4`$.

For each such labelled arc let $`T_\Gamma`$ consist of the integers $`t\in[k/4,k/2]`$ for which **both** $`\Gamma(t)`$ and $`\Gamma(-2t)`$ belong to $`S`$. Suppose $`v_1<v_2<v_3`$ in $`T_\Gamma`$ satisfy $`v_1+v_3=2v_2`$. The three selected endpoints at parameters $`v_1,v_3,-2v_2`$ have distinct layers because $`e\ne0`$. For distinct real $`i,j,\ell`$, the second divided difference of $`x\mapsto W+xD+x^3s`$ at these parameters equals $`s(i+j+\ell)`$. Here the sum is zero, so the three heights agree with one real affine function of the parameter. The three base coordinates are already affine in it. This gives a real collinear triple using only the selected endpoints, even if the arc leaves the box elsewhere. Thus $`|T_\Gamma|\le r_3(k)`$ whenever $`S`$ contains no collinear triple in three distinct layers.

## 2. Two counting estimates

Use $`e_p(x)=\exp(2\pi i x/p)`$ and unnormalized Fourier transforms. All implicit constants are absolute.

**Norm circles.** For $`R\ne0`$ and $`U,V\subseteq\mathbb F_p^2`$,

**(4)**

```math
\#\{(x,y)\in U\times V:Q(x-y)=R\}
=\frac{p+1}{p^2}|U|\,|V|+O\!\left(p^{3/4}\sqrt{|U|\,|V|}\right).
```

Indeed, $`C_R=\{Q=R\}`$ is a norm fiber in $`\mathbb F_{p^2}^\times`$ and has $`p+1`$ elements. Put $`r(v)=|C_R\cap(v+C_R)|`$. For $`v\ne0`$, subtraction gives the line $`2B(x,v)=Q(v)`$. The restriction of $`Q`$ to that line has nonzero quadratic coefficient because $`Q`$ is anisotropic. Thus $`r(v)\le2`$. Since $`r(0)=p+1`$ and $`\sum_v r(v)=(p+1)^2`$, we have $`\sum_v r(v)^2\le3(p+1)^2`$. The sum of fourth powers of the Fourier magnitudes of $`1_{C_R}`$ equals $`p^2\sum_v r(v)^2`$. These magnitudes are constant on dual orbits of the norm-one group. Each nonzero orbit has size $`p+1`$ since multiplication by $`\gamma-1`$ is invertible for $`\gamma\ne1`$. Each nonzero Fourier coefficient is therefore $`O(p^{3/4})`$. Fourier inversion and Cauchy–Schwarz give (4).

**Short cubic residues.** For a cyclic interval $`I\subset\mathbb F_p`$ and $`\lambda\ne0`$ put $`K(y)=1_I(\lambda y^3)`$. Its Fourier coefficient at $`\xi`$ is $`1_{\xi=0}|I|+O(p^{3/4}\log p)`$. To see this, expand $`1_I`$ in characters. The sum of the absolute values of its normalized coefficients is $`O(\log p)`$ by the geometric-series formula. For $`m\ne0`$, squaring the magnitude of $`\sum_y e_p(my^3+\xi y)`$ and grouping by the difference of the two arguments gives $`p`$ from difference zero. Each nonzero difference gives a quadratic Gauss sum of magnitude $`\sqrt p`$, so the cubic sum is $`O(p^{3/4})`$. Parseval gives the first estimate below for nonnegative weights $`n_z`$. Expanding the indicator of a second cyclic interval $`J`$ gives the second.

**(5a)**

```math
\sum_{z,z'}n_zn_{z'}K(z-z')=\frac{|I|}{p}\Big(\sum_z n_z\Big)^2+
 O\!\left(p^{3/4}\log p\sum_z n_z^2\right)
```

**(5b)**

```math
\#\{e\in J:\lambda e^3\in I\}=\frac{|I|\,|J|}{p}+O(p^{3/4}\log^2p).
```

## 3. Counting endpoint pairs and arcs

Write $`\delta=|S|/p^3`$ and $`I=[-\lfloor p/k^3\rfloor,\lfloor p/k^3\rfloor]\bmod p`$. For a fixed $`t`$ let $`N_t`$ count the ordered endpoint pairs from Section 1. In one residue group let $`n_z`$ count the horizontal points of layer $`z`$, and let $`M=\sum_z n_z`$. For a pair of layers, (2) requires

```math
Q(X_1-X_2)=-\big(a(2z_1+z_2)+b\big)(z_1-z_2)^2\pmod p.
```

Keep the layers with $`\lambda(z_1-z_2)^3\in I`$, where $`\lambda=a/(3t)^3`$ in the field. Exclude $`z_1=z_2`$ and $`a(2z_1+z_2)+b=0`$. The remaining radii are nonzero, so (4) applies. Its errors sum to at most $`O(p^{3/4}(\sum_z\sqrt{n_z})^2)=O(p^{7/4}M)`$. In the main term the excluded layer pairs have total weight at most $`2p^2M`$, since every first layer specifies at most two excluded second layers and $`n_z\le p^2`$. Multiplying (5a) by $`(p+1)/p^2`$ and using $`\sum_z n_z^2\le p^2M`$, the group contributes at least

```math
\frac{(p+1)|I|}{p^3}M^2-O(p^{7/4}\log p\,M).
```

There are at most $`(3t)^4=O(k^4)`$ groups of total size $`\delta p^3`$. Cauchy–Schwarz and $`|I|\asymp p/k^3`$ give

**(6)**

```math
N_t\ge c_0\delta^2p^5/k^7-C_0p^{19/4}\log p .
```

All $`t`$ use the same pool of labelled arcs. By (5b), the number of possible integers $`e`$ with $`|e|\le2p/k`$ and $`ae^3\in I\bmod p`$ is $`O(p/k^4+p^{3/4}\log^2p)=O(p/k^4)`$. Each fixes $`s`$. There are $`O(p^2/k^2)`$ choices for $`u`$. Given $`e,u`$, (2) fixes $`Z\in P`$ uniquely since $`3ae^2\ne0\bmod p`$. Also $`u\ne0\bmod p`$. As $`A`$ runs over $`P^2`$, each residue of $`2B(A,u)+g'(Z)e`$ occurs exactly $`p`$ times. The restriction $`|D|\le3p/k`$ in (3) thus permits $`O(p^2/k)`$ choices of $`A`$. Each fixes the short representative $`D`$ and leaves at most two lifts $`W`$ in its stated range. The total number of arcs is $`O(p^5/k^7)`$.

For $`\delta\ge p^{-1/100}`$ the positive term in (6) is $`\gg p^{5-9/100}`$, which absorbs the error for all sufficiently large $`p`$. Each of the $`\gg k`$ choices of $`t`$ therefore contributes $`\gg\delta^2 p^5/k^7`$ pairs. At fixed $`t`$ the arc uniquely recovers its ordered pair. Summing over $`t`$ gives

```math
k\,\delta^2 p^5/k^7\ll\sum_t N_t
\le\sum_\Gamma |T_\Gamma|\ll (p^5/k^7)r_3(k).
```

This proves (1). When $`\delta<p^{-1/100}`$, the same conclusion follows from $`\delta^2 k\le1\le r_3(k)`$. Enlarging $`C`$ covers the finitely many smaller primes.

**Quantitative consequence.** With natural logarithms, for all sufficiently large $`p`$ and some absolute $`c_1,C_1>0`$, (1) gives

```math
|S|\le C_1p^3\exp\!\left[-c_1\left(\frac{\log p}{\log\log p}\right)^{1/6}\right].
```

This uses the integer progression bound in Theorem 1.4 of Raghavan's preprint. Taking the square root in (1) and using $`\log k\sim(\log p)/100`$ changes the absolute constants. [R. Raghavan, *Improved Bounds for 3-Progressions*, v3, Theorem 1.4](https://arxiv.org/html/2603.27045v3#S1.Thmlemma4)

Whether this family admits caps of size $`p^{3-o(1)}`$ remains open.
