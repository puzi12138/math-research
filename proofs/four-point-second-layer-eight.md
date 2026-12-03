# The eighth endpoint in the second layer

**English** · [简体中文](four-point-second-layer-eight.zh-CN.md)

Let $`0\lt u,\ 8u\lt v,\ w=2v+8u`$. There is no factorization

```math
C(x)=(1+x^u+t x^v+x^w)B(x)
```

with $`0\lt t\lt 1`$, $`C`$ binary, $`B`$ a finite polynomial with nonnegative real coefficients and $`B(0)=1`$. In conjunction with the second-layer results for $`s\lt 1`$ and for $`j\le7`$, this establishes fairness for $`w=2v+ju,\ ju\lt v,\ 1\le j\le8`$, for all weights.

### Two vanishing moments

Write $`P=1+x^u+t x^v+x^w`$ and $`b_n=[x^n]B`$, setting $`b_n=0`$ outside the support. Every $`b_n`$ lies in $`[0,1]`$. The binary product and monicity make $`t`$ an algebraic integer, and coefficient recursion gives $`b_n\in\mathbb{Z}[t]`$. In fact $`[\mathbb{Q}(t):\mathbb{Q}]\ge3`$. If the field were totally real, the coefficients $`q_n`$ of $`Q=x^wP(1/x)B`$ would satisfy $`\sum q_n^2=\sum q_n`$, by autocorrelation and equality at 1. Each integer $`q`$ in this field has $`\operatorname{Tr}(q^2-q)\ge0`$, with equality only at $`q=0,1`$. Apply AM–GM to the squared conjugates of the nonzero algebraic integer $`2q-1`$. Equality forces all conjugates to have modulus one and, since they are real, $`q=0`$ or $`1`$. Therefore all $`q_n`$ would be binary. Yet $`b_v=1-t`$, since the binary input $`b_{v-u}`$ must vanish in the row at $`v`$, so $`q_w\ge1+t(1-t)\gt 1`$. This excludes degrees one and two.

Consider any nonnegative $`a`$ with $`b_a=1`$ and $`a+8u\lt v`$. Saturation at $`a+w`$ implies $`b_{a+w-v}=b_{a+w-u}=0`$. For each of these indices $`n`$ the polynomial

```math
f_n(T)=[x^n]\frac{C(x)}{1+x^u+T x^v+x^w}
```

in $`\mathbb{Z}[T]`$ vanishes at $`t`$. Its degrees are at most one and two, respectively. Both polynomials vanish identically. Write $`a=r+ku,\ 0\le r\lt u`$, and let $`J(X)=\sum_{l=0}^{k+8} b_{r+lu}X^l`$. All its coefficients are binary, since the indices are below $`v`$. The potential highest coefficients in the two identities are

```math
-[X^{k+8}]\frac{J(X)}{1+X}=0,\qquad
 [X^{k+7}]\frac{J(X)}{(1+X)^2}=0.
```

Here we used $`C=(1+x^u)B`$ at degrees below $`v`$. The first equality says $`J(-1)=0`$. Expanding the second and using the first gives $`J'(-1)=0`$. Thus $`(1+X)^2\mid J(X)`$.

Take $`a=0`$ and $`A_i=b_{iu}`$. The number of ones in $`J`$ is a positive multiple of four by evaluation at 1. Adjacent ones are impossible because $`b_n+b_{n-u}\le1`$. At most five ones fit, so there are four. The zeroth and first moments require two even positions $`0,e`$ and two odd positions $`h\lt k`$, with $`e=h+k`$. The spacing gives $`h\ge3,\ k\ge5`$, forcing $`\{0,3,5,8\}`$.

### Three layers

Set $`D_i=b_{v+iu}, E_i=b_{2v+iu}, F_i=b_{3v+iu}`$. The first layer up to index 8 is

```math
(D_0,\ldots,D_8)=(1-t,t,1-t,0,0,1-t,t,1-t,0).
```

Indeed $`D_i+D_{i-1}+tA_i`$ is binary and $`D_{-1}=0`$. The free digit $`D_4\in\{0,1\}`$ is zero since the fifth row receives $`tA_5\gt 0`$.

Saturation at $`w`$ gives $`E_7=E_8=0`$. The rows at $`2v+7u,2v+6u`$ give $`E_6=1-t+t^2`$ and $`E_5=t-2t^2`$. Consequently $`t\lt 1/2`$, since equality would give a rational noninteger. Backward recursion gives

```math
(E_0,\ldots,E_6)=
 \big(1-t+t^2,\ t-2t^2,\ 1-2t+3t^2,\ 2t-3t^2,\
 1-2t+3t^2,\ t-2t^2,\ 1-t+t^2\big).
```

All seven entries are strictly positive. When the incoming $`D_i`$ is zero, the already known positive $`E_i`$ still forces digit one.

For $`0\le i\le6`$, the row at $`3v+iu`$ receives $`tE_i\gt 0`$. Its unweighted input $`b_{v+(i-8)u}`$ is binary, so must vanish. The recurrence becomes $`F_i+F_{i-1}=1-tE_i`$. Alternating these seven equations gives

```math
F_6+F_{-1}=1-t(4-10t+15t^2)\lt 1-t .
```

The strict inequality follows from $`3-10t+15t^2\gt 0`$. The next row has $`E_7=b_{v-u}=0`$. In the subsequent row $`E_8=0,\ b_v=1-t`$, so $`F_7+F_8=t`$. If $`F_6\gt 0`$, its next row forces $`F_7=1-F_6\gt t`$, which is impossible. Therefore $`F_6=0`$.

### Algebraic integrality at the preceding row

The previous seven rows and the row at $`v`$ give $`b_{v-8u}=\cdots=b_{v-u}=0`$. Consider the low indices $`n\lt v`$ congruent to $`v`$ modulo $`u`$. If their coefficients do not all vanish, the last unit coefficient is at some $`a\le v-9u`$. The two vanishing moments at this $`a`$ show that the polynomial of the entire low residue class is divisible by $`(1+X)^2`$, since every subsequent low coefficient vanishes. This is also true for the empty class.

The polynomial $`f_{3v-u}(T)`$ has degree at most two. Its quadratic coefficient is

```math
[x^{v-u}]\frac{C(x)}{(1+x^u+x^w)^3}
 =[x^{v-u}]\frac{B(x)}{(1+x^u)^2}=0 .
```

In fact, in the relevant class the quotient of the low polynomial by $`(1+X)^2`$ is a polynomial ending strictly before $`v-u`$ in the original indices. Thus $`F_{-1}=c_0+c_1t`$ with $`c_0,c_1\in\mathbb{Z}`$. Since $`F_6=0`$, the alternating equation now reads

```math
15t^3-10t^2+(4+c_1)t+(c_0-1)=0 .
```

An algebraic integer of degree at least three satisfying this equation must have degree three. Its monic integral minimal polynomial would multiply by 15 to give the polynomial displayed, whereas 15 does not divide 10. This contradiction proves the assertion.

## Independent check by descent

The paired proof team also obtained a direct check of the final contradiction at $`j=8`$. Use $`D_i=b_{v+iu}`$, $`E_i=b_{2v+iu}`$ and $`F_i=b_{3v+iu}`$, with zero coefficients outside the finite support. The rows of the eighth-endpoint proof give $`E_{-1}=0`$, $`D_{-8}=\cdots=D_{-1}=0`$ and $`F_{-1}=1-4t+10t^2-15t^3`$. This last number is outside $`V=\mathbb{Q}+\mathbb{Q}t`$. Otherwise $`t`$ would have degree three, and the ratio of the quadratic coefficient to the cubic coefficient in its minimal polynomial would be $`-2/3`$, impossible for a monic minimal polynomial of an algebraic integer.

Suppose $`i\le-1`$, $`F_i\notin V`$, $`E_i`$ is binary and $`D_i,\ldots,D_{i-7}`$ vanish. Since $`F_i`$ is positive, the output at $`3v+iu`$ is one. The binary input $`D_{i-8}`$ must vanish. The row at $`2v+iu\lt w`$ then gives $`E_{i-1}\in\{0,1\}`$ because $`D_i=0`$ and $`E_i`$ is binary. The first row gives $`F_{i-1}=1-F_i-tE_i\notin V`$. The hypotheses thus hold at $`i-1`$. Iteration reaches $`3v+iu\lt 0`$, where $`F_i=0\in V`$. This verifies the eighth-endpoint contradiction by a second argument.

[Full theorem and the preceding cases](four-point-second-layer-fairness.md)
