# Reflection in binary convolutions

**English** · [简体中文](four-point-reflected-support.zh-CN.md) · [Totally real theorem](four-point-totally-real-reflection.md)

Let $`P,B\in\mathbb R[x]`$ be finite polynomials with nonnegative coefficients and constant terms $`1`$. Suppose $`C=PB`$ has coefficients in $`\{0,1\}`$. Let $`E=\mathop{\mathrm{supp}}\nolimits P`$, $`D=\mathop{\mathrm{supp}}\nolimits B`$, $`w=\deg P`$, and $`P^*(x)=x^wP(1/x)`$. The leading coefficients of both factors are $`1`$. Indeed, each coefficient is at most $`1`$ by comparison with $`C`$, and the two leading coefficients multiply to $`1`$.

## Difference and sum sets

**Theorem 1.** Every such factorization satisfies


```math
|E-D|\ge |E+D|.
```


Equality holds exactly when both factors are binary. This applies to any two finite supports.

Write $`Q=P^*B`$, $`m=C(1)`$, and $`q_n=[x^n]Q`$. Nonnegativity gives $`\mathop{\mathrm{supp}}\nolimits C=E+D`$ and $`\mathop{\mathrm{supp}}\nolimits Q=w-E+D`$, so their sizes are $`m`$ and $`|E-D|`$. On the unit circle, the real coefficients of $`P`$ imply $`|P^*(z)|=|P(z)|`$. Parseval therefore yields


```math
\sum_n q_n=Q(1)=C(1)=m,\qquad
 \sum_n q_n^2=\sum_n c_n^2=m.
```


It follows that


```math
|E-D|-|E+D|
   =\sum_{n\in \mathop{\mathrm{supp}}\nolimits Q}(q_n-1)^2.                 \tag{1}
```


This proves the inequality, and equality makes $`Q`$ binary.

If $`P`$ has a fractional coefficient, let $`e_0`$ be its first such exponent. The equations $`PB=C`$ in degrees below $`e_0`$ make the corresponding coefficients of $`B`$ integers by induction. Because $`c_{e_0}=1`$, one has


```math
b_{e_0}+\sum_{0\lt i\lt e_0}p_i b_{e_0-i}=1-p_{e_0}\in(0,1).
```


The integer sum must vanish. Thus $`b_{e_0}=1-p_{e_0}`$, and $`q_w\ge1+p_{e_0}(1-p_{e_0})>1`$. By reflecting both factors first, the same argument gives $`q_{\deg B}>1`$ from the last fractional coefficient of $`P`$. These degrees are distinct, since $`w=\deg B`$ would place two unit terms in $`c_w`$. Consequently binary $`C`$ and $`Q`$ force $`P`$ to be binary. The same coefficient recursion then makes $`B`$ binary. Conversely, if both factors are binary, the equality of the two sums of $`q_n`$ and $`q_n^2`$ implies that the nonnegative integer coefficients of $`Q`$ are binary. Equation (1) gives equality.

Theorem 1 includes symmetric factor supports. If $`E=w-E`$ or $`D=(\deg B)-D`$, the sum and difference sets have equal sizes. The arbitrary-support equality criterion extends the palindromic-support case of Hasanbegović's Theorem 3. The proof of that case also uses a saturated coefficient to rule out an earliest double fractional pair. [Hasanbegović, *Structural Results on the Unfair 0–1 Polynomial Conjecture*, §3](https://arxiv.org/html/2611.14596v1#S3)

A second form of the reflection identity is


```math
\sum_{n\notin E+D}q_n
   =\frac12\sum_n(q_n-c_n)^2.                                \tag{2}
```


Indeed, $`\sum_n c_nq_n=\sum_{n\in E+D}q_n`$ and the two coefficient vectors have the same squared norm. An unfair factorization therefore has some $`j\in D`$ and $`e\in E`$ with $`j+w-e\notin E+D`$. For a four-point $`E`$, this $`e`$ must be one of the two interior exponents.

This equal-energy identity also underlies the exclusion for arbitrary totally real coefficient fields. [Arithmetic argument](four-point-totally-real-reflection.md)

## Four-point multiplicity constraint

Let $`|E|=4`$, $`r_+(n)=\#\{(e,d)\in E\times D:e+d=n\}`$, and $`r_-(n)=\#\{(e,d)\in E\times D:e-d=n\}`$. Both have total $`4|D|`$. Their second factorial moments also agree, because ordered pairs with equal sums and ordered pairs with equal differences are in bijection by exchanging their two $`D`$-coordinates. Inclusion-exclusion yields the exact excess


```math
\begin{aligned}
 |E-D|-|E+D|
 &=\sum_n\left(\binom{r_-(n)}3-\binom{r_-(n)}4\right)
 \\ &\quad-\sum_n\left(\binom{r_+(n)}3-\binom{r_+(n)}4\right).
\end{aligned}
```


It must be strictly positive in any unfair example. Another form of the same excess is


```math
2(|E-D|-|E+D|)
 =\#\{n:r_+(n)\in\{2,3\}\}-\#\{n:r_-(n)\in\{2,3\}\}.
```


Indeed $`f(r)=r(5-r)/4`$ vanishes at $`r=0`$, equals $`1`$ at $`r=1,4`$, and equals $`3/2`$ at $`r=2,3`$. Equality of the first two moments implies $`\sum_n f(r_-(n))=\sum_n f(r_+(n))`$. It also gives $`|E-D|-|E+D|\le |D|-1`$ because $`1\le f(r)\le1+r/4`$ for $`1\le r\le4`$, and the second inequality is strict at the sum-set extrema, where $`r=1`$.

## Asymmetric examples excluded by cardinality

For any integer $`N\ge1`$, set


```math
E=\{0,3,5,12\},\qquad D_N=\{0,2,5\}+9\{0,1,\ldots,N-1\}.
```


Both supports are asymmetric. In particular, reflection of $`D_N`$ around its endpoints replaces the residue class $`2`$ by $`3`$ modulo $`9`$. The translates $`E+d`$ for $`d\in D_N`$ form a connected intersection graph, because differences $`2,3,9`$ all occur in $`E-E`$. To count the two sets, write the elements of $`\{0,2,5\}\pm E`$ as $`r+9k`$ with $`0\le r<9`$. On the sum side, residues $`0,1,2,7`$ have one quotient each, and $`3,5,8`$ have two consecutive quotients each. On the difference side, residues $`0,4,5`$ have one quotient each, and $`2,6,8`$ have two consecutive quotients each. Adding $`9\{0,\ldots,N-1\}`$ makes a residue with one quotient contribute $`N`$ positions and a residue with two consecutive quotients contribute $`N+1`$. Hence


```math
|E+D_N|=7N+3,\qquad |E-D_N|=6N+3.
```


Theorem 1 excludes a binary convolution for these prescribed pairs of supports at every $`N`$.
