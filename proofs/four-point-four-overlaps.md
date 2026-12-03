# Four-point convolution factors with at most four intersections between label translates

**English** · [简体中文](four-point-four-overlaps.zh-CN.md)

Let $`S`$ be a finite set of nonnegative integers containing $`0`$, and put $`C(x)=\sum_{n\in S}x^n`$. A normalized factorization $`C=PB`$ has finite polynomials with nonnegative real coefficients and $`P(0)=B(0)=1`$. Call it *fair* when both factors have coefficients in $`\{0,1\}`$. We consider factorizations with four positive coefficients in $`P`$. The cofactor $`B`$ may have any finite support. Dividing each factor by its value at one gives independent integer-valued variables whose sum is uniform on $`S`$.

An additive labeling on $`S`$ is a map $`\phi:S\to G`$ into a finite abelian group such that $`\phi(0)=0`$ and $`\phi(i+j)=\phi(i)+\phi(j)`$ whenever $`i,j,i+j\in S`$. Write $`T=\phi(S)`$ and let $`H=\{h\in G:T+h=T\}`$ be its translation stabilizer.

**Theorem.** Suppose

```math
|T\cap(T+h)|\le 4|H|\qquad(h\in G\setminus H).
```

In every unfair normalized four-point factorization the support of $`P`$ lies in $`\phi^{-1}(H)`$. For every coset $`\gamma\in G/H`$ whose layer $`S_\gamma=\{n\in S:\phi(n)\in\gamma\}`$ is nonempty, the *same* $`P`$ occurs in a normalized nonnegative factorization of the layer after translating its minimum to zero. In particular, if every normalized four-point factorization of one nonempty layer is fair, every such factorization of $`S`$ is fair. A counterexample with the least possible output cardinality would satisfy $`T=H`$ for every labeling obeying this bound.

For a fixed normalized $`P`$ with support in the identity layer, checking the layers is also sufficient. If $`m_\gamma=\min S_\gamma`$ and every $`x^{-m_\gamma}\sum_{n\in S_\gamma}x^n=P B^{(\gamma)}`$ has a finite nonnegative cofactor, then $`B=\sum_\gamma x^{m_\gamma}B^{(\gamma)}`$ realizes $`P`$ on $`S`$.

## Passing from label sums to binary factors

As $`T`$ is a union of $`H`$-cosets, overlaps in $`G/H`$ have the displayed cardinalities divided by $`|H|`$, and the image of $`T`$ in that quotient has trivial stabilizer. Work in this quotient, again writing $`G,T,\phi`$ for the group, image and labeling. Thus $`T+h\ne T`$ for $`h\ne0`$, and every such overlap has at most four elements.

Write $`E=\mathrm{supp}\,P`$, $`D=\mathrm{supp}\,B`$, $`A=\phi(E)`$ and $`U=\phi(D)`$. Nonnegativity and the two unit constant terms give $`E,D\subset S`$ and $`E+D=S`$. In particular $`A+U=T`$. For $`a\in A`$ let $`P_a`$ retain the original monomials of $`P`$ labeled $`a`$. Define $`B_j`$ and $`C_t`$ similarly. In the ordinary integer-exponent polynomial ring the labeling gives

```math
C_t=\sum_{\substack{a\in A,\ j\in U\\ a+j=t}}P_a B_j.
```

Every positive coefficient of a factor is at most one by the unit constant term of the other factor. When $`|A|\ge2`$, every $`P_a`$ has at most three terms. If an output label $`t`$ has only one representation $`a+j`$, then $`P_aB_j=C_t`$ is binary. Its least and greatest coefficients force the corresponding coefficients of each factor to be one. After shifting the least exponents to zero, a one- or two-term $`P_a`$ is already binary. Coefficient recursion using its constant term one makes $`B_j`$ integral, hence binary. For a three-term $`P_a`$ both factors are binary by the trinomial factor theorem. The same conclusion holds if all the other products at $`t`$ are already known to have integer coefficients. Subtract them from $`C_t`$ and the remaining $`P_aB_j`$ has integral coefficients in $`[0,1]`$. We say that this output label *exposes* the pair when the argument proves both polynomial pieces binary. [Baravelli, *The Unfair 0–1 Polynomial Conjecture for Trinomial Factors*, v2](https://hexagonmath.org/2611.00674v2)

It suffices to expose all groups on either side. The corresponding whole factor is then binary, and division using its unit constant term makes the other factor binary as well. We may translate the two label sets independently in the following arguments. Such shifts just reindex the input groups and shift the output labels by their sum.

If $`|A|=1`$, then $`A=\{0\}`$ and $`C_j=PB_j`$ for each nonempty layer. Its least exponent is the least exponent of $`B_j`$, with coefficient one. This proves the reduction to the individual layers. We now assume $`|A|\ge2`$ and prove fairness.

## One or two groups on one side

If $`|U|=1`$, every representation is unique. If either side has two elements, translate that side to $`\{0,h\}`$ and denote the other side by $`Y`$. Were $`Y+h=Y`$, the sum image would have period $`h`$. Otherwise finiteness gives $`j,k\in Y`$ such that $`j-h\notin Y`$ and $`k+h\notin Y`$. The sums $`0+j`$ and $`h+k`$ expose both groups on the two-element side. This argument needs only $`Y+h\ne Y`$ and will also be used after taking a further quotient.

## Three groups on each side

**Lemma.** Suppose $`|A|=|U|=3`$ and $`A+U`$ has trivial stabilizer. Every normalized factorization as above is fair, without an overlap bound.

Suppose one label triple is $`\{a,a+h,a+2h\}`$ with distinct points, and let $`K=\langle h\rangle`$. If the other triple meets at least two $`K`$-cosets, one coset contains a single point of that triple. Its three sums with the progression are uniquely represented, exposing all groups of the progression. If the other triple lies in one coset, the sum lies in a single $`K`$-coset. It misses a point of this coset since otherwise $`h`$ would stabilize it. Cut the cycle at such a point and order the remaining positions in steps of $`h`$. Each translate of the progression is then a three-position interval. Their three starts are distinct. The first left endpoint and last right endpoint are unique sums. They expose the two ends of the progression and the two groups giving the earliest and latest starts. Only the middle group on each side can remain undetermined. At the sum of this last pair every other representation has *both* coordinates different, hence both groups already binary. Subtracting their products exposes the last pair.

Suppose neither triple is an arithmetic progression. In any such triple each nonzero difference $`h`$ with $`2h\ne0`$ occurs in at most one ordered pair. Indeed, two directed edges of step $`h`$ in a three-point set would meet and form a three-term progression. If the two triples have no common difference of order two, fix $`a\in A`$. Each of the other two translates $`a'+U`$ meets $`a+U`$ in at most one point by this difference count. At least one of the three sums in $`a+U`$ is unique, so every group of $`A`$ is exposed.

Finally, suppose that both triples contain a pair separated by the same element $`h`$ of order two. Let $`J=\{0,h\}`$, and translate the triples to $`J\cup\{a\}`$ and $`J\cup\{b\}`$ with $`a,b\notin J`$. Modulo $`J`$ the two label sets become $`\{0,\bar a\}`$ and $`\{0,\bar b\}`$. If the latter is not invariant under $`\bar a`$, the two-group argument exposes both groups of $`P`$ in this quotient. Each contains at most three of its four original terms, so the binary-product argument applies to the grouped polynomials. Otherwise translation by $`\bar a`$ swaps the two points of $`\{0,\bar b\}`$, giving $`\bar a=\bar b`$ of order two. In the original sumset, $`J`$ and $`a+J=b+J`$ are full cosets and $`a+b\in J`$. Their union is therefore the entire sumset, with nonzero period $`h`$, contrary to the hypothesis. This completes the lemma.

## Four labels on one side

Whenever $`a,a+h\in A`$ with $`h\ne0`$, the translate $`a+U`$ lies in $`T\cap(T-h)`$. Thus $`|U|\le4`$. We also have $`|A|\le4`$ from the number of terms. It remains to treat one set $`X`$ of size four and the other set $`Y`$ of size three or four.

For any $`h\ne0`$, there is at most one ordered pair $`y,y+h\in Y`$. Indeed each such pair places all four elements of $`X+y`$ inside $`T\cap(T-h)`$. Two different starts would give the same translate of $`X`$, hence a nonzero period of $`X`$ and of $`T`$. In particular two distinct translates of $`Y`$ meet in at most one point.

If the two difference sets $`X-X`$ and $`Y-Y`$ have only zero in common, all sums are unique. Otherwise choose $`x,x+h\in X`$ and $`y,y+h\in Y`$, $`h\ne0`$. Both $`X+y`$ and $`Y+x`$ lie in $`T\cap(T-h)`$, which has exactly the four elements of $`X+y`$. Thus $`Y+(x-y)\subset X`$. Translate $`Y`$ so that $`Y\subset X`$. The same argument now shows that, for every pair $`y_1,y_1+h\in Y`$ and every $`x_1,x_1+h\in X`$ with $`h\ne0`$,

```math
Y+(x_1-y_1)\subset X.
```

If $`x_1\ne y_1`$, this puts two translates of $`Y`$ in $`X`$ with union of size at least $`2|Y|-1\ge5`$. Hence every nonzero ordered difference of $`Y`$ has only its original occurrence in $`X`$. For $`y\in Y`$, a representation $`2y=x+y'`$ with $`y'\ne y`$ would repeat the difference $`y-y'=x-y`$ in the pairs $`(y',y)`$ and $`(y,x)`$ of $`X`$. Each $`2y`$ is therefore unique and all groups of $`Y`$ are exposed. This finishes the proof of the theorem.

## A complete progression in one layer

Suppose a nonempty layer is a complete progression. Translate it to have minimum zero and let its step be $`m`$. In any normalized factorization of its indicator both supports lie in this layer, so all exponents are multiples of $`m`$. Substituting $`z=x^m`$ gives $`1+z+\cdots+z^L`$. All roots lie on the unit circle. Each normalized nonnegative real factor $`P`$ is monic. Conjugation preserves its multiset of roots, and on this circle conjugation equals inversion. Thus the coefficients of $`P`$ are palindromic.

If the first fractional coefficient of $`P`$ were $`p_e`$, the lower cofactor coefficients would be integers by recursion. At degree $`e`$ the output is one. All other contributions besides $`p_e`$ and $`b_e`$ are nonnegative integers, so $`b_e=1-p_e\gt 0`$. At degree $`w=\deg P`$, the leading term already contributes one, while $`p_{w-e}b_e=p_e(1-p_e)\gt 0`$ gives an additional contribution. This contradiction proves fairness on the progression for any factor sizes. The theorem therefore gives four-point fairness on the whole output.

For example, in $`\mathbb{Z}/19\mathbb{Z}`$ take

```math
R=\{0,1,2,3,5,7,12,13,16\}.
```

Every nonzero shift meets $`R`$ in four points. Keep the full zero column $`\{0,19,\ldots,19L\}`$ and an arbitrary nonempty finite subset of nonnegative integers in each of the other eight residue classes in $`R`$. Every such output is four-point fair. When $`L\ge5`$, its zero column alone covers every residue class for each modulus from two through six. The table of all shift counts and a subfamily for which every nonconstant aperiodic labeling requires four intersections are proved in the companion paper. [The modulo 19 example](four-point-label-collisions.md) · [Previous size and residue bounds](four-point-output-residues.md)

The unrestricted four-point fairness question remains open. A further necessary condition tests the very same seven-site configuration on each nonempty layer. [The common progression step](four-point-required-span-difference.md)
