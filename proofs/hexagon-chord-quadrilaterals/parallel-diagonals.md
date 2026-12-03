# Parallel diagonals in a convex hexagon

**English** · [简体中文](parallel-diagonals.zh-CN.md) · [Four-dimensional reduction](counterexample-reduction.md) · [Topics](../../README.md)

Let $`P`$ be a convex hexagon with six extreme points. Write $`R(P)=q_{\rm ch}(P)/|P|`$, where $`q_{\rm ch}(P)`$ is the least area of a convex polygon containing $`P`$ with at most four sides, each parallel to a segment joining two vertices of $`P`$. The target for a hexagon is the strict inequality $`R(P)\lt \kappa`$, where $`\kappa=3/\sqrt5`$. The general case remains open. [Vígh, Definition 2.1 and Conjecture 2.2](https://arxiv.org/html/2610.08168v1#S2)

Two parallel diagonals must be the bases of opposite ears. Indeed, the endpoints on each of their two parallel lines are distinct, and each diagonal needs a vertex on its outer side. Thus the four parallel layers contain one, two, two and one vertices, respectively. Here a diagonal joins two nonconsecutive vertices. The three vertices taken alternately around the boundary form one triangle, and the other three form a second triangle.

| Hypothesis | Area ratio |
| --- | --- |
| Two distinct directions of parallel ear bases, and the alternating triangles have equal area (K) | $`R(P)\lt \kappa`$ for every hexagon in the family. Its supremum is $`\kappa`$. |
| A pair of parallel diagonals with longer-to-shorter length ratio $`r`$ in $`[13999/10000,14001/10000]`$ (L) | $`R(P)\lt \kappa`$, including both endpoints. |
| A pair of parallel diagonals with $`1\le r\le6/5`$ (M) | $`R(P)\le4/3\lt \kappa`$, including $`r=6/5`$. |

In L and M the other vertex positions are arbitrary subject to strict convexity. If a counterexample has a pair of parallel diagonals, its ratio $`r`$ must satisfy **both** restrictions below. They apply separately to each such pair.

```math
\begin{gathered}
6/5\lt r\lt r_{\max},\qquad r\notin[r_-,r_+],
\\ r_{\max}=\frac{3}{\sqrt{23-9\sqrt5}},
\\ r_-=\frac{13999}{10000},\qquad r_+=\frac{14001}{10000}.
\end{gathered}
```

The proof gives a family approaching the supremum in K and explicit enclosing polygons for L and M. Schubr's results include the case of six vertices paired on three parallel lines. The single pair in L and M gives four layers and requires no other parallelism. [Schubr, edition 1](https://research.luminaryoddities.org/strict-local-maximum-kuperberg-quadrilateral-ratio-chord-quadrilaterals-hexagons/v/1)

## Theorem K — Equal-area alternating triangles

Label the six extreme points of $`P`$ in cyclic order $`A_1,D_3,A_2,D_1,A_3,D_2`$. Suppose the alternating vertex triangles $`A_1A_2A_3`$ and $`D_1D_2D_3`$ have equal area, and two pairs of opposite short diagonals satisfy

```math
A_1A_2\parallel D_1D_2,\qquad A_1A_3\parallel D_1D_3.
```

Each short diagonal joins the two neighbors of a vertex. Every hexagon in this family satisfies

```math
\frac{q_{\mathrm{ch}}(P)}{|P|}\lt \kappa,\qquad \kappa=\frac3{\sqrt5}.
```

The supremum over this family is $`\kappa`$.

**Proof.** Normalize $`A_1=(0,0)`$, $`A_2=(1,0)`$ and $`A_3=(0,1)`$ by an affine map. The parallelisms give

```math
D_1=(x,y),\qquad D_2=(x-a,y),\qquad D_3=(x,y-b).
```

Each short diagonal separates its ear tip from the other three vertices. Applied to the two pairs this gives $`x-a\lt 0\lt x\lt 1`$ and $`y-b\lt 0\lt y\lt 1`$. Thus $`a,b\gt 0`$. The alternating triangles have double areas $`1,ab`$, so $`ab=1`$. The shoelace formula in the given cyclic order gives $`2|P|=a+b`$. Exchanging the axes and the labels $`2,3`$ if necessary, take $`a\ge1`$ and $`b=1/a`$.

Put $`u=1-x`$ and $`z=1-y/b`$. Both lie in $`(0,1)`$. The affine map

```math
(X,Y)\longmapsto\left(\frac{y-Y}{b},\frac{x-X}{a}\right)
```

takes $`D_1,D_3,D_2`$ to the three reference vertices, in that order. The new position of the old $`A_1`$ is $`(1-z,b(1-u))`$. Since $`ab=1`$, the two offsets are again $`a,b`$, and $`u,z`$ have exchanged roles. We may therefore assume $`z\le u`$.

Use area-preserving coordinates in which $`A_1D_1`$ is the horizontal segment from $`(0,0)`$ to $`(1,0)`$. The height of a point $`(X,Y)`$ in the original coordinates is now $`xY-yX`$. The quadrilateral $`A_1D_1A_3D_2`$ has double area $`a`$. Its vertices $`A_3,D_2`$ have heights $`p=x=1-u`$ and $`q=ay=1-z`$. The other two vertices of $`P`$ have depths $`y,bx`$, with maximum $`N=bq`$. Keep the three original edge supports $`A_1D_2,D_2A_3,A_3D_1`$ and move the fourth line, parallel to $`A_1D_1`$, to height $`-N`$. These four half-planes contain $`P`$. Their intersection $`Q`$ is bounded because its inward normals are those of the original quadrilateral.

Let $`L=\min(p,q)`$ and $`M=\max(p,q)`$. Up to height $`L`$, the width between the two side lines through the base endpoints is $`1+cY`$, where $`Y`$ now denotes height. The part of the positive-side quadrilateral between heights $`0`$ and $`L`$ is a trapezoid, and the part above $`L`$ is a triangle if $`L\lt M`$. The double area is therefore $`L+M(1+cL)=a`$, also valid for $`L=M`$ by the trapezoid formula. Below height zero the same two lines give an upper bound $`1-ct`$ for the width at depth $`t\le N`$. Integrating gives

```math
2|Q|\le a+2N+\frac{p+q-a}{pq}N^2.
```

The coefficient of $`N^2`$ increases with $`p`$ because its derivative is $`(a-q)/(p^2q)\gt 0`$. Replace $`p`$ by $`q`$ and use $`N=bq`$ to obtain

```math
2|Q|\le G(z)=a(1-b^2)+2b(1+b)(1-z).
```

For a second enclosure, return to the original coordinates. Use the horizontal supports $`Y=-bz,1`$ and the two original edge lines $`A_1D_2,A_2D_1`$. At heights $`0`$ and $`y=b(1-z)`$ the latter lines are separated by $`1`$ and $`a`$. Their separation varies linearly and is positive at both extreme heights, as each extreme vertex lies strictly inside the two side half-planes. The resulting trapezoid has double area

```math
F(z)=(1+bz)\left(2+(a-1)\frac{a-z}{1-z}\right).
```

Here $`F`$ is increasing and $`G`$ is strictly decreasing on $`[0,1)`$. Both constructions use only sides or diagonals of $`P`$ for their directions.

Write $`\varphi=(1+\sqrt5)/2`$. For $`a\ge\varphi`$, $`z\gt 0`$ gives

```math
\frac{G(z)}{a+b}\lt \frac{G(0)}{a+b}
=1+\frac{2}{a^3+a}\le\kappa.
```

The last expression equals $`\kappa`$ at $`a=\varphi`$ and decreases thereafter. This includes the endpoint $`a=\varphi`$.

For $`1\le a\lt \varphi`$ set $`s=(1+a-a^2)/(a+2)\in(0,1/3]`$. Substitution gives

```math
\frac{F(s)-G(s)}{a+b}
=\frac{(a-1)^3(1+a-a^2)}{a(a^2+1)^2}\ge0.
```

Use $`F(z)`$ when $`z\le s`$ and $`G(z)`$ when $`z\ge s`$. In both cases, including $`z=s`$, the area ratio is at most

```math
R(a)=\frac{F(s)}{a+b}
=\frac{(3a+1)(2a^3+a^2-2a+3)}{(a+2)(a^2+1)^2}.
```

Differentiation gives

```math
R'(a)=-\frac{(a+1)U(a-1)}{(a+2)^2(a^2+1)^3},
```

```math
U(v)=6v^5+34v^4+49v^3-20v^2-26v+4.
```

The coefficients of $`U`$ have two sign changes. Also $`U(0)=4`$, $`U(\varphi-1)=20\varphi-35\lt 0`$, and $`U(v)\to+\infty`$. By Descartes' rule of signs there is exactly one root in $`(0,\varphi-1)`$ and one above $`\varphi-1`$. Hence $`R`$ first strictly decreases, then strictly increases on $`[1,\varphi]`$. Its endpoint values are $`R(1)=4/3\lt \kappa`$ and $`R(\varphi)=3/(\varphi+1/\varphi)=\kappa`$. This proves the strict bound throughout $`1\le a\lt \varphi`$ and completes the pointwise proof.

## The sharp supremum in Theorem K

Take $`a=\varphi`$, $`b=1/\varphi`$, $`x=1-t`$, $`y=b(1-t)`$ and $`0\lt t\lt b^2`$. In the area-preserving coordinates $`(X,k)=(X,Y-bX)`$, the endpoints on the three vertex levels are

```math
\begin{array}{c|ccc}
k&-b&0&1\\ \hline
X_{\rm left}&1-t&0&-b-t
\\ X_{\rm right}&1&1-t&0
\end{array}
```

At the middle level the left boundary slope $`dX/dk`$ strictly increases and the right boundary slope strictly decreases. Both inequalities reduce to $`(1+b)t\lt b`$, which is $`t\lt b^2`$. The two extreme horizontal sides have positive length, so $`P_t`$ has six extreme points.

Use the lines $`k=-b,1`$ and the two original edges supporting the endpoints of the middle section at $`k=(1-b)/2`$. The section width on $`0\le k\le1`$ interpolates between $`1-t`$ and $`b+t`$. The enclosing trapezoid has area equal to its height times its middle width, hence area

```math
(1+b)\left(1-t+\frac{1-b}{2}(b-1+2t)\right)=\frac32-t.
```

For the lower bound take the pentagon $`K`$ with successive vertices

```math
(0,0),\quad(1,0),\quad(1,b),\quad(0,1),\quad(-b,b).
```

Its successive side vectors satisfy $`e_{i+2}=b e_{i+1}-e_i`$ cyclically. A regular pentagon has the same recurrence since $`b=2\cos(2\pi/5)`$. Mapping its first two side vectors to those of $`K`$ proves that $`K`$ is affine-regular. Its least enclosing area with at most four sides and unrestricted directions is $`\kappa|K|`$. [Vígh, §1](https://arxiv.org/html/2610.08168v1#S1)

The homothetic copy $`(1-t)K`$, centered at the origin, lies in $`P_t`$. The images of $`A_1,A_2,A_3`$ lie on segments from the origin to these same vertices. The image of $`(1,b)`$ is $`D_1`$, and that of $`(-b,b)`$ lies on $`D_2D_1`$. Since $`2|K|=2|P_t|=a+b=\sqrt5`$, every admissible enclosure of $`P_t`$ has area at least $`(1-t)^2\kappa|P_t|`$. Together the bounds give

```math
(1-t)^2\,\frac3{\sqrt5}
\le \frac{q_{\mathrm{ch}}(P_t)}{|P_t|}
\le \frac{3-2t}{\sqrt5}\lt \frac3{\sqrt5}.
```

Both bounds tend to $`\kappa`$ as $`t\downarrow0`$. The family therefore has supremum $`\kappa`$, approached by genuine hexagons and attained by none of them.

## The geometry of one pair of parallel diagonals

Choose two distinct parallel diagonals of a hexagon with six extreme vertices. Each diagonal has a vertex on the side away from the other diagonal. This accounts for all six vertices. Projection perpendicular to the diagonals therefore gives four levels, with multiplicities $`1,2,2,1`$. Let the lengths of the inner sections be $`U,V`$, ordered so that $`V\ge U`$, and put $`r=V/U`$. The ratio is invariant under invertible affine maps because the two segments are parallel.

Normalize the two outer vertices to $`(0,0),(0,1)`$ and make the diagonals horizontal. Write $`s,1-c`$ for the inner heights corresponding to $`U,V`$, respectively. The narrow and wide cap heights are $`s,c`$, and the middle band has height $`g=1-s-c\gt 0`$. Set

```math
p=\frac{s+c}{2},\qquad
h=\frac{cU+sV}{U+V},\qquad
\eta=\frac{V-U}{V+U}.
```

The two caps and the middle trapezoid give $`2|P|=(U+V)(1-h)`$. Extend the two sides of the middle band to the outer horizontal supports. Their widths there are $`U-s(V-U)/g`$ and $`V+c(V-U)/g`$. The first is positive because the lower vertex is strictly between these two side lines. Hence $`h\lt U/(U+V)\le 1/2`$. The resulting trapezoid has area ratio

```math
R_0=\frac{1-2h}{(1-2p)(1-h)}.
```

The four sides through the two outer vertices give another circumscribed quadrilateral. Let $`a,b`$ be the distances from the vertical line through those vertices to the left endpoints of the inner sections. At height $`y`$ the left-hand width is $`\min(ay/s,b(1-y)/c)`$. Integrating this triangular profile gives twice the left-hand area as $`ab/(ca+sb)`$. Adding the right-hand term and applying Cauchy–Schwarz gives

```math
\frac{ab}{ca+sb}+
\frac{(U-a)(V-b)}{c(U-a)+s(V-b)}
\le \frac{UV}{cU+sV}.
```

Indeed, write the first term as $`a/s-(c/s)a^2/(ca+sb)`$, and do the same on the right of the vertical line. The resulting quadrilateral has area ratio $`R_1\le(1-\eta^2)/(4h(1-h))`$.

When $`s\ge c`$, we have $`h\ge p`$. For $`h\le1/4`$, $`R_0\le1/(1-h)\le4/3`$. For $`1/4\le h\lt 1/2`$, $`R_1\le4/3`$. Thus **a narrow cap at least as high as the wide cap gives $`q_{\rm ch}(P)\le4|P|/3`$**. When $`r=1`$ we can reverse the orientation to arrange $`s\ge c`$, covering all equal-length pairs.

### Coordinates and the cost of deleting a side

Suppose $`r\gt 1`$. The two middle side lines meet beyond the narrow section. Use their intersection $`O`$ as origin and those lines as axes. Normalize the short section and label the vertices in cyclic order $`E,A,A',F,B',B`$, with

```math
\begin{aligned}
A&=(1,0),& B&=(0,1),
\\ A'&=(r,0),&B'&=(0,r),
\\ E&=(u_1,u_2),& F&=(v_1,v_2).
\end{aligned}
```

All four coordinates of $`E,F`$ are positive since the axes support $`P`$. Define

```math
\begin{aligned}
\sigma&=u_1+u_2\lt 1,&\tau&=v_1+v_2\gt r,
\\ d&=1-\sigma,&e&=\tau-r,\qquad \alpha=r-1.
\end{aligned}
```

The cap heights in these coordinates are proportional to $`d,e`$ with the same factor. The shoelace formula gives $`W=2|P|=r\tau-\sigma`$. Two candidates will recur. The axes and the wide cap sides form $`OA'FB'`$, which adds $`\sigma`$ in doubled area. The axes and the extreme supports $`X+Y=\sigma,\tau`$ form a trapezoid of doubled area $`\tau^2-\sigma^2`$. Its horizontal sections in the original normalization are parallel to the chosen diagonals.

For each single side deletion the table gives the area of the added triangle, **doubled**. Index $`i=1`$ refers to the first cap coordinate and $`i=2`$ to the second.

| Side deleted | Index | Doubled area added |
| --- | --- | --- |
| $`BE`$ | $`1`$ | $`n_1=d u_1/(1-u_1)`$ |
| $`EA`$ | $`2`$ | $`n_2=d u_2/(1-u_2)`$ |
| $`FB'`$ | $`1`$ | $`c_1=r e v_1/(r-v_1)`$, valid for $`v_1\lt r`$ |
| $`A'F`$ | $`2`$ | $`c_2=r e v_2/(r-v_2)`$, valid for $`v_2\lt r`$ |
| $`B'B`$ | $`1`$ | $`m_1=\alpha^2/(d/u_1+e/v_1)`$ |
| $`AA'`$ | $`2`$ | $`m_2=\alpha^2/(d/u_2+e/v_2)`$ |

For the second-index entries, the line $`BE`$ meets the $`X`$-axis at $`u_1/(1-u_2)`$, and $`B'F`$ meets it at $`rv_1/(r-v_2)`$ when $`v_2\lt r`$. The intersection of $`EA`$ and $`A'F`$ lies $`\alpha/(d/u_2+e/v_2)`$ below that axis. Base times height gives the three entries. Interchanging the axes gives the first-index entries.

Two nonadjacent sides with finite entries can be deleted together. Each new corner lies at the intersection of the two neighbors of its deleted side. The retained sides extend past their original endpoints, and the gaps between successive retained outward normals are all less than $`\pi`$. Thus the four half-planes bound a quadrilateral in their original cyclic order, and the two triangular additions sum. In particular, one may pair any $`n_i`$ with any available $`c_j`$, pair $`n_i`$ with $`m_{3-i}`$, or pair $`m_1`$ with $`m_2`$.

### An endpoint test for the two deletions

For a target area ratio $`\lambda\gt 1`$, let $`H=(\lambda-1)W`$ be the allowed increase in doubled area. Assume $`H\le\sigma`$, and assume $`dt/(1-t)\lt H`$ throughout $`0\le t\le\sigma/2`$. The following test is used for both $`\lambda=\kappa`$ and $`\lambda=4/3`$.

Choose the smaller narrow cap coordinate $`t=\min(u_1,u_2)`$, and write

```math
n=\frac{dt}{1-t},\qquad L=H-n.
```

If this deletion paired with the cheaper wide cap deletion gives an increase below $`H`$, we are done. Otherwise

```math
v_{\min}=\min(v_1,v_2)\ \ge\ \frac{rL}{re+L}.
```

For $`v_{\min}\lt r`$ this follows by solving $`re v_{\min}/(r-v_{\min})\ge L`$. For $`v_{\min}\ge r`$ the displayed bound holds directly. The middle side which can be deleted with the chosen narrow side uses the other narrow coordinate $`\sigma-t`$, and its wide coordinate is at most $`\tau-v_{\min}`$. Since

```math
\tau-\frac{rL}{re+L}=\frac{e(r\tau+L)}{re+L},
```

the product of $`L`$ with that middle side's denominator is at least

```math
J(t)=\frac{dL}{\sigma-t}+\frac{L(re+L)}{r\tau+L}.
```

Consequently $`J(t)\gt \alpha^2`$ gives a total increase below $`H`$, and $`J(t)\ge\alpha^2`$ gives an increase at most $`H`$.

It suffices to check $`t=0,\sigma/2`$. To see this, put $`y=(\sigma-t)/(1-t)`$, $`C=\sigma-H`$ and $`A=\lambda W`$. Then $`L=y-C`$, $`r\tau+L=A+y`$, and

```math
J=1-r^2-\frac C y+\frac{r^3\tau}{A+y}.
```

The sign of its derivative with respect to $`y`$ is the sign of $`C-r^3\tau[y/(A+y)]^2`$, which decreases with $`y`$. The minimum is therefore at an endpoint. Put $`z=\sigma/(2-\sigma)`$ and $`A_H=\lambda H/(\lambda-1)=A`$. Factoring $`J=(L/y)[1-r^2y/(A+y)]`$ gives the two values

```math
\begin{aligned}
J(0)&=\frac{H}{\sigma}
       \left(1-\frac{r^2\sigma}{A_H+\sigma}\right),
\\ J(\sigma/2)&=\left(\frac{H}{z}-d\right)
       \left(1-\frac{r^2z}{A_H+z}\right).
\end{aligned}
```

When $`0\lt h\le H`$, substituting $`h`$ for $`H`$ and $`A_h=\lambda h/(\lambda-1)`$ for $`A_H`$ gives lower bounds whenever the substituted factors are positive.

## Theorem L. A closed interval around $`7/5`$

Let $`\kappa=3/\sqrt5`$. If a pair of parallel diagonals has length ratio

```math
r_-=1.3999\ \le r\le\ 1.4001=r_+,
```

then $`q_{\rm ch}(P)\lt \kappa|P|`$ for every position of the two cap vertices. The proof includes both endpoints. All terminating decimals below denote exact rationals.

Use $`\lambda=\kappa`$ and $`H=(\kappa-1)W`$. The origin candidate completes the proof whenever $`H\gt \sigma`$, so assume $`H\le\sigma`$. If the trapezoid of doubled area $`\tau^2-\sigma^2`$ fails to give the strict target, then $`f=\tau^2-\sigma^2-\kappa W\ge0`$. In our variables,

```math
\begin{aligned}
f(d,e)={}&e^2+(2-\kappa)re
\\ &+d(2-\kappa-d)-(\kappa-1)(r^2-1).
\end{aligned}
```

We use $`1.3416\lt \kappa\lt 1.3417`$, as follows by squaring.

**Narrow cap height $`d\ge0.05`$.** At $`e=0`$ the polynomial $`f`$ is negative, since

```math
\frac{0.6584^2}{4}-0.3416(r_-^2-1)\lt 0.
```

Thus $`e\ge e_0(d)`$, its unique positive root. For fixed $`r`$, the derivative of $`r^2-1+re_0(d)+d`$ along that root is

```math
\frac{2(e_0+rd)}{2e_0+(2-\kappa)r}\gt 0.
```

At $`d=0.05`$, the uniform estimates are

```math
\begin{aligned}
f(0.05,0.252)
&\le 0.252^2+0.6584r_+\cdot0.252
\\ &\quad+0.05(0.6584-0.05)-0.3416(r_-^2-1)
\\ &\lt -0.0016 .
\end{aligned}
```

Therefore $`e_0(0.05)\gt 0.252`$, and, since $`W=r^2-1+re+d`$,

```math
H\gt 0.3416(r_-^2-1+0.252r_-+0.05)\gt 0.4654 .
```

Take $`h=0.465`$. For $`0\le t\le\sigma/2`$ we have $`dt/(1-t)\le d(1-d)/(1+d)\le3-2\sqrt2\lt h`$. The endpoint test applies. Here $`\sigma\le0.95`$, $`z\le19/21`$ and $`A_h=h\kappa/(\kappa-1)\gt 1.82`$. The factor $`h/z-d=h/z-(1-z)/(1+z)`$ decreases with $`z`$ on this range because $`h\gt 2z^2/(1+z)^2`$. Write $`b(y)=1-r_+^2y/(1.82+y)`$. Its values are positive for $`0\lt y\le0.95`$. The endpoint bounds give

```math
\begin{aligned}
J(0)&\ge \frac{h}{0.95}\,b(0.95)\gt 0.1604,
\\ J(\sigma/2)&\ge
\left(\frac{h}{19/21}-0.05\right)b(19/21)\gt 0.1619 .
\end{aligned}
```

Both exceed $`(r_+-1)^2=0.16008001`$. This gives a legal quadrilateral of area strictly below $`\kappa|P|`$.

**Narrow cap height $`0\lt d\le0.05`$.** If $`e\le0.2`$, the middle trapezoid succeeds because

```math
f\le 0.04+0.6584r_+/5+0.6584/20-0.3416(r_-^2-1)\lt 0.
```

If $`e\ge0.55`$, delete both middle sides. Dropping $`d/u_i`$ from their denominators gives

```math
m_1+m_2\lt \alpha^2\tau/e
\le (r_+-1)^2(1+r_+/0.55)\lt 0.568,
```

whereas $`H\gt 0.3416(r_-^2-1+0.55r_-)\gt 0.59`$.

If $`e\le0.55`$ and some $`v_i\gt r`$, then $`v_{\min}\lt e\lt r`$. Deleting the cheaper side in each cap adds at most $`0.05+r_+e^2/(r_--e)`$ in doubled area. Subtract the lower bound $`0.3416(r_-^2-1+r_-e)`$ on $`H`$ and denote the result by $`G(e)`$. The function $`G`$ is convex on $`[0,0.55]`$ and satisfies $`G(0)\lt -0.27`$, $`G(0.55)\lt -0.04`$. The increase is strictly below $`H`$ throughout.

It remains to treat $`e\ge0.2`$ with $`v_1,v_2\le r`$. The lines $`X=0,r`$ support $`P`$. Take $`B'F`$ as upper support and the higher of $`BE,EA`$ at $`X=r/2`$ as lower support. Their heights at the midpoint are

```math
\frac r2+\frac{re}{2v_1},\qquad
1-\frac r2-\frac d2\min\left(\frac r{u_1},\frac{2-r}{1-u_1}\right).
```

A trapezoid between these supports has area $`r`$ times its midpoint width. Interchange the two coordinates to obtain a second trapezoid. Their doubled areas are

```math
\begin{aligned}
2|Q_i|&=2r(r-1)+k_i+D/v_i,\qquad D=r^2e,
\\ k_i&=d\min\left(\frac{r^2}{u_i},\frac{r(2-r)}{1-u_i}\right)
\qquad(i=1,2).
\end{aligned}
```

The second expression in the minimum applies up to $`u_i=r/2`$ and the first beyond it. Hence $`r(2-r)d\le k_i\le2rd`$ and $`|k_1-k_2|\le r^2d`$. Also $`k_1+k_2\le4d`$. Indeed, if some $`u_i\ge r/2`$, the other is below $`1-r/2`$, giving the two upper bounds $`2rd`$ and $`2(2-r)d`$. If both $`u_i\le r/2`$, increase them to sum to $`1`$ within this range. The sum of the two terms $`1/(1-u_i)`$ is convex under this constraint, with a maximum at $`(r/2,1-r/2)`$ or its interchange. This yields the same bound.

With $`v_1+v_2=\tau`$, one of $`k_1+D/v_1,k_2+D/v_2`$ decreases as $`v_1`$ increases and the other increases. The smaller is at most their common value at the crossing in $`0\lt v_1\lt \tau`$. Solving for this value and writing $`p=D/\tau`$ gives

```math
\frac{k_1+k_2}{2}+p+\sqrt{p^2+\frac{(k_1-k_2)^2}{4}}
\le 2d+2p+2d^2 .
```

Here $`\sqrt{p^2+x^2}\le p+x^2/(2p)`$, and $`e\ge0.2`$ gives $`r^4/(8p)\le r_+^2(r_++0.2)/1.6\lt 2`$. Using $`2r^3/\tau+\kappa r\tau\ge2r^2\sqrt{2\kappa}`$ and $`1.638^2\lt 2\kappa`$, we obtain

```math
\begin{aligned}
2\min_i|Q_i|-\kappa W
&\le (4-2\sqrt{2\kappa})r^2-2r+\kappa
\\ &\quad +(2-\kappa)d+2d^2
\\ &\lt 0.724r_+^2-2r_-+1.3417+0.6584/20+2/400
\\ &\lt -0.0009 .
\end{aligned}
```

This last construction includes the boundary $`v_i=r`$. Together the two height cases establish Theorem L on the stated closed interval.

## Theorem M. The $`4/3`$ bound up to a length ratio of $`6/5`$

Suppose two diagonals are parallel, and let $`r`$ be the longer length divided by the shorter. For $`1\le r\le 6/5`$,

```math
q_{\mathrm{ch}}(P)\le \frac43 |P|\lt \kappa |P|.
```

The constant $`4/3`$ is attained in this family. An affine-regular hexagon has equal-length opposite short diagonals and ratio $`4/3`$. [The parallel-sides theorem](parallel-sides.md)

The four-layer construction preceding Theorem L proves the $`4/3`$ bound for $`r=1`$ and, when $`r\gt 1`$, for $`d\ge e`$. For the remaining case $`d\lt e`$ use the same axis coordinates. Let $`\alpha=r-1\in(0,1/5]`$, $`W=r\tau-\sigma=2|P|`$ and $`H=W/3`$. We seek an enclosure adding at most $`H`$ in doubled area.

If $`d\ge\alpha/2`$, delete both middle sides. Summing the two increments from the deletion table and applying the Cauchy–Schwarz calculation from the four-layer construction gives an increment at most $`\alpha^2\sigma\tau/(d\tau+e\sigma)`$. For fixed $`d`$, the factor $`\tau/(d\tau+e\sigma)=(r+e)/(dr+e)`$ decreases with $`e`$. Replacing $`e`$ by $`d`$ gives the bound

```math
\frac{\alpha^2(1-d)(r+d)}{d(r+1)}
\le\frac{\alpha^2(r+1)}{4d}
\le\frac{(r+1)(\alpha+d)}{3}\le H .
```

The first step uses $`(1-d)+(r+d)=r+1`$, the second $`4d(\alpha+d)\ge3\alpha^2`$, and the last $`W=(r+1)(\alpha+d)+r(e-d)`$.

Now let $`0\lt d\lt \alpha/2`$. The trapezoid bounded by the axes and the two parallel supports through the tips has twice area $`\tau^2-\sigma^2`$. If it does not already give the bound, then

```math
F(W)\ge0,\qquad
F(w)=(w+\sigma)^2-r^2(4w/3+\sigma^2).
```

Put $`h=\alpha(1+d)`$. The monic quadratic $`F`$ has $`F(0)\lt 0`$ and

```math
F(3h)=-4\alpha(\alpha-2d)(\alpha d+\alpha-d)\lt 0.
```

It follows that $`H\gt h\gt d`$. If $`H\ge\sigma`$, replacing the narrow tip by the origin adds exactly $`\sigma`$ in twice area, as required. For $`H\lt \sigma`$, put $`t=\min(u_1,u_2)\le\sigma/2\lt 1/2`$. The cheaper narrow-cap deletion costs $`dt/(1-t)\lt d\lt H`$. The endpoint test in Theorem L now applies. Here $`W+H=4H`$, so replacing $`H`$ by its lower bound $`h`$ in the two endpoint formulas shows that $`J(0)`$ and $`J(\sigma/2)`$ are at least

```math
Y_0\,D(Y_0),\qquad (Y-d)D(Y),
```

respectively, where

```math
D(y)=\frac{4y-(2+\alpha)\alpha}{4y+1},\quad
Y_0=\frac h\sigma,\quad Y=\frac{h(1+d)}{1-d}.
```

The function $`D`$ is positive and increasing for $`y\ge\alpha`$. Since $`Y_0\ge\alpha`$, the first bound is at least $`\alpha^2(2-\alpha)/(1+4\alpha)\ge\alpha^2`$.

For the second, let $`v=d/\alpha\in(0,1/2)`$. From $`(1+d)^2/(1-d)\ge1+3d`$ we have $`Y\ge\alpha(1+3\alpha v)\gt d`$. Substitute this lower value for $`Y`$. After clearing the positive denominator and dividing by $`\alpha^2`$, the inequality $`(Y-d)D(Y)\ge\alpha^2`$ follows from $`p(v)\ge0`$, where

```math
\begin{aligned}
p(v)={}&(1-v+3\alpha v)(2-\alpha+12\alpha v)
\\ &-(1+4\alpha+12\alpha^2v).
\end{aligned}
```

The quadratic coefficient is $`12\alpha(3\alpha-1)\lt 0`$. The endpoint values are $`p(0)=1-5\alpha\ge0`$ and $`p(1/2)=3\alpha(1+\alpha)/2\gt 0`$. Concavity proves the inequality throughout. Both endpoint values of $`J`$ are therefore at least $`\alpha^2`$. The deletion test gives the desired enclosure, including at $`r=6/5`$.

## The remaining length ratios

For $`r\gt 1`$, both of the following enclosures in the axis coordinates work for every choice of cap heights. Put $`k=\sigma/\tau`$, so $`0\lt k\lt 1/r`$. Replacing the narrow tip $`E`$ by the origin gives $`OA'FB'`$ with twice area $`r\tau`$. The axes and the two lines $`X+Y=\sigma,\tau`$ give a trapezoid with twice area $`\tau^2-\sigma^2`$. The two area ratios are

```math
\frac{r}{r-k},\qquad \frac{\tau(1-k^2)}{r-k}.
```

Put $`\delta=\kappa-1`$. If the first ratio is at least $`\kappa`$, then $`k\ge k_0=\delta r/\kappa`$. Since $`k\tau=\sigma\lt 1`$, the trapezoid ratio is strictly smaller than

```math
U(k)=\frac{1-k^2}{k(r-k)} .
```

Its derivative has numerator $`2k-r(1+k^2)\lt 0`$ and positive denominator. Hence

```math
U(k)\le U(k_0)=\frac{\kappa^2}{\delta r^2}-\delta .
```

This is at most $`\kappa`$ when $`r\ge r_{\max}=\kappa/\sqrt{(\kappa-1)(2\kappa-1)}`$. The strict trapezoid comparison excludes $`r=r_{\max}`$ as well.

Combining this with Theorems L and M, every pair of parallel diagonals in a hexagon with $`q_{\mathrm{ch}}(P)\ge\kappa|P|`$ must have length ratio

```math
r\in\left(\frac65,\frac{13999}{10000}\right)
\cup
\left(\frac{14001}{10000},r_{\max}\right).
```

All four endpoints are excluded. For each such pair the narrow cap must also have strictly smaller height than the wide cap. These are necessary conditions. Theorem K gives a further exclusion when two pairs are parallel and the alternating vertex triangles have equal areas. Hexagons with no pair of parallel diagonals remain outside this length-ratio test.
