# Eight diagonal directions and the limiting constant for four-dimensional lattice caps

**English** · [简体中文](affine-caps.zh-CN.md) · [Topics](../../README.md)

Let $`B_L=\{0,\ldots,L-1\}^4`$. A cap is a subset with no three distinct points on one real affine line. Write $`F_4(L)`$ for the largest size of a cap in $`B_L`$.

**Theorem.** As $`L`$ ranges over the positive integers,
```math
\liminf_{L\to\infty}\frac{F_4(L)}{L^{8/3}}\ge
\frac{15}{16}\,2^{5/3}=2.97637697\ldots .
```
Moreover, the normalized capacity has a limit in the extended real numbers, with
```math
\lim_{L\to\infty}\frac{F_4(L)}{L^{8/3}}
=\sup_{r\in\mathbb Z_{\ge1}}\frac{F_4(r)}{r^{8/3}}.
```
The first statement raises the coefficient guaranteed by an earlier construction from $`2^{4/3}\approx2.51984210`$. The second means that a coefficient attained in any finite box propagates to all sufficiently large scales, up to an arbitrarily small loss. The supremum may be infinite. The best known exponents for the unrestricted box still range from $`8/3`$ to $`3`$, the latter coming from the $`L^3`$ axis-parallel lines, each holding at most two cap points. The exponent $`8/3`$ already follows from the short-representative lemma of Sudakov and Tomon combined with a finite-field cap. The strictly convex construction discussed by Ghosal, Goenka and Keevash gives $`12/5`$ in dimension four. [Sudakov and Tomon, Lemma 4.1](https://arxiv.org/html/2207.13077#S4) · [Earlier construction and origins of the exponent](grid-capacity.md) · [Ghosal, Goenka and Keevash, §5.3](https://arxiv.org/html/2509.06935#S5.SS3)

The construction projects the integer box into three-dimensional space over a prime field. A body-centred kernel lattice allows eight diagonal directions to collapse. All collinear triples lost in the projection have their middle points in one small central cube. Removing that cube repairs all eight directions at once. A second choice of kernel lattice fits a copy of an arbitrary integer template in every fiber and gives the limit formula.

## Independent choices in the fibers

Let $`p\ge L`$ be an odd prime and let $`T:\mathbb F_p^4\to\mathbb F_p^3`$ be surjective. For a nonsquare $`d`$ and $`c\in\mathbb F_p`$, set
```math
C_c=\{(u,v,u^2-dv^2+c):u,v\in\mathbb F_p\}.
```
These $`p`$ sets partition the target. Each is a finite-field cap of size $`p^2`$. A vertical line meets it once. On any other line the equation for intersection has quadratic coefficient $`a^2-db^2\ne0`$, where $`(a,b)\ne(0,0)`$ is the horizontal direction. Pór and Wood use $`d=-1`$ for $`p\equiv3\pmod4`$. [Pór and Wood, Lemma 5](https://users.monash.edu/~davidwo/papers/PorWood-No3InLine3D-Algo07.pdf)

Color $`x\in B_L`$ by the $`C_c`$ containing $`T(x\bmod p)`$. Fix a color. In each of its $`p^2`$ fibers, choose any real cap. **The union is a real cap.** Indeed, three distinct collinear integer points in $`B_L`$ remain distinct modulo $`p`$, and the two-by-two minors of their difference vectors still vanish. Their finite-field line either collapses under $`T`$, placing all three points in one fiber, or maps injectively to a line, placing three distinct images in $`C_c`$. Both cases are excluded.

Write $`\Lambda`$ for the integer kernel of reduction followed by $`T`$. We will prescribe the shape of a basis of $`\Lambda`$. Here is the precise input. For every real matrix $`A`$ of determinant one, we can choose, for every sufficiently large prime $`p`$, a kernel lattice and a column basis $`U_p`$ such that
```math
p^{-3/4} U_p\longrightarrow A .
```
To see this, take sublattices of $`\mathbb Z^4`$ with elementary divisors $`(1,p,p,p)`$. Each has index $`p^3`$, contains $`p\mathbb Z^4`$, and reduces to a one-dimensional subspace modulo $`p`$. It is thus the kernel of a surjection of the required kind. The ratio of the last to the first elementary divisor tends to infinity. By the equidistribution theorem for Hecke points, the lattices scaled by $`p^{-3/4}`$ meet every fixed open neighborhood of $`A\mathbb Z^4`$ for all sufficiently large primes. Shrinking the neighborhoods and choosing bases in a local coordinate chart gives the asserted matrix convergence, with the coordinate axes fixed. The two basis shapes used below also have a direct construction. [Einsiedler, Mozes, Shah and Shapira, Theorem 5.3](https://arxiv.org/pdf/1305.2678#page=23) · [Elementary construction of the two bases](cap-lattice-bases.md)

## Eight directions with the same middle-point region

Fix $`1<s<2`$, put $`K=\lfloor(L-1)/2\rfloor`$, and take the lattice
```math
\Gamma_s=s\bigl(\mathbb Z^4+\mathbb Z(1/2,1/2,1/2,1/2)\bigr).
```
Its covolume is $`s^4/2`$, since it consists of two cosets of $`s\mathbb Z^4`$. By the prime number theorem we can choose $`p\sim(s^4/2)^{1/3}K^{4/3}`$ at every sufficiently large $`L`$, so $`p\ge L`$. Apply the basis result to a determinant-one normalization of $`\Gamma_s`$. Since $`p^{3/4}/K\to(s^4/2)^{1/4}`$, the scaled lattice $`\Lambda/K`$ has a basis converging to a basis of $`\Gamma_s`$.

Inside $`[-1,1]^4`$ the only nonzero vectors of $`\Gamma_s`$ are the sixteen sign choices $`(\pm s/2,\pm s/2,\pm s/2,\pm s/2)`$, or eight unoriented directions. A nonzero vector of the integer coset has a coordinate of absolute value at least $`s>1`$. Every other vector of the half-integer coset has one of absolute value at least $`3s/2>1`$. These gaps persist under convergence of the bases. Indeed their inverses stay bounded, so every vector in the unit cube has bounded integer basis coefficients, leaving only finitely many to check. Consequently every nonzero $`v\in\Lambda`$ with $`\|v\|_\infty\le K`$ satisfies
```math
\min_i |v_i|\ge (s/2-o(1))K.
```

Consider three collinear integer points of the same color. In order along the line, they are $`x+t_jv`$, with $`v`$ a primitive integer direction and $`t_1<t_2<t_3`$ integers. The parameters are integers by Bézout's identity for the coordinates of $`v`$. The outer points give
```math
(t_3-t_1)\|v\|_\infty\le L-1.
```
Thus $`\|v\|_\infty\le K`$ and the three parameters are distinct modulo $`p`$. The cap property of the target color forces $`T(v)=0`$, so $`v\in\Lambda`$. There is at least one step on either side of the middle point. In every coordinate it therefore lies at distance at least $`|v_i|`$ from both ends of the box. This argument also covers triples with unequal gaps.

Delete the central cube consisting of points at distance at least $`(s/2-o(1))K`$ from both ends in every coordinate, using the uniform error from the short-vector estimate. Its fraction of the box is $`(1-s/2)^4+o(1)`$. Every color in the remaining set is a cap, and the largest contains at least a $`1/p`$ fraction of that set. Substituting $`p`$ and $`K\sim L/2`$ yields
```math
\liminf_{L\to\infty}\frac{F_4(L)}{L^{8/3}}
 \ge \frac{2^{5/3}}{s^{4/3}}\bigl[1-(1-s/2)^4\bigr].
```
First take $`L\to\infty`$ with $`s>1`$ fixed, then take $`s\downarrow1`$. The deleted fraction approaches $`1/16`$, which gives the stated coefficient.

## Transferring a finite cap to every large box

Fix a positive integer $`r`$ and $`0<\varepsilon<1`$. This time take
```math
p\sim\bigl((1-\varepsilon)(L-1)/r\bigr)^{4/3}.
```
For large $`L`$ we have $`p\ge L`$. Use the basis result with $`A=I`$. The maximum absolute row sum of the resulting basis $`U`$ is $`\|U\|_{\infty\to\infty}=(1+o(1))p^{3/4}`$.

Every coset $`x+\Lambda`$ contains an affine copy of $`B_r`$ inside $`B_L`$. Let $`b=(r-1)\mathbf{1}/2`$ and $`m=(L-1)\mathbf{1}/2`$ be the two box centers, where $`\mathbf{1}=(1,1,1,1)`$. Round each coordinate of $`U^{-1}(m-x)-b`$ to the nearest integer to get $`z`$. The center $`x+U(z+b)`$ is then within $`\|U\|_{\infty\to\infty}/2`$ of $`m`$ in the maximum norm. Adding the radius of the transformed template gives
```math
\max_{w\in B_r}\|x+U(z+w)-m\|_\infty
 \le (r/2)\|U\|_{\infty\to\infty}\le (L-1)/2 .
```
The final inequality holds for all sufficiently large $`L`$ because $`\varepsilon>0`$.

Place $`F_4(r)`$ points in each template over the $`p^2`$ fibers of one target color. The choices are independent by the fiber argument, giving $`F_4(L)\ge p^2 F_4(r)`$. Take the lower limit as $`L\to\infty`$ and then let $`\varepsilon\downarrow0`$. This gives $`\liminf_L F_4(L)L^{-8/3}\ge F_4(r)r^{-8/3}`$ for **every** positive integer $`r`$. Taking the supremum proves the limit formula, since the upper limit cannot exceed that supremum. The same reasoning applies when the supremum is infinite.

## Consequence for subset sums and related proofs

For $`n`$ points and $`j=\lfloor n^{1/10}\rfloor`$, the construction allows a four-dimensional integer box of side $`(\kappa^{-3/8}+o(1))n^{3/8}`$, where $`\kappa=15\cdot2^{5/3}/16`$. Indeed one may first use any fixed larger coefficient and then let it decrease. A generic real linear projection to the plane preserves the cap. Each of the four original integer coordinates has at most $`j(L-1)+1`$ possible sums of exactly $`j`$ distinct points. Projection cannot increase the number of sums, so the four-coordinate estimate is $`(\kappa^{-3/2}+o(1))n^{19/10}`$. This lowers the coefficient of that four-coordinate bound from $`1/4`$ to $`\kappa^{-3/2}\approx0.19475`$. The existing three-dimensional construction gives the smaller upper exponent $`9/5`$. The general lower exponent is $`26/15`$. [Tenth-root subset sums](tenth-root-layer.md)

| Proof | Scope |
| --- | --- |
| [Two explicit kernel bases](cap-lattice-bases.md) | An elementary arithmetic realization of the two lattice shapes used above. |
| [Real projections with a box collision](cap-projections.md) | A sharp obstruction when a map to a planar cap identifies two points of the integer box. |
| [Convex boundaries and depth](convex-boundary.md) | Caps on a convex boundary, caps in its neighborhood, and points deep inside their own convex hull. |
| [Cones over projective caps](projective-cones.md) | The capacity of a cone with order $`p^2`$ projective directions, expressed through a smaller four-dimensional box. |
