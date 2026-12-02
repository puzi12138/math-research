# Peak locations and finite witnesses for variable leaf clusters

**English** · [简体中文](leaf-parameters.zh-CN.md) · [Zero forcing on trees](README.md)

Start with a fixed graph and attach leaves at specified vertices. A finite list of vertex-deleted graphs determines whether a given layer is a peak for every choice of the leaf counts. With two variable clusters, failure of unimodality has a witness of explicitly bounded size. For double brooms one can locate every peak in closed form. We count all ordinary zero forcing sets, including disconnected sets. In $`Q(y)=\sum_k c_k y^k`$ the index counts initially white vertices, so a white peak at $`k`$ gives a blue peak at $`n-k`$ on an $`n`$-vertex graph.

## The increment from one new leaf

Fix a finite simple graph $`G`$ and a nonempty set $`J`$ of its vertices. Attach $`a_i\ge A_i\ge2`$ new leaves to each $`i\in J`$, with prescribed integer lower bounds. Two white leaves at the same vertex block each other permanently. Thus a successful coloring leaves at most one new leaf white in each cluster. A spare blue leaf can turn its center blue at the outset, with the original center color still counted.

Designate $`A_i`$ leaves as the base leaves of cluster $`i`$. For $`Z\subseteq J`$, let $`B_Z`$ be $`G-Z`$ with $`A_i`$ leaves attached at each remaining $`i\in J\setminus Z`$. Put $`Q=1`$ for the empty graph. Classify successful colorings by the set $`Z`$ of clusters using a white leaf outside their base leaves. Each such center must save its only force for that leaf. After turning the center blue we can delete it together with its new leaves. All the other leaves outside the base leaves are blue and can be discarded. Keeping track of the original colors gives

```math
 Q_{\boldsymbol a}(y)=\sum_{Z\subseteq J}\left(\prod_{i\in Z}(a_i-A_i)\right)
 y^{|Z|}(1+y)^{|Z|}Q_{B_Z}(y).
```

In particular, adding one leaf to a cluster already containing two or more new leaves adds exactly $`y(1+y)`$ times the polynomial obtained by deleting that center and its cluster. Old leaves of the base graph are treated as base vertices throughout.

Put $`u_i=A_i/a_i`$ and divide by $`\prod_i a_i`$. The resulting polynomial is a convex combination of the following $`2^{|J|}`$ polynomials, with weights $`\lambda_Z`$:

```math
 P_Z(y)=\frac{y^{|Z|}(1+y)^{|Z|}Q_{B_Z}(y)}
                  {\prod_{i\in J\setminus Z}A_i},
 \qquad
 \lambda_Z=\prod_{i\in Z}(1-u_i)\prod_{i\in J\setminus Z}u_i.
```

Any fixed homogeneous weak linear inequality in the coefficients holds for all integer $`a_i\ge A_i`$ exactly when it holds for every $`P_Z`$. For necessity let all cluster sizes in $`Z`$ tend to infinity through integers and keep the others at their lower bounds. In particular one can test whether $`j`$ is always a global peak by testing $`c_j\ge c_k`$ for every $`k`$. If all corners are nondecreasing up to one common layer and nonincreasing from the next, the size counts are unimodal for every admissible graph. Separate unimodality at the corners alone does not supply those common directions.

## A bounded witness for two clusters

Attach $`a,b\ge2`$ new leaves at two distinct vertices of an $`s`$-vertex graph. Set

```math
 H=\binom{s}{\lfloor s/2\rfloor},\qquad L=2H+1,\qquad K=2H^2+4H+1.
```

**If some leaf counts produce a nonunimodal sequence, some pair with both counts at most $`K`$ does so.** There is no shape or coefficient assumption on the remainder.

Fix which clusters contain a white leaf, and fix the identities of those leaves. At most $`H`$ colorings of the base vertices occur in any layer. Each adjacent difference has the form

```math
 F(a,b)=\alpha ab+\beta a+\gamma b+\delta,\qquad
 |\alpha|,|\beta|,|\gamma|,|\delta|\le H ,
```

with integer coefficients. The white degree is at most $`s+2`$. From a nonunimodal sequence choose a strict decrease followed by a strict increase. Negate the first difference so that two strict positive signs are required.

If one variable is smaller than $`L`$, hold it fixed. The two conditions are affine in the other variable. A nonconstant affine form has a root of absolute value at most $`H(L+1)`$, so a larger variable exceeding $`H(L+1)+1`$ may be reduced to that value. If both variables are at least $`L`$, every form with $`\alpha\ne0`$ has the sign of $`\alpha`$, since $`2H/L+H/L^2\lt 1`$. The at most two remaining conditions may be expressed as weak integer inequalities with right-hand sides of absolute value at most $`H+1`$. With $`a,b\ge L`$ these define a closed polyhedron in the plane containing a feasible integer point.

This polyhedron contains no line. It is the sum of its vertex hull and a cone with at most two extreme rays. For a vertex at the intersection of two oblique lines, Cramer's rule bounds both coordinates by $`2H(H+1)`$. A vertex on a coordinate boundary has both coordinates at most $`H(L+1)+1`$, which also bounds the first case. Each extreme ray has a nonnegative primitive integer direction with coordinates at most $`H`$: it is axial or perpendicular to an integral row with entries of absolute value at most $`H`$. Express the feasible integer point as a convex combination of vertices plus nonnegative multiples of those directions. Subtract the integer part of each multiplier times its direction. This leaves a feasible integer point of coordinates at most $`H(L+1)+1+2H=K`$. The argument includes segments, rays, singletons and bounded polygons.

Together with the long-spine theorem, this reduces the existence of a caterpillar counterexample with at most two spine positions bearing multiple leaves to finitely many templates and leaf counts. For one variable the affine root bound suffices, and a template with no variable is already fixed. The long-spine threshold has no numerical value here, and this reduction does not determine the outcome on every template. [Long-spine theorem](long-spines.md)

## All peaks of a double broom

Let the two ends bear $`a,b\ge2`$ leaves, with $`q\ge0`$ leafless vertices between them. Set $`r=\lfloor q/2\rfloor+1`$ and denote the Catalan numbers by $`C_j=\binom{2j}{j}/(j+1)`$. For odd $`q`$ the unique white peak is $`(q+5)/2`$. For even $`q=2m`$ put

```math
 D=ab(C_r-m)-(a+b)C_r-\frac{3rC_r}{r+2}.
```

For $`D\lt 0`$ the unique peak is $`r+1`$, for $`D>0`$ it is $`r+2`$, and for $`D=0`$ both layers are peaks. When $`q=2`$ the switch occurs at $`(a-2)(b-2)=7`$. The even formula includes adjacent hubs, $`q=0`$.

Write $`B_k=\binom{q+2}{k}`$, let $`F_q`$ count successful white sets on the $`q`$-vertex path with $`F_0=1`$, and set $`g_k=[y^k](1+y)^2F_q`$, taking coefficients outside the range as zero. An end without a white leaf can assist the middle path. If both ends have white leaves the path must clear itself. Thus $`c_k=B_k+(a+b)B_{k-1}+abg_{k-2}`$. [Counting proof](broom.md)

For $`j\lt r`$ one has $`g_j=B_j`$. A failed path coloring has two white ends and no adjacent blues. At $`r`$ the resulting deficit is $`m`$ for even $`q=2m`$ and one for odd $`q=2m+1`$, as is seen by placing $`q-j`$ blues in the $`j-1`$ gaps between whites. At $`q=0`$ we have $`g=B`$. Since $`g`$ counts a down-set on $`q+2`$ positions, it is nonincreasing from $`r`$ onwards. The binomial differences now show that $`c`$ strictly increases through $`r+1`$ and strictly decreases from $`r+2`$ on its positive support. At the left join use $`B_{r+1}-B_r=-C_r,\ B_r-B_{r-1}=C_r`$ and $`a+b>1`$ when $`q`$ is even. When it is odd the first difference is zero and the second is positive. On the right, if $`r+2\le k\lt \deg Q`$, then $`k\le q+3`$ and $`B_k-B_{k-1}\lt 0`$. Its multiplier $`a+b`$ is positive, and the other two contributions to $`c_{k+1}-c_k`$ are nonpositive, including at the last step. The one remaining difference $`c_{r+2}-c_{r+1}`$ is $`D`$ for even $`q`$, and $`ab(C_{r+1}-1)-C_{r+1}>0`$ for odd $`q`$. Since $`C_{m+1}\ge2m`$, $`D`$ is nondecreasing separately in $`a`$ and $`b`$. Enlarging a cluster can thus move a white peak to the right by at most one layer.
