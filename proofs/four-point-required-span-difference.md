# A cofactor difference characterizes fairness in four-point uniform sums

**English** · [简体中文](four-point-required-span-difference.zh-CN.md)

Let $`X,Y`$ be independent, finitely supported integer-valued random variables. Assume that $`X`$ takes exactly four values and that $`X+Y`$ is uniform on its support. Translate the two minima to zero. Write $`E=\{0,u,v,w\}`$, with $`0\lt u\lt v\lt w`$, for the support of $`X`$, and $`D`$ for the support of $`Y`$.

**Theorem.** The following three conditions are equivalent.

1. Both $`X`$ and $`Y`$ are uniform on their own supports.
2. No two points of $`D`$ differ by $`w`$.
3. Every point of $`S=E+D`$ has a unique representation as $`e+j`$ with $`e\in E`$ and $`j\in D`$.

If the factorization is unfair, there is some $`j\in D`$ with $`j+w\in D`$, and the output contains all seven sites

```math
j+\bigl(E\cup(w+E)\bigr)=j+\{0,u,v,w,w+u,w+v,2w\}.
```

The span $`w`$ is therefore the common difference of a three-term progression in $`S`$. The conclusion holds for every finite cofactor size and span, and for equal or unequal inner weights.

## The proof from endpoint contributions

Divide each probability generating polynomial by its constant coefficient. The least sum has a unique representation, so the normalized factors satisfy

```math
P=1+s x^u+t x^v+x^w,\qquad B=\sum_{j\in D} b_j x^j,\qquad PB=\sum_{n\in S}x^n.
```

Indeed, each factor has constant term one. Its coefficients are at most one because the other constant term is one, and both leading coefficients equal one because their product is one. We have $`0\lt s,t\le1`$, and put $`b_j=0`$ outside $`D`$. A polynomial is binary if all its coefficients are zero or one. Both factors are binary exactly when both variables are uniform on their supports.

Assume that $`D`$ contains no pair at distance $`w`$. The output pairs $`j,j+w`$ for $`j\in D`$ are disjoint. Their endpoint contribution at each site equals $`b_j`$. If $`b_j\lt 1`$, each site needs at least one inner contribution. Neither inner row can reach both sites, since its two parents would be a distance $`w`$ apart. Thus exactly one inner term reaches each site, using the two different rows. If $`b_j=1`$, neither site needs any other term. Elsewhere only the two inner rows can contribute.

If $`s,t\lt 1`$, the coefficient at $`u`$ gives $`b_u=1-s\gt 0`$. The $`u`$-row with parent $`0`$ fills the gap $`s`$ there, so the $`v`$-row must fill the same gap at $`u+w`$. This gives $`t\ge s`$. Reversing both polynomials gives the reverse inequality. If just one inner row has fractional weight $`a`$, its contribution $`a b_i`$ at each $`i\in D`$ must have a single companion from a unit row. The finite set of positive cofactor values is thus closed under $`y\mapsto1-ay`$. Iterating from $`1`$ yields infinitely many distinct values, as the nonzero distance to $`1/(1+a)`$ is multiplied by $`0\lt a\lt 1`$ each time. When both inner weights are one, integral division already gives fairness.

It remains to exclude $`s=t=a\lt 1`$. Put $`d=v-u`$ and $`c=w-d\gt 0`$. Match every $`u`$-row term to a $`v`$-row term. At a fractional endpoint pair match the two inner contributions across its endpoints. At an output with no endpoint, match the two inner terms there. Both are needed because each is less than one. These disjoint matches exhaust each row, so they give a permutation of $`D`$,

```math
\pi(i)=i-d+\epsilon_i w,\qquad \epsilon_i\in\{-1,0,1\}.
```

If $`\epsilon_i=\pm1`$, then $`b_{\pi(i)}=b_i`$, since the two gaps filled are equal. If $`\epsilon_i=0`$, then $`a(b_i+b_{\pi(i)})=1`$. In each residue modulo $`w`$, distinct cofactor sites are separated by at least $`2w`$, and the difference of two corrections $`\epsilon_i w`$ is at least $`-2w`$. Injectivity rules out equality of two images. Hence $`\pi`$ preserves ranks as it bijects each nonempty residue fiber to the fiber translated by $`-d`$.

Start with $`j=0`$. We induct on sites $`j`$ for which $`j`$ is the least cofactor site in its residue, $`b_j=1`$, and $`r=j+u`$ is a cofactor site with $`b_r=1-a`$. The calculation of $`b_u`$ gives the initial case. The $`u`$-term from $`j`$ fills the gap at the lower endpoint $`r`$, so its match is $`j'=\pi(j)=j+c`$, a new residue minimum with $`b_{j'}=1`$. Write $`k=\pi(r)`$.

- If $`k=r-d`$, the two inner terms at $`r+u`$ give $`a(b_r+b_k)=1`$. At the endpoint $`k+w=j'+u`$, the $`u`$-term from $`j'`$ fills the sole gap, giving $`b_k=1-a=b_r`$. This would give $`1=2a(1-a)\le1/2`$.
- If $`k=r-d-w`$, then $`b_k=b_r\lt 1`$. One of the endpoints $`k,k+w`$ requires a $`u`$-parent. The only possible indices $`j'-2w,j'-w`$ are below the minimum in their residue.
- Thus $`k=r-d+w=j'+u`$, with $`b_k=b_r=1-a`$. The three induction facts hold at $`j'`$.

The positive increments $`j'=j+c`$ contradict finiteness.

For an explicit location when $`0\lt t\lt s\lt 1`$, the contributions at $`u,w`$ give $`b_u=1-s`$ and $`b_w=0`$. The coefficient at $`u+w`$ is then one and satisfies

```math
b_{u+w}=s-t b_{u+w-v}\ \ge\ s-t\gt 0 .
```

Thus $`u,u+w`$ are such a pair. Reversing both factors gives the corresponding statement for $`0\lt s\lt t\lt 1`$.

We have proved that condition 2 implies condition 1. For binary factors the product coefficients count representations, giving condition 3. A pair $`j,j+w\in D`$ would give two representations at $`j+w`$, so condition 3 implies condition 2. In an unfair factorization the endpoint terms from such a pair contribute $`b_j+b_{j+w}\le1`$ at their common site. Both coefficients are positive and strictly less than one. Each contributes an entire translate of $`E`$ to $`S`$, which proves the seven-site assertion.

## The same span in every component and every label layer

Join $`j,k\in D`$ when $`j+E`$ and $`k+E`$ intersect. Different connected components give disjoint output supports. Restricting $`B`$ to one component therefore gives another binary product with the same $`P`$. The least cofactor coefficient in that component is one by the least output coefficient, so translating its least index to zero gives a normalized factorization. If the original factorization is unfair, $`P`$ has a fractional coefficient, since a binary $`P`$ would give a binary $`B`$ by coefficient recursion. Thus every component must contain a pair a distance $`w`$ apart, and its output contains a translate of the same seven sites.

For a finite set of integers $`V`$, put

```math
\mathcal{D}_3(V)=\{d\in\mathbb{Z}_{\gt 0}:\ \exists z\in\mathbb{Z},\ \{z,z+d,z+2d\}\subseteq V\}.
```

The finite-group labeling results give the same normalized $`P`$ on each of their nonempty coset layers. Apply the theorem to each layer. Then $`w`$ belongs to the intersection of all their sets $`\mathcal{D}_3(V)`$, and each layer contains a translate of $`E\cup(w+E)`$. The translates may start at different points. Thus disjoint step sets in two layers already force fairness for all four-point spans. [Localization under four intersections](four-point-four-overlaps.md) · [Localization from connected label differences](four-point-label-collisions.md)

## An output with disjoint step sets

Choose $`m\ge10,\ L\ge3`$, sets $`I\subseteq\{0,\ldots,L\}`$ and $`J\subseteq\{1,2,\ldots\}`$ finite, with $`0\in I`$ and $`J\ne\varnothing`$. Take

```math
B=\sum_{i\in I}x^{mi}+\sum_{j\in J}x^{1+m(L+1)j},\qquad C=(1+x+x^2+x^3)B .
```

Within each family the starts of the length-four intervals differ by at least $`m`$. The first start in the second family exceeds the last start in the first family by at least $`m+1`$, so all intervals are disjoint. This verifies a genuine normalized finite four-point factorization. The output modulo $`m`$ consists of the five consecutive classes $`0,\ldots,4`$. Its stabilizer is trivial and each nonzero overlap is at most four. Its layer $`0`$ is $`mI`$, where any three-term step is at most $`mL/2`$. Layer $`4`$ is $`4+m(L+1)J`$, where any three-term step is at least $`m(L+1)`$. Thus every four-point factorization of $`C`$ is fair. Taking $`I`$ and $`J`$ to contain long intervals allows both layers to have arbitrarily many progressions.

The equivalence assumes a uniform-sum realization. Whether any four-point support admits an unfair realization remains open.
