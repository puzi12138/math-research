# Lattice caps under planar projections with collisions

**English** · [简体中文](cap-projections.zh-CN.md) · [Four-dimensional cap bounds](affine-caps.md) · [Contents](../../README.md)

Write $`B_d(L)=\{0,\ldots,L-1\}^d`$. A *real cap* is a set with no three distinct points on a real affine line. Suppose a rank-two linear map $`\pi:\mathbb R^4\to\mathbb R^2`$ takes a real cap $`S\subset B_4(L)`$ to a real cap. A collision anywhere in the box limits the size of $`S`$. The bound depends on how far apart two lattice points must be to have the same image.

**Theorem.** Let $`L\ge2`$ be an integer. If $`\pi`$ takes the same value at two distinct points of $`B_4(L)`$, let $`U`$ be the minimum sup norm of a nonzero integer vector in $`\ker\pi`$. Then $`1\le U\le L-1`$ and

```math
|S|\le C L^2 U^{2/3}.
```

If the kernel contains two linearly independent integer vectors of sup norm at most $`L-1`$, then $`|S|\le C L^2`$. In particular, the second bound applies whenever three selected points have the same image, since these points are noncollinear. The constants are absolute.

Both bounds have matching constructions. For every $`1\le H\le L`$ there is an example with $`U\asymp H`$ and $`|S|\gg L^2H^{2/3}`$, with a collision even among the selected points. Examples with two independent short kernel vectors attain $`|S|\gg L^2`$. Consequently any rank-two real linear map taking a cap of size greater than $`CL^{8/3}`$ to a planar cap must be injective on the whole box.

## 1. Counting a cap in a lattice

Let $`\mathcal L`$ be a full-rank lattice in a real space of dimension $`j\ge1`$. Let $`E`$ be an origin-symmetric convex body with interior, and put $`M=|\mathcal L\cap 2E|`$. Every real cap $`Y\subset\mathcal L\cap E`$ satisfies

```math
|Y|\ll_j M^{1-1/j}.
```

Use the norm whose unit ball is $`E`$, and choose a shortest nonzero lattice vector $`v`$ of length $`\delta`$. Center a translate of $`(\delta/2)E`$ at each lattice point of $`2E`$. Their interiors are disjoint and they lie in $`(2+\delta/2)E`$. Comparison of volumes gives $`M^{1/j}\le 1+4/\delta`$.

For each $`y\in Y`$, all the points $`y+tv`$ with integers $`0\le t\le\lfloor1/\delta\rfloor`$ lie in $`\mathcal L\cap2E`$. Each sum has at most two representations because its possible starting points lie on one line. Thus

```math
|Y|(1+\lfloor1/\delta\rfloor)\le 2M.
```

Together with $`1+4/\delta\le5(1+\lfloor1/\delta\rfloor)`$, this proves the estimate, including for very thin bodies.

## 2. Counting in the kernel and its quotient

Let $`V`$ be the real span of the kernel vectors in $`B_4(L)-B_4(L)`$, and let $`k=\dim V`$. This difference set contains precisely the integer vectors of sup norm at most $`L-1`$. The collision gives $`k\ge1`$ and the rank of $`\pi`$ gives $`k\le2`$. Let $`P:\mathbb R^4\to\mathbb R^4/V`$ be the quotient map. The groups

```math
K=V\cap\mathbb Z^4,\qquad \Lambda=P(\mathbb Z^4)
```

are lattices of ranks $`k`$ and $`4-k`$. Indeed, $`V`$ is spanned by integer vectors, so one can identify the quotient with $`\mathbb R^{4-k}`$ using independent linear forms with integer coefficients. Their values on $`\mathbb Z^4`$ form a discrete group spanning the quotient.

For the symmetric real box $`B=[-L,L]^4`$ put $`D=B\cap V`$, $`E=P(B)`$, $`J=|K\cap2D|`$, and $`M=|\Lambda\cap2E|`$. We claim

```math
JM\ll L^4.
```

Each $`\lambda\in\Lambda\cap2E`$ has an integer lift $`z`$ and a real lift $`x\in2B`$. Expand $`z-x`$ in $`k`$ independent vectors from $`\ker\pi\cap(B_4(L)-B_4(L))`$. Subtract from $`z`$ the combination obtained by rounding those coefficients to the nearest integers. The resulting integer lift is within $`k(L-1)/2\le L`$ of $`x`$ in sup norm, so it lies in $`3B`$. Adding each of the $`J`$ vectors of $`K\cap2D`$ gives distinct lattice points in $`5B`$. Different $`\lambda`$ give disjoint sets, proving the claim.

The map induced by $`\pi`$ on $`P(B_4(L))`$ is injective. In fact, if two box points have the same $`\pi`$-image, their difference belongs to $`V`$. Thus three distinct collinear points in $`P(S)`$ would give three distinct collinear points in $`\pi(S)`$. Section 1 bounds $`|P(S)|`$ by $`O(M^{1-1/(4-k)})`$. In each occupied fiber of $`P`$, subtract one selected point from all the selected points in that fiber. The resulting cap lies in $`K\cap D`$, so it has size $`O(J^{1-1/k})`$.

For $`k=2`$ the product of these estimates is $`O(\sqrt{JM})=O(L^2)`$. For $`k=1`$ each fiber has at most two selected points. The integer multiples of a shortest kernel vector in $`2D`$ give $`J\gg L/U`$. Hence $`M\ll L^3U`$, and

```math
|S|\ll M^{2/3}\ll L^2U^{2/3}.
```

## 3. Matching each length scale

A three-dimensional box $`B_3(R)`$ contains a real cap of size $`\gg R^2`$. For large $`R`$, take an odd prime $`R/2\le p\le R`$ and a nonsquare $`d\in\mathbb F_p`$. In the field, the graph $`w=x^2-dy^2`$ meets each vertical line at most once. On every other line the quadratic coefficient of the intersection equation is nonzero, so it has at most two roots. The $`p^2`$ standard integer representatives form a real cap because a real collinear triple would remain distinct and collinear modulo $`p`$. Decreasing the absolute constant includes small $`R`$. [Pór and Wood, *No-Three-in-Line-in-3D*, Theorem 1](https://users.monash.edu/~davidwo/papers/PorWood-No3InLine3D-Algo07.pdf#page=2)

Put $`s=\lfloor\min(H,L/2)^{1/3}\rfloor`$. For $`s\ge2`$, define a linear map to three dimensions by

```math
T_s(x)=(s x_1-x_2,\,s x_2-x_3,\,s x_3-x_4).
```

Its integer kernel is generated by $`u=(1,s,s^2,s^3)`$. Set $`R=(s-1)(L-1)+1`$. Every $`y\in B_3(R)`$ has two distinct preimages in $`B_4(L)`$. To find them, take the least nonnegative solution of

```math
x_4\equiv -s^2y_1-sy_2-y_3\pmod {s^3},
```

and take the same solution plus $`s^3`$. Both choices are at most $`L-1`$ since $`2s^3\le L`$. For each, solve successively $`x_i=(y_i+x_{i+1})/s`$ for $`i=3,2,1`$. The displayed congruence makes all three divisions integral. Since $`0\le y_i\le(s-1)(L-1)`$, the recurrence stays in $`[0,L-1]`$.

Choose both preimages of every point of a cap $`C\subset B_3(R)`$ of size $`\gg R^2`$. Their union $`S`$ is a cap. On a real line $`T_s`$ is constant or injective, so a collinear triple would either lie in a single fiber with only two selected points or give a triple in $`C`$.

Now project $`\mathbb R^3`$ to the plane. Choose the kernel direction outside every line spanned by a difference of distinct points of $`T_s(B_4(L))`$ and every plane spanned by the two differences of a triple of $`C`$. This excludes only a finite union of proper subspaces. The projection preserves the cap $`C`$ and is injective on $`T_s(B_4(L))`$. Its composition with $`T_s`$ therefore has only multiples of $`u`$ as kernel vectors in the box difference set. It has $`U=s^3\asymp H`$, and the two selected preimages over every point of $`C`$ still collide. Since $`R\asymp sL`$, we have $`|S|=2|C|\gg L^2H^{2/3}`$. [The two-preimage lifting inequality](grid-capacity.md#2-lifting-caps-and-choosing-a-lattice-center)

If $`s=1`$, then $`H<16`$. Use $`S=C\times\{0,1\}`$ for a cap $`C\subset B_3(L)`$ of size $`\gg L^2`$. Drop the fourth coordinate and use the same generic planar projection. This gives $`U=1\asymp H`$ and the required size.

Finally, a planar box $`B_2(L)`$ contains a cap $`A`$ of size $`\gg L`$, by taking standard representatives of the field parabola $`(t,t^2)`$ for a prime comparable to $`L`$ and at most $`L`$. The product $`A\times A`$ is a real cap because a line in the product has a nonconstant projection onto at least one factor. Projection onto the first factor has two independent unit kernel vectors, and the product has $`\gg L^2`$ points.
