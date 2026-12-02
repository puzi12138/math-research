# Size and residue classes of an unfair four-point convolution

**English** · [简体中文](four-point-output-residues.zh-CN.md)

Let $`X,Y`$ be independent, finitely supported integer-valued random variables. Suppose $`X`$ takes exactly four values and $`X+Y`$ is uniform on its support. Call the convolution **unfair** if either variable fails to be uniform on its own support. Translate the two minima to zero and write $`E=\{0,u,v,w\}`$ for the support of $`X`$, with $`0\lt u\lt v\lt w`$, and $`D`$ for the support of $`Y`$.

**Theorem 1.** In every unfair convolution the output support satisfies

```math
|E+D|\ge |D|+6\ge14.
```

**Theorem 2.** For $`m\ge2`$ with $`\gcd(u,v,w,m)=1`$, let $`S_m`$ be the image of $`E+D`$ in $`G=\mathbb Z/m\mathbb Z`$, and let $`H=\{h\in G:S_m+h=S_m\}`$. Every unfair convolution satisfies

```math
S_m=G\quad\text{or}\quad |S_m|\ge 6|H|.
```

In particular, when $`\gcd(u,v,w)=1`$, the output occupies **every residue class modulo each of 2, 3, 4, 5 and 6**. The multiplicities of these classes can differ. Both theorems allow equal or unequal inner weights and arbitrary finite cofactor span. General four-point fairness remains open.

## Normalization

Divide each probability generating polynomial by its constant term. The least sum has a unique representation, so the product $`C=PB`$ has all coefficients in $`\{0,1\}`$. Such polynomials will be called binary. Each coefficient of either normalized factor is at most one because the other has constant term one. The two leading coefficients multiply to one and hence both equal one. Thus

```math
P=1+s x^u+t x^v+x^w,\qquad 0\lt s,t\le1,\qquad B=\sum_{j\in D} b_jx^j.
```

The positivity of the coefficients on their supports gives $`\mathrm{supp}(C)=E+D`$. Whenever one normalized factor is binary, division from its constant term makes the other factor integral, hence binary since its coefficients lie in $`[0,1]`$. In an unfair convolution at least one of $`s,t`$ is therefore strictly less than one.

## Proof of Theorem 1

First assume $`\gcd(u,v,w)=1`$. Set $`r=|D|`$ and $`n=\max D`$. The cofactor bounds give $`r\ge8`$ and $`n\gt w`$. At degree $`w`$, the contribution from $`x^wB(0)`$ already equals one. Thus $`w-u,w-v,w`$ are three distinct missing sites of $`D`$ in $`[0,n]`$, giving $`n\ge r+2`$. [Proof of the cofactor size and span bounds](four-point-cofactor-bounds.md)

Project modulo $`n`$ and write bars for the images. Let $`S=\bar E+\bar D`$. Since $`w\lt n`$, the four elements of $`E`$ are distinct modulo $`n`$. The only identified pair in $`D`$ is $`0,n`$, so $`|\bar D|=r-1`$. For each $`e\in E`$, both integers $`e,e+n`$ lie in $`E+D`$. These four distinct residues therefore contribute at least one extra lift each, and $`|E+D|\ge |S|+4`$.

It remains to prove $`|S|\ge r+2`$. If $`S`$ fills the group, this follows from $`n\ge r+2`$. Otherwise its translation stabilizer $`T`$ is proper. Kneser's addition theorem gives

```math
|S|\ge |\bar E+T|+|\bar D+T|-|T|.
```

For trivial $`T`$ this is at least $`4+(r-1)-1=r+2`$. For nontrivial $`T`$, let $`p`$ count its cosets met by $`\bar E`$. Since $`0\in\bar E`$ and $`\bar E`$ generates the group, $`p\ge2`$. The lower bound becomes $`r-1+(p-1)|T|`$. The sole case in which this falls below $`r+2`$ is $`p=|T|=2`$. [DeVos, proof of Kneser's addition theorem](https://arxiv.org/abs/1303.3539)

In that case $`\bar E`$ fills two cosets of the subgroup of order two. Its representatives in $`[0,n)`$ give $`E=\{0,a,n/2,a+n/2\}`$ with $`0\lt a\lt n/2`$. Thus $`w=u+v`$, and the unit contribution at degree $`w`$ forces $`b_u=b_v=0`$. Let $`e`$ be the first exponent at which $`P`$ has a fractional coefficient $`p_e`$. Division in lower degrees gives integral $`b_j`$ for $`j\lt e`$. The output coefficient at $`e`$ is one and equals $`p_e+b_e`$ plus a nonnegative integer. Hence $`b_e=1-p_e\gt 0`$, contradicting $`e\in\{u,v\}`$. This proves the bound for primitive $`E`$.

For general $`g=\gcd(u,v,w)`$, split $`D`$ into its occupied classes modulo $`g`$. In each class translate the least cofactor exponent to zero and divide all exponent differences by $`g`$. As $`E\subseteq g\mathbb Z`$, distinct classes give disjoint output classes. The least coefficient of each cofactor piece is one, since it is the sole contribution at its least output. Each piece therefore gives a normalized binary product with the same fractional inner weight and primitive support $`E/g`$. The primitive estimate applies to each piece. Summing gives at least $`|D|+6`$ outputs, and each nonempty piece already has at least eight cofactor sites.

**Repeated-cell consequence.** Let $`F`$ be binary with constant term one, let $`m\gt \deg F`$ and let $`\ell\ge1`$. If an unfair four-point factor divides $`F\sum_{j=0}^{\ell-1}x^{jm}`$ with a finite nonnegative cofactor, the same factor occurs in $`F`$ with a finite nonnegative cofactor. Theorem 1 then gives $`F(1)\ge14`$. Thus cells with at most thirteen occupied sites exclude an unfair decomposition in which one factor has **exactly four** support points. The same implication applies under the isolated-run hypothesis of the repetition theorem. [Exact repetition and isolated runs](four-point-exact-repetition.md)

## A uniquely represented residue

For the rest of the proof work modulo $`m`$. Write $`A=E\bmod m`$, $`L=D\bmod m`$. For $`i,j\in\{0,\ldots,m-1\}`$ let $`P_i(y)`$ and $`B_j(y)`$ collect the coefficients in the respective classes, so that the corresponding parts of the two factors are $`x^iP_i(x^m)`$ and $`x^jB_j(x^m)`$. If an output class has just one representation $`i+j`$ in $`A+L`$, its coefficient polynomial is $`P_i(y)B_j(y)`$ times the monomial recording the carry. This product is nonzero and binary. Each factor has first and last positive coefficients one, because they lie in $`(0,1]`$ and the corresponding products are one.

Primitivity modulo $`m`$ gives $`|A|\ge2`$, so $`P_i`$ has at most three terms. For one or two terms, the endpoint condition makes $`P_i`$ binary. Division after shifting the least powers to zero then makes $`B_j`$ binary. For three terms the trinomial theorem gives the same conclusion for both factors. Thus any uniquely represented output class proves that **both** input pieces at that class are binary. [Baravelli, *The Unfair 0–1 Polynomial Conjecture for Trinomial Factors*, v2](https://hexagonmath.org/2611.00674v2)

In particular, if $`|A|=2`$, write $`A=\{0,h\}`$. The generation hypothesis makes $`h`$ a generator. If $`L`$ is proper and nonempty, some $`j\in L`$ has $`j-h\notin L`$, and some $`k\in L`$ has $`k+h\notin L`$. The output classes $`j`$ and $`h+k`$ expose $`P_0`$ and $`P_h`$, respectively. All of $`P`$ is then binary, which forces fairness. We will use this implication even when $`A+L`$ fills the group.

## Proof of Theorem 2

First suppose that $`S_m=A+L`$ is proper, has trivial stabilizer and contains at most five elements. Kneser's theorem gives $`|A|+|L|\le |S_m|+1\le6`$. Since $`0\in A`$, $`L\subseteq S_m`$ is proper, so the two-class argument covers $`|A|=2`$. For $`|L|=1`$, every output class is uniquely represented, so the sole cofactor piece is binary. For $`|L|=2`$, its two translates of $`A`$ must be distinct, since otherwise their nonzero translation difference stabilizes their union. Each translate has a point outside the other. Both pieces of $`B`$ are therefore binary. In each case the whole factorization is fair.

The only remaining cardinalities are $`|A|=|L|=3`$ and $`|A+L|=5`$.

**A triple is an arithmetic progression.** If either triple consists of three consecutive points with step $`h`$, then $`A+L`$ is the union of three length-three intervals along translates of the $`h`$-cycle. Two different cycles would contribute at least six points. The occupied cycle has a gap, since a full cycle is stabilized by $`h`$. Cut at that gap and order the three interval starts. With successive positive gaps $`d_1,d_2`$, the union has $`3+\min(3,d_1)+\min(3,d_2)=5`$ points. Hence $`d_1=d_2=1`$ in units of $`h`$. Both triples are progressions of this step, and the five successive output classes are distinct.

Label the three pieces of each factor $`0,1,2`$ in progression order, retaining their original residue powers when multiplying. The two end classes expose $`P_0,B_0`$ and $`P_2,B_2`$. In the middle class, subtract the contributions from $`P_0B_2`$ and $`P_2B_0`$ with their carry shifts. They are nonnegative integer polynomials. What remains is the nonnegative product $`P_1B_1`$ with its shift, so each of its coefficients is also zero or one. Since the four terms of $`P`$ occupy three classes, $`P_1`$ has at most two terms. Its endpoints and division again make both factors binary.

**Neither triple is an arithmetic progression.** The three unordered pairs in either triple have distinct differences up to sign. Indeed, two such pairs share a point, and equal differences up to sign would make that point the midpoint of a progression of three distinct residues. Put $`r_A(h)=|A\cap(A+h)|`$ and define $`r_L(h)`$ likewise. For $`h\ne0`$, each count is at most one except possibly at the unique nonzero element of order two, when it exists. Also $`|A-A|\ge6`$, from zero and three distinct sign-pairs of which at most one is a singleton.

An output with three representations would give $`L=z-A`$ for that output $`z`$ and hence $`|A+L|=|A-A|\ge6`$. Therefore the nine ordered input pairs give four outputs with two representations and one with a single representation. Counting ordered pairs of distinct representations of the same output gives

```math
8=\sum_{h\ne0}r_A(h)r_L(h),
\qquad \sum_{h\ne0}r_A(h)=\sum_{h\ne0}r_L(h)=6.
```

If either triple lacked an order-two difference, its counts would all be at most one and the first sum could not exceed six. Each triple thus contains a full coset of the subgroup of order two together with one element in a different coset. Modulo $`m/2`$, each factor occupies exactly two classes. This quotient has order at least three, since the original five-element sumset was proper. The image of $`E`$ still generates the quotient, while the cofactor misses a class. Applying the two-class argument to the original polynomial factorization modulo $`m/2`$ forces fairness. This completes the proof for a proper sumset with trivial stabilizer and at most five residues.

Finally, if $`S_m`$ is proper and has stabilizer $`H`$, its image in $`G/H`$ has trivial stabilizer and cardinality $`|S_m|/|H|`$. This quotient is exactly reduction modulo $`m/|H|\ge2`$, where the images of $`u,v,w`$ still generate. A quotient support of size at most five forces fairness by the preceding proof. An unfair product therefore satisfies $`|S_m|\ge6|H|`$ whenever $`S_m`$ is proper. For $`2\le m\le6`$ every proper set has at most five elements, proving the stated full coverage.
