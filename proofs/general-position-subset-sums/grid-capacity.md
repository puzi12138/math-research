# Caps in four-dimensional lattice boxes

**English** · [简体中文](grid-capacity.zh-CN.md) · [The tenth-root subset-sum layer](tenth-root-layer.md)

Let $`B_d(L)=\{0,\ldots,L-1\}^d`$. A *cap* is a set containing no three distinct points on a real affine line. Write $`F_d(L)`$ for the maximum size of a cap in $`B_d(L)`$. Thus $`F_4(L)`$ is the quantity denoted by $`C_4(L)`$ in the tenth-root article. A field cap will mean a set with the corresponding property for lines over the specified finite field.

**Theorem.** As $`L`$ ranges over all positive integers tending to infinity,

```math
\bigl(2^{4/3}-o(1)\bigr)L^{8/3}\le F_4(L)\le 2L^3.
```

The coefficient $`2^{4/3}`$ is the asymptotic coefficient of the largest class in the coloring below. The upper bound for $`F_4(L)`$ follows by partitioning the box into $`L^3`$ lines parallel to the first coordinate axis, each containing at most two cap points. The exact growth of $`F_4(L)`$ remains open. For comparison, the construction on strictly convex surfaces gives exponent $`12/5`$ in dimension four. The power $`8/3`$ also follows from earlier results, as explained in Section 2. [Ghosal–Goenka–Keevash, introduction and Section 5.3](https://arxiv.org/html/2509.06935#S5.SS3)

## 1. A coloring and the necessary modulus

Set $`K=\lfloor(L-1)/2\rfloor`$ and $`b=\lceil(K+1)^{1/3}\rceil`$. Choose the least odd prime $`p>\max\{L,(b+1)K\}`$. The prime number theorem gives $`p=(1+o(1))(L/2)^{4/3}`$. For $`x\in B_4(L)`$ define

```math
(Y_1,Y_2,Y_3)=T(x)=(bx_1-x_2,\ bx_2-x_3,\ bx_3-x_4)\pmod p.
```

Choose a nonsquare $`\delta\in\mathbb F_p^\times`$ and color $`x`$ by $`Y_3-Y_1^2+\delta Y_2^2`$. Each color in the target is a translate of the $`p^2`$-point graph of $`Y_1^2-\delta Y_2^2`$. A vertical line meets it once. Substitution of a line with nonzero horizontal direction $`(r,s)`$ gives a quadratic in the line parameter with nonzero leading coefficient $`r^2-\delta s^2`$, hence at most two intersections. Each target color is a field cap. Pór and Wood use the form $`Y_1^2+Y_2^2`$ for primes congruent to three modulo four. [Pór–Wood, Lemma 5](https://users.monash.edu/~davidwo/papers/PorWood-No3InLine3D-Algo07.pdf#page=4)

Take a real collinear triple in the original box. Its points are $`a,a+sv,a+tv`$ for a primitive integer vector $`v`$ and integers $`0<s<t`$. Indeed, all lattice points on the line differ by integer multiples of $`v`$, by Bézout's identity for its coordinates. We have $`t\|v\|_\infty\le L-1`$, whence $`\|v\|_\infty\le K`$ and $`t<p`$. If $`T(v)=0`$, then each integer $`bv_i-v_{i+1}`$ is divisible by $`p`$ and has absolute value at most $`(b+1)K<p`$. They all vanish, giving $`v=v_1(1,b,b^2,b^3)`$. This contradicts $`v\ne0`$ and $`b^3>K`$. Thus $`T`$ sends the triple to three distinct collinear field points. Every color in the original box is a real cap. Its largest class has at least $`L^4/p`$ points, giving the theorem's lower bound.

**Which linear maps preserve distinctness?** Let $`L\ge3`$ and $`A:\mathbb F_p^4\to\mathbb F_p^3`$ be linear. On any real line containing $`m\ge3`$ points of the box, order all its lattice points in the box as $`a+jv`$, $`0\le j<m`$, with $`v`$ primitive. Every triple on this line has three distinct images exactly when $`A(v)\ne0`$ and $`p\ge m`$. If $`A(v)\ne0`$, the list of images has period exactly $`p`$. For $`m>p`$, the first and the $`(p+1)`$st points collide.

The corresponding criterion for the entire box is $`p\ge L`$ together with $`A(v)\ne0`$ for every primitive integer $`v`$ with $`0<\|v\|_\infty\le K`$, where $`v`$ is reduced modulo $`p`$. Coordinate lines contain $`L`$ points, no line contains more, and every such $`v`$ occurs in a translate of $`0,v,2v`$ inside the box. In particular, $`A`$ must be injective on $`B_4(K+1)`$. A collision there gives a nonzero integer difference $`u`$ with $`\|u\|_\infty\le K`$. A translate of $`0,u,2u`$ then fits in $`B_4(L)`$ and has three equal images. Counting the small box gives

```math
p^3\ge(K+1)^4,\qquad p\ge\lceil L/2\rceil^{4/3}.
```

The prime chosen for $`T`$ attains this necessary scale asymptotically among linear maps preserving distinctness on all collinear triples. Split each coordinate interval of the original box into two intervals of diameter at most $`K`$. The map is injective on each of the resulting sixteen boxes. Every target point has at most sixteen preimages, and every color has at most $`16p^2`$ points. Since $`L^4/(16p^3)\to1`$, the average $`L^4/p`$ and this upper bound are asymptotic. In particular the largest color has $`(2^{4/3}+o(1))L^{8/3}`$ points.

## 2. Lifting caps and choosing a lattice center

**A lifting inequality.** For integers $`d,L\ge2`$, put $`s=\lfloor(L/2)^{1/(d-1)}\rfloor`$ and $`R=(s-1)(L-1)+1`$. Then

```math
F_d(L)\ge 2F_{d-1}(R).
```

Define the real linear map $`U_i(x)=s x_i-x_{i+1}`$ for $`1\le i<d`$. For each point $`y\in B_{d-1}(R)`$, take the least nonnegative solution to the congruence

```math
x_d\equiv-\sum_{j=1}^{d-1}s^{d-1-j}y_j\pmod{s^{d-1}},
```

and also take this solution plus $`s^{d-1}`$. Both choices lie in $`[0,L-1]`$ since $`2s^{d-1}\le L`$. Recover the earlier coordinates in reverse order by $`x_i=(y_i+x_{i+1})/s`$. The numerator $`x_d+\sum_{j=i}^{d-1}s^{d-1-j}y_j`$ is divisible by $`s^{d-i}`$ by the congruence, so every $`x_i`$ is integral. Since $`0\le y_i\le(s-1)(L-1)`$, induction gives $`0\le x_i\le L-1`$. This also covers $`s=1`$.

Select these two preimages for every point of a cap in $`B_{d-1}(R)`$. On a real line $`U`$ is either constant or injective. A constant image permits at most the two selected points of one fiber, and three distinct images on a line contradict the cap property. This proves the inequality. In dimension four, $`R\asymp L^{4/3}`$ and Pór and Wood's bound $`F_3(R)\gg R^2`$ already yields $`F_4(L)\gg L^{8/3}`$. [Pór–Wood, Theorem 1 and Lemma 8](https://users.monash.edu/~davidwo/papers/PorWood-No3InLine3D-Algo07.pdf#page=5)

**Short representatives of directions.** Choose an odd prime $`q\asymp K^{4/3}`$ with $`q\le K^{4/3}`$ and a nonsquare $`\delta\in\mathbb F_q^\times`$. The $`q^2`$ projective directions

```math
[1:u:v:u^2-\delta v^2],\qquad u,v\in\mathbb F_q,
```

have any three linearly independent. Their first coordinates are one, and the remaining coordinates are points of the field cap from Section 1. The short-representative lemma gives a nonzero integer representative in $`[-K,K]^4`$ for each direction, up to a nonzero scalar modulo $`q`$. Every triple of these representatives is linearly independent over the reals because some three-by-three minor is nonzero modulo $`q`$. Translating the box into $`B_4(L)`$ gives another derivation of $`F_4(L)\gg L^{8/3}`$. [Sudakov–Tomon, Lemma 4.1](https://arxiv.org/html/2207.13077#S4)

For every **specified lattice point** $`o\in B_4(L)`$, the largest size of a set whose vectors relative to $`o`$ have every three linearly independent is $`\Theta(L^{8/3})`$, uniformly in $`o`$. For the lower bound, partition the short representatives into at most sixteen sign classes, assigning zero a fixed sign. Keep a largest class and reflect each coordinate to the side of $`o`$ offering at least $`K`$ lattice steps. Translation by $`o`$ places the set inside the box and preserves the required independence relative to $`o`$. For the upper bound, the linear-subspace covering theorem covers the lattice points in $`[-L,L]^4`$ by $`O(L^{8/3})`$ two-dimensional linear subspaces. Apply the cover to $`S-o`$, where each such plane can contain at most two points under the independence condition. For an arbitrary nonempty $`S\subset B_4(L)`$, the same cover shows that some affine two-plane through $`o`$ contains $`\gg |S|/L^{8/3}`$ of its points. [Balko–Cibulka–Valtr, lattice-subspace covering theorem](https://arxiv.org/abs/1703.04767)

## 3. Caps in standard representatives of a subgroup coset

Let $`H`$ be a subgroup of order $`N`$ in $`(\mathbb R/\mathbb Z)^j`$, with $`j\ge1`$. Represent the coordinates of a coset $`a+H`$ in $`[0,1)`$. Any real cap among these representatives has size at most

```math
C_j N^{1-1/j}.
```

The constant depends only on $`j`$. By scaling each coordinate by its modulus, this statement also applies to standard integer representatives of a subgroup coset in a product of finite cyclic groups.

For $`N\ge2`$, divide each coordinate interval into $`k=\lfloor(N-1)^{1/j}\rfloor`$ equal half-open intervals. Since $`k^j<N`$, two representatives fall in the same small box. Let $`u`$ be their actual difference in $`\mathbb R^j`$. It represents a nonzero $`h\in H`$ and satisfies $`|u_i|<1/k`$. Addition by $`h`$ permutes the coset in cycles. Mark an edge whenever adding $`u`$ requires reducing some coordinate back into $`[0,1)`$.

If the projection of $`H`$ on the $`i`$th circle has order $`m_i`$, its coset coordinates form a translated grid of spacing $`1/m_i`$, each value occurring $`N/m_i`$ times. The number $`m_i u_i`$ is an integer. The half-open interval of starting values that cross a boundary has length $`|u_i|`$ and contains exactly $`m_i|u_i|`$ grid values. Thus this coordinate marks $`N|u_i|`$ edges. Every cycle has a marked edge because a cycle of positive length taking only the nonzero real step $`u`$ cannot close. Delete all marked edges. The remaining paths, counting isolated vertices, are as numerous as the deleted edges. Each path lies on a real line in direction $`u`$ and contributes at most two cap points. The cap therefore has size at most $`2N\sum_i|u_i|<2jN/k\ll_j N^{1-1/j}`$. Taking $`C_j`$ large enough covers $`N=1`$.

## 4. Graphs with affine horizontal sections

For each odd prime $`p`$ and arbitrary functions $`A,B,C:\mathbb F_p\to\mathbb F_p`$, consider the graph in $`B_4(p)`$ defined by

```math
w\equiv A(z)x+B(z)y+C(z)\pmod p.
```

**Theorem.** Every real cap in every such graph has size $`O(p^{7/3})`$. For every sufficiently large prime $`p`$, some choice of the three functions admits a cap of size $`\Omega(p^{7/3})`$. Thus the maximum over both the graphs and their caps is $`\Theta(p^{7/3})`$, with absolute constants.

For the upper bound, fix $`z`$. The three active coordinates $`(w,x,y)`$ run through standard representatives of a coset of a subgroup of order $`p^2`$. Section 3 with $`j=3`$ gives $`O(p^{4/3})`$ points in any cap in this section. Sum over the $`p`$ sections.

For the lower bound put $`b=\lfloor p^{1/3}\rfloor`$ and $`\ell(w,x,y)=w+bx+b^2y`$. Choose the graph $`\ell(w,x,y)\equiv z^3\pmod p`$. Write $`p=a_0+b a_1+b^2a_2`$ with $`0\le a_0,a_1<b`$ and $`a_2=O(b)`$. The lattice $`\ell\equiv0\pmod p`$ in $`\mathbb Z^3`$ has basis

```math
(-b,1,0),\qquad(0,-b,1),\qquad(a_0,a_1,a_2).
```

All three vectors belong to the lattice. Their determinant is $`p`$, which is the index of the lattice since the coefficient of $`w`$ is one. Each basis vector has sup norm $`O(b)`$. In any coset, write the displacement from a coset point to the center of $`B_3(p)`$ in this basis and round the three real coefficients to the nearest integers. This gives a coset point within $`O(b)`$ of the center. Starting there and taking between zero and $`\lfloor c p^{2/3}\rfloor-1`$ steps along each basis vector places an invertible affine image of a three-dimensional integer box inside the coset and $`B_3(p)`$. Indeed the total sup-norm displacement is $`O(c p^{2/3}b)<p/4`$ for a sufficiently small absolute $`c>0`$. The three-dimensional grid theorem supplies a real cap of size $`\gg p^{4/3}`$ in each such box. [Pór–Wood, Theorem 1 and Lemma 8](https://users.monash.edu/~davidwo/papers/PorWood-No3InLine3D-Algo07.pdf#page=5)

Use the layers $`1\le z\le\lfloor(p-1)/3\rfloor`$. No three distinct field points $`(z,z^3)`$ with these layer indices are collinear. A nonvertical line through three of them would make their indices the three roots of $`t^3-\alpha t-\beta`$. The roots sum to zero in the field, while their integer sum lies strictly between zero and $`p`$. A vertical line meets the graph only once.

If three selected integer points were real collinear, all two-by-two minors of their two difference vectors would vanish modulo $`p`$. Standard representatives keep their three reductions distinct. On the resulting field line the linear map $`(w,x,y,z)\mapsto(z,\ell(w,x,y))`$ is constant or injective. A constant image puts the original points in one layer, where a real cap was selected. Three distinct images would be three collinear points of the restricted cubic graph. Thus the selected caps from $`\gg p`$ layers combine to give $`\gg p^{7/3}`$ points.

## 5. Polynomial graphs at moduli divisible by a square

Let $`m^2\mid L`$ with $`m\ge2`$. For any polynomial $`f\in\mathbb Z[x_1,x_2,x_3]`$, every real cap $`S`$ in the graph of $`w\equiv f(x)\pmod L`$ in $`B_4(L)`$ satisfies

```math
|S|\ll L^3m^{-3/4}.
```

The constant is absolute, even when the degree and coefficients of $`f`$ vary with $`L`$. For the proof, put $`q=L/m`$, so $`L\mid q^2`$. Write each input uniquely as $`x=a+qu`$, where $`a\in B_3(q)`$ and $`u\in B_3(m)`$. For fixed $`a`$, let $`r`$ be the least nonnegative residue of $`f(a)`$ modulo $`q`$. The output takes the form $`w=r+qv`$ with $`0\le v<m`$. Expanding each monomial modulo $`L`$ gives

```math
v\equiv \frac{f(a)-r}{q}+\nabla f(a)\cdot u\pmod m.
```

Thus for each $`a`$, the representative pairs $`(u,v)`$ form a coset of a subgroup of order $`m^3`$ in $`(\mathbb Z/m\mathbb Z)^4`$. Translation and scaling by $`q`$ preserve real collinearity. Section 3 bounds the number selected in this block by $`O(m^{9/4})`$. Summing the $`q^3`$ blocks gives the claim. At every square side length $`L=m^2`$ the bound becomes $`O(L^{21/8})`$, whose exponent is $`1/24`$ below $`8/3`$. This graph uses modulus $`L`$ while the coloring of Section 1 uses $`p\asymp L^{4/3}`$.

## 6. Consequences for the tenth-root subset-sum layer

Let $`M(n,h)`$ be the minimum number of distinct sums of exactly $`h`$ different points of a planar $`n`$-point cap. Take $`h=\lfloor n^{1/10}\rfloor`$. For fixed $`\varepsilon>0`$, the theorem supplies at least $`n`$ points in a four-dimensional box of side $`L=\lceil(2^{-1/2}+\varepsilon)n^{3/8}\rceil`$ for every sufficiently large $`n`$, since $`(2^{4/3})^{-3/8}=2^{-1/2}`$. Keep $`n`$ cap points and project linearly to the plane. A generic choice preserves every triple because its two independent difference vectors have independent images outside the zero set of a nonzero determinant polynomial. The projection can only decrease the number of sums. Each coordinate of an original sum has at most $`h(L-1)+1`$ possible integer values, so

```math
M(n,h)\le (h(L-1)+1)^4,\qquad
\limsup_{n\to\infty}\frac{M(n,h)}{n^{19/10}}\le \frac14
```

by letting $`\varepsilon\downarrow0`$. The exponent $`4(1/10+3/8)=19/10`$ and the coefficient $`(2^{-1/2})^4=1/4`$ come from this four-coordinate count. The three-dimensional construction gives the smaller upper exponent $`9/5`$. The unconditional bounds for this layer are

```math
n^{26/15}\ll M(n,\lfloor n^{1/10}\rfloor)\ll n^{9/5}.
```

More generally, if $`F_4(L)\gg L^\sigma`$ for a fixed $`\sigma>0`$ at every sufficiently large integer side length, the same argument with $`L\asymp n^{1/\sigma}`$ gives exponent $`2/5+4/\sigma`$. This four-coordinate count improves on $`9/5`$ when $`\sigma>20/7`$ and reaches $`26/15`$ at $`\sigma=3`$. The converse at the matching order and the corresponding equivalence of growth exponents are proved in the tenth-root article. [The tenth-root layer and four-dimensional lattice caps, Sections 3 and 4](tenth-root-layer.md)

For the integer representatives of separated cubic graphs, a three-term progression forces a real collinear triple. This gives a uniform zero-density bound for cap subsets. [Separated cubic graphs](cubic-density.md)
