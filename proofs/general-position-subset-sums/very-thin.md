# Very thin fixed-size layers

**English** · [简体中文](very-thin.zh-CN.md) · [Fixed-size layer proof](sparse-layer.md) · [Sixth-root to square-root layer](sixth-root-layer.md)

Let $`P\subset\mathbb R^2`$ be an $`n`$-point set with no three collinear points. Write

```math
\Sigma_h(P)=\left\{\sum_{p\in I}p:I\subseteq P,\ |I|=h\right\},
\qquad M(n,h)=\min_P|\Sigma_h(P)|,
```

and replace $`h`$ by $`\min(h,n-h)`$ when necessary. This note records two bounds outside the cubic matching range covered by the main fixed-size-layer proof. The exact order is left open where the two bounds do not match.

## 1. A superlinear lower bound for every fixed $`h\ge2`$

We first isolate the additive input. If $`B`$ is a finite cap, its generated additive group is a finitely generated torsion-free abelian group, hence isomorphic to $`\mathbb Z^r`$. Choose such an isomorphism $`\psi`$. There are only finitely many nonzero vectors

```math
u+v-u'-v'
```

with $`u,v,u',v'\in\psi(B)`$ and $`u+v\ne u'+v'`$. Choose an integer linear functional $`\ell:\mathbb Z^r\to\mathbb Z`$ that does not vanish on any of these vectors. This is possible because a finite union of proper integer hyperplanes cannot cover $`\mathbb Z^r`$. The map $`\phi=\ell\circ\psi`$ is then a Freiman isomorphism of order two from $`B`$ onto $`\phi(B)\subset\mathbb Z`$. In particular it preserves the cardinalities of the ordinary and restricted two-fold sumsets and preserves nontrivial three-term arithmetic progressions.

Since a cap has no nontrivial three-term arithmetic progression, neither does $`A=\phi(B)`$. Let $`r_3(m)`$ denote the largest size of a subset of $`\{1,\ldots,m\}`$ with no nontrivial three-term arithmetic progression. Ruzsa's sumset theorem gives, for every $`m`$-element progression-free integer set,

```math
|A+A|,|A-A|\gg m\left(\frac{m}{r_3(m)}\right)^{1/4}.
```

Raghavan's Theorem 1.4 gives

```math
r_3(m)\le m\exp\!\left(-c\left(\frac{\log m}{\log\log m}\right)^{1/6}\right)
```

for all sufficiently large $`m`$. Since the $`m`$ diagonal doubles are disjoint from the restricted pair sums of a cap,

```math
|\Sigma_2(B)|=|A+A|-m
\gg m\exp\!\left(c'\left(\frac{\log m}{\log\log m}\right)^{1/6}\right).
```

**(1)**

The constants in (1) are absolute after increasing the threshold for $`m`$. The cited sumset statement is [Ruzsa's theorem as quoted in Schoen, Theorem 1](https://link.springer.com/article/10.1007/s11139-025-01157-9#Sec1), and the progression-free estimate is [Raghavan, Theorem 1.4](https://arxiv.org/html/2603.27045v3#S1).

We now transfer (1) to every fixed layer. Choose a linear functional $`\lambda`$ that is distinct on $`P`$, and let $`s=\min\{h-2,\lfloor n/4\rfloor\}`$. Pair the $`s`$ leftmost points with the $`s`$ rightmost points. Fix $`h-2-s`$ points from the middle when this number is positive, and let $`B`$ be the remaining middle set. Then

```math
|B|=n-h+2-s\ge n/4.
```

For $`0\le k\le s`$, let $`G_k`$ be the sum of the fixed middle points, the right endpoint of the first $`k`$ pairs, and the left endpoint of every other pair. Each set

```math
G_k+\Sigma_2(B)
```

lies in $`\Sigma_h(P)`$. Every pair replacement increases the $`\lambda`$-value by more than the $`\lambda`$-diameter of $`B`$. Therefore the translates with $`k=0,2,4,\ldots`$ are disjoint, because the $`\lambda`$-width of $`\Sigma_2(B)`$ is at most twice the diameter of $`B`$. Consequently

```math
|\Sigma_h(P)|\ge\bigl(\lfloor s/2\rfloor+1\bigr)|\Sigma_2(B)|.
```

**(2)**

When $`2\le h\le n/4`$, $`s=h-2`$, so (2) gives the exact comparison

```math
M(n,h)\ge\left\lfloor\frac h2\right\rfloor M(n-2h+4,2).
```

**(3)**

Combining (1) and (2), for all sufficiently large $`n`$ and $`2\le h\le n/2`$,

```math
M(n,h)\gg hn\exp\!\left(c'\left(\frac{\log n}{\log\log n}\right)^{1/6}\right).
```

**(4)**

In particular, $`M(n,h)/n\to\infty`$ for every fixed $`h\ge2`$. This is a superlinear lower bound, not a complete asymptotic formula for fixed $`h`$.

## 2. A sphere-layer upper bound

For $`2\le h\le n/2`$, put

```math
U=\log(2n),\qquad V=\log(2h),\qquad
k=\left\lceil\sqrt{U/V}\right\rceil,\qquad d=k+2,\qquad
q=\left\lceil(dn)^{1/k}\right\rceil.
```

Consider the integer box $`\{0,\ldots,q-1\}^d`$. Its squared norm takes at most $`dq^2`$ values, so one sphere contains at least

```math
\frac{q^{d-2}}d\ge n
```

grid points. A line meets a Euclidean sphere in at most two points, so this sphere contains no three collinear points. Keep any $`n`$ of its points.

There is a linear projection $`\pi:\mathbb R^d\to\mathbb R^2`$ for which the projected points still have no three collinear points. Indeed, for each of the finitely many triples, the condition that the projected area vanish is a nonzero polynomial in the entries of $`\pi`$. A finite union of its zero sets cannot fill the space of projections. The projected $`h`$-fold sums have at most

```math
(hq)^d
```

possible coordinate values. Since $`q\le2(dn)^{1/k}`$,

```math
\log\frac{(hq)^d}{n}
\le (k+2)V+\frac{2\log n}{k}+\left(1+\frac2k\right)\log d
\ll\sqrt{UV}.
```

Here $`\sqrt{U/V}\le k\le2\sqrt{U/V}`$, $`1<V\le U`$, and the logarithmic $`d`$-term is absorbed by $`\sqrt{UV}`$. Hence

```math
M(n,h)\le n\exp\!\left(C\sqrt{\log(2n)\log(2h)}\right).
```

**(5)**

This is the sphere construction in [Pach, Theorem 2](https://cims.nyu.edu/~pach/publications/midpoint.pdf#page=2), with the parameters written so that the dependence on $`h`$ is explicit.

The elementary lower bound $`M(n,h)\ge n-h+1`$ follows by fixing $`h-1`$ points and varying the last point. Thus (5) implies

```math
M(n,h)=n^{1+o(1)}
\qquad\text{whenever }h=n^{o(1)}.
```

This statement determines only the main power of $`n`$. For $`h=1`$, $`M(n,1)=n`$ exactly. For each fixed $`h\ge2`$, (4) shows that the ratio to $`n`$ diverges, while (5) still gives the exponent $`1+o(1)`$. The full order in the very thin range $`2\le h=o(n^{1/6})`$ remains open.
