# Chord quadrilaterals for hexagons with two pairs of parallel sides

**English** · [简体中文](parallel-sides.zh-CN.md) · [The local maximum at the affine-regular hexagon](local-maximum.md) · [Topics](../../README.md)

Let $`P`$ be a convex hexagon with six extreme vertices and area $`|P|`$. A *chord* joins two vertices, so sides and diagonals are both chords. Write $`q_{\mathrm{ch}}(P)`$ for the least area of a convex polygon with at most four sides that contains $`P`$ and has every side parallel to a chord of $`P`$. The area ratio and the parallelism conditions are invariant under invertible affine maps. [Vígh, Definition 2.1 and Conjecture 2.2](https://arxiv.org/html/2610.08168v1#S2)

**Theorem.** If $`P`$ has at least two pairs of parallel sides, then

```math
\frac{q_{\mathrm{ch}}(P)}{|P|}\le \frac43 \lt \frac{3}{\sqrt5}.
```

Equality in the first inequality holds exactly when $`P`$ is an invertible affine image of the regular hexagon. The pairs may be anywhere on the boundary. The same upper bound holds whenever the inward supporting half-planes of one alternating triple of sides have unbounded intersection. Every enclosure used to prove the upper bounds has sides parallel to sides of $`P`$.

Schubr proved the sharp $`4/3`$ bound for hexagons with three pairs of parallel opposite sides. For two pairs, the proof below compares three explicit enclosures. The strict comparison with Vígh’s conjectured constant follows from $`80\lt81`$. The conjecture for general six-vertex hexagons remains open. [Schubr, Theorem 1.6](https://research.luminaryoddities.org/strict-local-maximum-kuperberg-quadrilateral-ratio-chord-quadrilaterals-hexagons/v/1/files/Kuperberg_Quadrilateral_Ratio_Chord_Quadrilaterals.pdf#page=3)

## An unbounded intersection of alternating supports

Number the six sides counterclockwise. An alternating triple consists of the odd-numbered sides or the even-numbered sides. Their three inward half-planes have unbounded intersection exactly when there is a nonzero vector whose scalar product with each outward normal is nonpositive. Such a vector gives a ray from any point of $`P`$. Conversely, an unbounded sequence of points in the intersection yields such a vector by taking a limiting direction. The existence of such a vector means that the normals lie in a closed semicircle. Equivalently, one cyclic angular gap between consecutive normals of the triple is at least $`\pi`$.

Let $`e`$ be the side skipped by this gap. Send it to the segment from $`(0,0)`$ to $`(1,0)`$, with $`P`$ above it. A horizontal shear makes the preceding side point vertically down along $`x=0`$. Scale the height of $`P`$ to one. The following side goes from $`(1,0)`$ to some $`(r,s)`$ with $`s>0`$. In the original coordinates the turn from the preceding side to the following one was at least $`\pi`$. The determinant of the two directed edges is therefore nonpositive, a condition preserved by our orientation-preserving changes of coordinates. In the new coordinates it gives $`r\le1`$. The two side supports confine $`P`$ to

```math
0\le x\le 1+(r-1)y/s\le 1,\qquad 0\le y\le 1 .
```

Let $`\omega(y)`$ be the length of the horizontal section at height $`y`$. Its right endpoint is a concave function of $`y`$ and its left endpoint is convex, so $`\omega`$ is concave. Also $`\omega(0)=1`$ and $`\omega(y)\le1`$. Integrating the linear interpolants on the two half-intervals gives

```math
4|P|\ge \omega(0)+2\omega(1/2)+\omega(1)\ge 3\omega(1/2).
```

At each end of the section at height $`1/2`$, take a supporting line along an incident side of $`P`$. These two lines and the horizontal supports at heights zero and one enclose a trapezoid, allowing a base of length zero. Its section length is affine in the height, so its area is its middle section length $`\omega(1/2)`$. This proves the asserted bound. The same argument shows that this area is minimal among trapezoids on the given horizontal supports, since every one contains the middle section of $`P`$. [Schubr, Proposition 7.1](https://research.luminaryoddities.org/strict-local-maximum-kuperberg-quadrilateral-ratio-chord-quadrilaterals-hexagons/v/1/files/Kuperberg_Quadrilateral_Ratio_Chord_Quadrilaterals.pdf#page=10)

**A nonopposite parallel pair gives strict inequality.** Adjacent sides cannot be parallel at an extreme vertex. Thus sides of a nonopposite parallel pair are separated by one side on the shorter boundary arc. Their directed turn is $`\pi`$, so the preceding construction applies with $`r=1`$. Equality would require $`\omega(1/2)=1`$, $`\omega(1)=0`$, and equality in both interpolation integrals. Hence $`\omega`$ is affine on each half-interval. On the lower half the width is one, so its endpoints lie on $`x=0`$ and $`x=1`$. On the upper half the right endpoint and the negative of the left endpoint are concave functions with affine sum. Each is therefore affine. There are at most two extreme vertices at the bottom, two at mid-height and one at the top. This contradicts the six-vertex hypothesis.

## Two pairs of parallel opposite sides

It remains to treat two parallel pairs, each consisting of opposite sides. Their supports bound a parallelogram. In cyclic order, the two other sides cut off opposite corners. An affine map sends the parallelogram to the unit square and the six vertices, in order, to

```math
A=(a,0),\quad B=(1,0),\quad C=(1,1-d),
```

```math
D=(1-c,1),\quad E=(0,1),\quad F=(0,b).
```

All of $`a,b,c,d`$ lie strictly between zero and one. Conversely, every such choice gives six extreme vertices. The two removed triangles lie on opposite sides of $`x+y=1`$, and their areas give $`S=|P|=1-(ab+cd)/2`$. The two cuts may have different areas. Their lines are parallel exactly when $`ad=bc`$.

### The horizontal and vertical trapezoids

Write $`z_+=\max(z,0)`$. Let $`H`$ be the area of the trapezoid on $`y=0,1`$ whose other sides support the middle section, and $`V`$ its counterpart on $`x=0,1`$. The two section lengths give

```math
H=1-a\Bigl(1-\frac1{2b}\Bigr)_+-c\Bigl(1-\frac1{2d}\Bigr)_+,
```

```math
V=1-b\Bigl(1-\frac1{2a}\Bigr)_+-d\Bigl(1-\frac1{2c}\Bigr)_+ .
```

Put $`f(t)=2t-3(1-1/(2t))_+`$ and $`g(t)=tf(t)`$. Substitution gives the two area tests

```math
3H-4S=a f(b)+c f(d)-1,\qquad
3V-4S=b f(a)+d f(c)-1 .
```

We have $`0\lt f(t)\le1`$ and $`g(t)\le1/2`$ for $`0\lt t\lt1`$, with $`g(t)=1/2`$ only at $`t=1/2`$. Indeed, on the lower half $`f(t)=2t`$. On the upper half $`f(t)=2t-3+3/(2t)`$ is convex, its endpoint values are $`1`$ and $`1/2`$, and its minimum is $`2\sqrt3-3>0`$. On that half $`g(t)-1/2=(2t-1)(t-1)`$.

If $`a\le b`$ and $`c\le d`$, then $`a f(b)+c f(d)\le g(b)+g(d)\le1`$, so $`H\le4S/3`$. If both comparisons are reversed, the same argument uses $`V`$. Equality requires that the four parameters all equal $`1/2`$. This covers every case in which either cut has equal legs as well.

### When the longer legs point in different directions

By exchanging the coordinate axes we may now assume $`a>b`$ and $`d>c`$. If either trapezoid has area less than $`4S/3`$, we are done. Suppose that $`\min(H,V)\ge4S/3`$. Define $`\Psi(x,y)=x f(y)+y f(x)-1`$ for $`0\lt x,y\lt1`$. Adding the two area tests gives $`\Psi(a,b)+\Psi(d,c)\ge0`$. The reflection $`(x,y)\mapsto(1-y,1-x)`$ interchanges the ordered pairs $`(a,b)`$ and $`(d,c)`$, so we may assume $`\Psi(a,b)\ge0`$.

**Lemma.** If $`0\lt y\lt x\lt1`$ and $`\Psi(x,y)\ge0`$, then $`x\ge3/4`$ and $`y\le2x/3`$.

For $`x\le1/2`$ we have $`\Psi(x,y)=4xy-1\lt0`$. For $`x>1/2`$, fix $`x`$. The function of $`y`$ is increasing up to $`1/2`$ and convex on $`[1/2,x]`$. At the right endpoint $`\Psi(x,x)=2g(x)-1\lt0`$, and

```math
\Psi(x,1/2)=\frac{(2x-1)(x-3/4)}{x}.
```

Thus $`x\ge3/4`$. We now have $`2x/3\ge1/2`$, and

```math
\Psi(x,2x/3)=\frac{8x^2}{3}-5x+\frac94 .
```

This convex quadratic has endpoint values $`0`$ and $`-1/12`$ on $`[3/4,1]`$. Hence $`\Psi(x,2x/3)\le0`$. Convexity in $`y`$ and the strict inequality at $`y=x`$ exclude every $`y>2x/3`$. This proves the lemma.

Put $`u=b/a`$, $`v=c/d`$, $`p=1-a`$ and $`q=1-d`$. The lemma gives $`u\le2/3`$ and $`p\le1/4`$. The vertical area test gives $`1\le u g(a)+d f(c)`$. Since $`g(a)\le1/2`$ and $`f(c)\le1`$, we get $`q\le u/2\le1/3`$. Using $`d f(c)=g(c)/v\le1/(2v)`$ in the same test gives $`v\le1/(2-u)\le3/4`$.

### The enclosure that keeps both cuts

Keep the inward half-planes of the two cuts together with $`x\ge0`$ and $`y\le1`$. In coordinates $`(X,Y)=(x-1,-y)`$, the cut lines have equations $`Y=u(p+X)`$ and $`X=v(q+Y)`$. Since $`uv\lt1`$, they meet beyond $`B`$ at a point $`Z`$ with

```math
X_Z=\frac{v(q+up)}{1-uv},\qquad
Y_Z=\frac{u(p+vq)}{1-uv}.
```

Both coordinates are positive. The four retained half-planes bound the quadrilateral $`Q=EFZD`$. It adds the triangles $`ABZ`$ and $`BCZ`$ to $`P`$. Their bases have lengths $`p,q`$ and their heights are $`Y_Z,X_Z`$, respectively. Thus twice the added area is

```math
W=pY_Z+qX_Z=\frac{up^2+2uvpq+vq^2}{1-uv}.
```

Because $`2S=2-u(1-p)^2-v(1-q)^2`$, the sign of $`3|Q|-4S`$ is the sign of

```math
\mathcal F(u,v,p,q)=3W+u(1-p)^2+v(1-q)^2-2 .
```

For fixed $`p,q`$, this expression increases with $`u`$ and $`v`$. Bound them above by $`2/3`$ and $`3/4`$. The resulting function is convex separately in $`p`$ and $`q`$. Applying the chord bound for a convex function first in one variable and then in the other bounds it by its largest corner value on $`[0,1/4]\times[0,1/3]`$.

| $`p`$ | $`q`$ | $`\mathcal F(2/3,3/4,p,q)`$ |
|---:|---:|---:|
| $`0`$ | $`0`$ | $`-7/12`$ |
| $`1/4`$ | $`0`$ | $`-5/8`$ |
| $`0`$ | $`1/3`$ | $`-1/2`$ |
| $`1/4`$ | $`1/3`$ | $`-1/24`$ |

All four values are negative, so $`|Q|\lt4S/3`$. This proves strictness whenever the longer legs point in different directions.

## Equality

The only remaining parameters are $`a=b=c=d=1/2`$. Sending the coordinate unit vectors to two unit vectors making an angle of $`60^\circ`$ turns the six sides into equal steps with successive turns of $`60^\circ`$. The hexagon is therefore affine-regular. Here $`S=3/4`$ and the unit square is an enclosure of area one. The known exact value for a regular hexagon, with every side and diagonal direction allowed, is $`q_{\mathrm{ch}}(P)=4|P|/3`$. Affine invariance gives equality throughout its affine equivalence class and completes the proof. [Vígh, Section 5](https://arxiv.org/html/2610.08168v1#S5) · [Schubr, Theorem 1.6](https://research.luminaryoddities.org/strict-local-maximum-kuperberg-quadrilateral-ratio-chord-quadrilaterals-hexagons/v/1/files/Kuperberg_Quadrilateral_Ratio_Chord_Quadrilaterals.pdf#page=3)
