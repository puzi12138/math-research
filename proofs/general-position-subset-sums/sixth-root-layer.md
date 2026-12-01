# Fixed-size planar subset sums from the sixth-root to the square-root scale

**English** · [简体中文](sixth-root-layer.zh-CN.md)

Let $`P\subset\mathbb R^2`$ be an $`n`$-point set with no three collinear points. Let $`\Sigma_j(P)`$ be the set of distinct sums of exactly $`j`$ different points of $`P`$, and let $`M(n,j)`$ be the minimum of $`|\Sigma_j(P)|`$ over these sets. For $`1\le j<n`$ write $`h=\min\{j,n-j\}`$. Taking complements gives $`\Sigma_{n-j}(P)=\sum_{p\in P}p-\Sigma_j(P)`$, so it suffices to count the $`h`$-point sums.

**Theorem.** For every $`n\ge3`$ and every $`j`$ with $`n^{1/6}\le h\le\sqrt n`$,

```math
M(n,j)=\Theta(h^3 n^{3/2}),
```

with absolute constants uniform in $`n`$ and $`j`$. In particular, the layers with $`j=\lfloor n^{1/6}\rfloor`$, $`\lfloor n^{1/3}\rfloor`$, and $`\lfloor\sqrt n\rfloor`$ have respective minima of order $`n^2`$, $`n^{5/2}`$, and $`n^3`$. The square-root endpoint agrees with the earlier bound $`\Theta(h^2n^2)`$ for $`\sqrt n\le h\le n/2`$. [Earlier fixed-layer result](sparse-layer.md)

## 1. Growth with repeated summands

Put

```math
G(a,m)=\min\{a^2 m^2,\ a^3 m^{3/2},\ a^6m\}.
```

Let $`E`$ consist of $`m\ge3`$ planar points with no three collinear, take $`p_0\in E`$, and put $`X=E-p_0`$. Write $`tX`$ for the sums of $`t`$ terms from $`X`$, allowing repeats. We claim that $`|tX|\ge bG(t,m)`$ holds with an absolute $`b>0`$ for all integers $`t\ge2`$.

If $`|tX|>t^6m`$, the claim is immediate. Otherwise apply the Nguyen–Vu long-range inverse theorem with growth exponent $`6`$. The group $`\mathbb R^2`$ is torsion-free and $`0\in X`$, so the theorem gives a symmetric generalized arithmetic progression containing $`X`$. Its parameter box maps injectively to the progression, whose size $`W`$ satisfies $`W\le C_6t^{-r}|tX|`$, where $`r`$ is the rank. Discarding coordinates of length one preserves the bound with the resulting rank. [Nguyen–Vu, *Optimal inverse Littlewood–Offord theorems*, Theorem 3.2](https://arxiv.org/html/1004.3967#S3)

The resulting rank is at least two since $`X`$ spans the plane. Let $`W_i`$ be the number of values of coordinate $`i`$, so $`W=\prod_i W_i`$. Fixing the other coordinates gives a line containing at most two points of $`X`$. The $`W/W_i`$ such fibers give $`m\le2W/W_i`$, and multiplying over $`i`$ gives $`W\ge(m/2)^{r/(r-1)}`$. For ranks $`2,3,4,5`$ this yields the first four bounds below, up to absolute factors. For rank at least six, use $`W\ge m`$.

```math
t^2 m^2,\quad t^3 m^{3/2},\quad t^4 m^{4/3},\quad t^5 m^{5/4},\quad t^6m.
```

The rank-four bound is a weighted geometric mean of the rank-three and rank-six bounds, with weights $`2/3`$ and $`1/3`$. The rank-five bound dominates their weighted geometric mean with weights $`1/3`$ and $`2/3`$, since $`5/4\ge7/6`$. Thus the minimum of the five bounds is $`G(t,m)`$.

## 2. Lower bound for sums of different points

For a finite nonempty set $`S`$ of vectors, put $`d_S(x)=|(S+x)\setminus S|`$. Translating by $`-b`$ gives $`|(S+a)\cup(S+b)|=|S|+d_S(a-b)`$. Also, $`d_S(x+y)\le d_S(x)+d_S(y)`$ by the triangle inequality for symmetric difference, since $`d_S(x)=|(S+x)\triangle S|/2`$. If $`d_S(x)\le\eta|S|`$ for every $`x\in X`$, then $`|S\cap(S+y)|\ge(1-t\eta)|S|`$ for every $`y\in tX`$. For $`t\eta<1`$, counting ordered pairs by their difference shows that

```math
|S|^2=\sum_{y\in S-S}|S\cap(S+y)|\ge(1-t\eta)|S|\,|tX|.
```

We prove $`|\Sigma_h(P)|\ge cG(h,n)`$ by strong induction on $`h`$, simultaneously for all $`n\ge4h`$. For $`h<200`$, fix $`h-1`$ points and vary the last one. The resulting $`n-h+1\ge3n/4`$ sums suffice since $`G(h,n)\le200^6n`$.

For $`h\ge200`$, take a subset $`P_0`$ of size $`n_0=\lfloor n/2\rfloor`$ and start with $`S=\Sigma_s(P_0)`$, where $`s=\lfloor h/2\rfloor`$. The seed satisfies $`n_0\ge4s`$ and $`s<h`$, so the induction applies to it throughout this range. Since $`s\ge h/3`$, $`n_0\ge n/3`$, and the total degree of each term in $`G`$ is at most seven, we start with $`|S|\ge c\,3^{-7}G(h,n)`$.

Set $`\eta=40/h`$. Up to $`s`$ times, find two distinct unused points $`a,b`$ outside $`P_0`$ with $`d_S(a-b)>\eta|S|`$, replace $`S`$ by $`(S+a)\cup(S+b)`$, and remove both points from the unused pool. After $`\ell`$ steps each sum uses $`s`$ points of $`P_0`$ and one from each of the $`\ell`$ disjoint pairs. At least $`n-n_0-2\ell\ge n/4\ge h`$ points remain unused. Adding the sum of a fixed choice of $`h-s-\ell`$ of them embeds a translate of $`S`$ in $`\Sigma_h(P)`$.

If all $`s`$ steps occur, the size grows by at least $`(1+40/h)^s\ge e^{100/9}>3^7`$. The inequality follows from $`s\ge h/3`$ and $`\log(1+40/h)\ge100/(3h)`$ for $`h\ge200`$.

If the process stops early, take the remaining set $`E`$ of size $`m\ge n/4`$, choose $`p_0\in E`$, and let $`X=E-p_0`$. Each $`x\in X`$ has $`d_S(x)\le\eta|S|`$. For $`t=\lfloor h/100\rfloor`$ we have $`t\ge2`$, $`t\ge h/200`$, and $`t\eta\le2/5`$. The ordered-pair count and the repeated-summand bound now give

```math
|S|\ge \tfrac35 |tX|\ge \tfrac{3b}{5}G(t,m)
\ge \frac{3b}{5\cdot200^7}G(h,n).
```

One absolute $`c>0`$ works in the base case and both branches. This induction includes seed layers below the sixth-root scale. The repeated sums in $`tX`$ serve as translation vectors. Every actual sum placed in $`\Sigma_h(P)`$ uses distinct points.

For $`n/4<h\le n/2`$ and $`n\ge16`$, we have $`h\ge\sqrt n`$. The earlier fixed-layer lower bound gives $`|\Sigma_h(P)|\gg h^2n^2\ge G(h,n)`$. Decreasing the absolute constant handles $`n<16`$ because each layer is nonempty. [Earlier fixed-layer result](sparse-layer.md)

## 3. Upper bound from a three-dimensional integer grid

Pór and Wood showed that a three-dimensional integer grid of side $`q`$ can contain $`\Theta(q^2)`$ points with no three collinear. For odd primes their modular construction uses $`x^2+y^2`$ when $`p\equiv3\pmod4`$. We use the same construction with an anisotropic quadratic form, which permits any odd prime, and count the fixed-size sums before projecting to the plane. [Pór–Wood, *No-Three-in-Line-in-3D*, Theorem 1 and Lemma 5](https://users.monash.edu/~davidwo/papers/PorWood-No3InLine3D-Algo07.pdf#page=4)

Take $`q=\lceil\sqrt n\rceil`$ and choose a prime $`q<p<2q`$ by Bertrand's postulate. Choose a nonsquare $`d\in\mathbb F_p^\times`$. The graph of $`Q(x,y)=x^2-dy^2`$ in $`\mathbb F_p^3`$ has $`p^2`$ points. Any vertical line meets it at most once. On a line of direction $`(u,v,w)`$ with $`(u,v)\ne(0,0)`$, the condition for intersection is a quadratic equation in the line parameter with leading coefficient $`u^2-dv^2\ne0`$. Hence each such line meets the graph at most twice.

Take the integer representatives of all coordinates in $`[0,p-1]`$. If three of these real points were collinear, all two-by-two minors of their two difference vectors would vanish over the integers and therefore modulo $`p`$. The three distinct finite-field points would be collinear, which was just ruled out. Keep any $`n`$ of the integer points as $`U`$. Choose a linear projection $`\pi:\mathbb R^3\to\mathbb R^2`$ whose kernel line lies in none of the finitely many planes spanned by the two difference vectors of a triple in $`U`$. The image $`P=\pi(U)`$ has $`n`$ points with no three collinear. Each coordinate of an $`h`$-point sum in $`U`$ is an integer in $`[0,h(p-1)]`$, and $`\Sigma_h(P)=\pi(\Sigma_h(U))`$. Thus

```math
M(n,j)\le |\Sigma_h(P)|\le (h(p-1)+1)^3=O(h^3n^{3/2}).
```

Throughout $`n^{1/6}\le h\le\sqrt n`$, the minimum defining $`G(h,n)`$ equals $`h^3n^{3/2}`$, so the two bounds match. If $`h=\lfloor n^{1/6}\rfloor`$, then $`h\ge n^{1/6}/2`$ makes both $`h^6n`$ and $`h^3n^{3/2}`$ comparable to $`n^2`$, and $`h^2n^2\ge n^2`$. The floor at the square-root scale satisfies $`h\ge\sqrt n/2`$ and gives order $`n^3`$ by the same bounds. The floor at the cube-root scale gives order $`n^{5/2}`$.

## 4. Fixed layers in three dimensions

The same minima hold for vectors lifted from the plane by $`p\mapsto(p,1)`$, since every sum in their $`j`$th layer has last coordinate $`j`$. They also hold for arbitrary sets of $`n`$ real three-dimensional vectors with every three distinct vectors linearly independent. Their endpoints have no three collinear, so a projection as in the preceding section gives a planar set and can only decrease each layer's cardinality. The lift gives the reverse bound on the minimum.
