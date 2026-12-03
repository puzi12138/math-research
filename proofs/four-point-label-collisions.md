# Connected label differences in an unfair four-point convolution

**English** · [简体中文](four-point-label-collisions.zh-CN.md)

Let $`P,B`$ be finite nonnegative real polynomials with constant terms one, $`P`$ having four terms. Suppose $`PB=C=\sum_{s\in S}x^s`$ is binary. Both factors have all coefficients at most one. Call the factorization unfair if either factor has a coefficient strictly between zero and one. Once one factor is binary, division from its unit constant term makes the other integral and hence binary.

Let $`\phi:S\to G`$ preserve zero and all additions $`a+b=c`$ within $`S`$, where $`G`$ is a finite abelian group. Write $`A=\phi(\mathrm{supp}\,P)`$, $`U=\phi(\mathrm{supp}\,B)`$, and $`T=\phi(S)=A+U`$. Assume $`T`$ has trivial translation stabilizer. For general $`T`$ first compose $`\phi`$ with the quotient by that stabilizer, and use the resulting image throughout. Put

```math
r_T(h)=|T\cap(T-h)|,\qquad D=\{h\ne0:r_T(h)\ge4\}.
```

**Theorem.** In any unfair factorization the graph on $`A`$ joining distinct $`a,a'`$ when $`a'-a\in D`$ is connected. In particular $`A\subseteq K=\langle D\rangle`$. On translating each nonempty $`K`$-coset layer of $`S`$ to start at zero, the same $`P`$ occurs with a finite nonnegative cofactor of constant term one. Thus even when some translates overlap in arbitrarily many points, one four-point fair layer suffices if it is a whole nonempty coset layer for this test.

**Proof.** We use the two-label and three-by-three lemmas from the four-intersection theorem. If $`|A|\ge2`$, unfairness excludes $`|U|=1`$, either side of size two, and the case $`|A|=|U|=3`$. The singleton-$`U`$ case follows directly by exposing each piece of $`P`$. If $`a+b'=a'+b`$ for distinct pairs with $`a,a'\in A`$ and $`b,b'\in U`$, write $`h=a'-a=b'-b\ne0`$. Both $`A+b`$ and $`a+U`$ lie in $`T\cap(T-h)`$. Consequently $`r_T(h)\ge\max(|A|,|U|)\ge4`$. [Proofs of the two-label and three-by-three lemmas](four-point-four-overlaps.md)

Now suppose the graph had two or more connected components. Collect the terms of $`P`$ in a component $`V`$ into $`P_V`$. Different products $`P_VB`$ have disjoint ordinary integer supports. Indeed an equality of output exponents would give two label pairs with the same sum, and the preceding bound would join their two $`P`$-labels by an edge. As their sum is $`C`$, every $`P_VB`$ is itself binary. Each $`P_V`$ has at most three terms. Its least and greatest coefficients are one by the two extremal coefficients of $`P_VB`$. Translating the exponents, the one- and two-term cases follow by division and the three-term case by the trinomial theorem. Hence every piece and $`B`$ are binary, a contradiction. This also proves the assertion for a singleton $`A`$, where connectedness is automatic. [Baravelli, Theorem 1](https://hexagonmath.org/pdf/2611.00674v2#page=1)

Since $`0\in A`$, paths in the graph give $`A\subseteq K`$. For a coset $`\gamma`$, the output polynomial on $`\phi^{-1}(\gamma)`$ equals $`P`$ times the part of $`B`$ with labels in $`\gamma`$. The cofactor has the same least exponent as this output and its first coefficient equals one. Removing this common monomial gives the claimed factorization.

For instance in $`\mathbb{Z}/14`$, let $`T`$ consist of the seven even classes and the class $`1`$. Each nonzero even shift gives seven intersections, whereas an odd shift gives two. The stabilizer is trivial and $`K`$ is precisely the even subgroup. Any unfair factor would have to recur on the odd layer alone. This illustrates the coset conclusion when the full image exceeds the four-intersection bound.

## A family for which allowing four intersections is necessary

In $`\mathbb{Z}/19`$, take

```math
R=\{0,1,2,3,5,7,12,13,16\}.
```

For $`1\le h\le9`$, direct enumeration of $`r\in R`$ with $`r+h\in R`$ gives the following lists. Reversing the ordered pairs gives the negative shifts.

| $`h`$ | Starting residues | $`h`$ | Starting residues | $`h`$ | Starting residues |
|---|---|---|---|---|---|
| 1 | 0, 1, 2, 12 | 4 | 1, 3, 12, 16 | 7 | 0, 5, 12, 13 |
| 2 | 0, 1, 3, 5 | 5 | 0, 2, 7, 16 | 8 | 5, 12, 13, 16 |
| 3 | 0, 2, 13, 16 | 6 | 1, 7, 13, 16 | 9 | 3, 7, 12, 13 |

For $`L\ge5`$, retain the full zero column $`19j`$, $`0\le j\le L`$. In each of the other eight residue classes $`r`$ of $`R`$, select any subset of the levels $`19j+r`$ with $`0\le j\le L`$, retaining $`r`$ and $`19+r`$. The modulo 19 labeling has image $`R`$, with four intersections for every nonzero shift. Its zero layer is a complete progression, so the four-intersection theorem proves fairness for every four-point factorization of these outputs. [Four intersections and complete progression layers](four-point-four-overlaps.md)

**All finite abelian labelings of these supports are rigid.** Set $`x=\phi(1)`$. The retained sites give the integer additions

```math
2=1+1,\quad 3=1+2,\quad 5=2+3,\quad 7=2+5.
```

```math
12=5+7,\quad 13=1+12,\quad 16=3+13,\quad 19=3+16.
```

Thus $`\phi(r)=rx`$, $`\phi(19)=19x`$, and $`\phi(19j+r)=(19j+r)x`$ at every retained point, using the full zero column. Let $`q`$ be the order of $`x`$ and $`t`$ the order of $`19x`$. If $`t\ge4`$, translation by $`19x`$ gives at least four starting points in the zero column. If $`t=2`$ or $`3`$ and $`x`$ generates the same subgroup as $`19x`$, the zero column already fills the image and this image has a nonzero period. Otherwise the digit-one column lies in another coset. The retained sites $`1,20`$ give at least one additional start when $`t=3`$, and a full two-cycle when $`t=2`$. Finally $`t=1`$ and $`x\ne0`$ imply $`q=19`$, where every nonzero shift in the generated group gives four intersections by the table. Any quotient label is again an additive label of the same support. Consequently **no nonconstant finite abelian labeling with aperiodic image can certify this family with overlap bound three**, even after passing to a quotient.

**Nonperiodic placement and actual positive factors.** Put $`L=4N-1,\ N\ge3`$. In the zero column keep all levels $`0,\ldots,L`$. In column 1 keep levels $`0,\ldots,4N-5`$. In each of the seven remaining nonzero columns independently keep any union of disjoint four-level groups starting at $`4j,\ 0\le j\le N-2`$, including the first group. All columns are then unions of such groups and

```math
C=(1+x^{19}+x^{38}+x^{57})B,
```

where $`B`$ has exactly one unit coefficient at the bottom of each group. Distinct groups give disjoint output sites, proving the binary product and nonnegativity of its finite cofactor. The first gap of size 19 starts at $`19(4N-4)`$, beyond half the span $`19(4N-1)`$. If this support were two or more equally spaced copies of a cell of span smaller than the spacing, each gap length would first occur inside the first cell or at its right boundary, at or before half the span. Every $`19j`$ is occupied and $`19j-1`$ is empty, so the number of changes grows at least linearly in the span. The general four-point fairness question remains open. The span of a hypothetical unfair factor must occur as a progression step in every layer. [The common progression step](four-point-required-span-difference.md)
