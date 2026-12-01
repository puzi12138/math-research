**English** · [简体中文](lambert-estimate.zh-CN.md) · [Leading constant](leading-constant.md)

# A Lambert W estimate for the frequency of 321

For $`n\ge0`$, let $`\mathcal A_n`$ be the permutations of $`[n]`$ that consecutively avoid $`123`$, $`132`$ and $`312`$, with $`\mathcal A_0`$ containing the empty permutation. For $`n\ge3`$, choose $`\pi`$ uniformly from $`\mathcal A_n`$, then choose one of its $`n-2`$ consecutive windows of length three uniformly. Denote the probability of a $`321`$ window by $`p_n(321)`$. Let $`S`$ be the number of singleton maximal increasing runs of $`\pi`$. All logarithms are natural.

The principal real branch $`W`$ is defined by $`W(x)e^{W(x)}=x`$ for $`x\ge0`$. The estimate below refines the leading-constant theorem in the [accompanying proof](leading-constant.md).

**Theorem.** As $`n\to\infty`$ through all positive integers,

```math
\mathbb E S=\frac{n}{W(2n)}+O\bigl(\sqrt{n\log n}\bigr),
\qquad
p_n(321)=\frac1{W(2n)}+O\!\left(\sqrt{\frac{\log n}{n}}\right).
```
**(1)**

In particular, $`W(2n)\sim\log n`$, so $`(\log n)p_n(321)\to1`$.

## 1. A recurrence weighted by singletons

Every maximal increasing run is a singleton $`U`$ or a pair $`P`$, since $`123`$ is forbidden. Let $`b_{s,k}`$ count the avoiders with $`s`$ singleton runs and $`k`$ pair runs. The pure pair sequence has exactly one filling, including the empty sequence, so $`b_{0,k}=1`$.

To count $`b_{s,k}`$ for $`s\ge1`$, let $`i`$ be the number of pairs after the last singleton and let the prefix before that singleton have length $`m=s-1+2(k-i)`$. Run beginnings strictly decrease. Pair endings in a consecutive string of pairs strictly increase, and the first such ending after a singleton exceeds that singleton. Consequently the beginnings in the final string $`UP^i`$ are the smallest $`i+1`$ values, placed in decreasing order. Choose the $`i`$ pair endings from the remaining $`m+i`$ values and place them in increasing order. The remaining values fill any standardised avoiding prefix. The boundary windows are allowed, and this construction is reversible. Thus

```math
b_{s,k}=\sum_{i=0}^k
\binom{s-1+2(k-i)+i}{i}\,b_{s-1,k-i}.
```
**(2)**

This is the singleton-refined version of the deletion recurrence for this avoidance class. Let

```math
Z_n(t)=\sum_{\pi\in\mathcal A_n}e^{tS(\pi)},\qquad Z_0(t)=1.
```

Summing (2) over $`s+2k=n`$ gives, for $`n\ge1`$,

```math
Z_n(t)=\mathbf1_{\{2\mid n\}}+
e^t\sum_{i=0}^{\lfloor(n-1)/2\rfloor}
\binom{n-i-1}{i}Z_{n-2i-1}(t).
```
**(3)**

The indicator accounts for the unique all-pair avoider at even length. The recurrence for the class is also recorded in [Kitaev's enumeration](https://spider-v.science.strath.ac.uk/sergey.kitaev/Papers/multi_avoid.pdf).

## 2. Comparison weights

For $`|t|\le1`$ and $`x>0`$, define

```math
q(x)=\tfrac12 W(2xe^{-2t}),\qquad
r(x)=e^{t+q(x)},\qquad
q_j=q(j),\quad r_j=r(j),\quad
f_n=\prod_{j=1}^n r_j,\quad f_0=1.
```

Then $`q(x)=x/r(x)^2`$ and $`e^t/r(x)=e^{-q(x)}`$. Differentiation gives

```math
0<\frac{d}{dx}\log r(x)
=\frac{q(x)}{x(1+2q(x))}\le\frac1{2x}.
```
**(4)**

All estimates below are uniform for $`|t|\le1`$. For large $`n`$, $`q_n\le\log n`$. Since $`r_j=\sqrt{j/q_j}`$, we also have $`1/f_n=O(n^{-A})`$ for every fixed $`A>0`$, uniformly in $`t`$.

Put $`d=2i+1`$ and normalise the $`i`$th term of (3) by

```math
w_{n,i}=e^t\binom{n-i-1}{i}\frac{f_{n-d}}{f_n}.
```

For $`i\le20\log n`$, the numerator factors of the binomial coefficient and (4) yield

```math
w_{n,i}
=e^{-q_n}\frac{q_n^i}{i!}
\left(1+O\!\left(\frac{(i+1)^2}{n}\right)\right).
```
**(5)**

Indeed, the binomial numerator differs from $`n^i`$ by a factor with logarithm $`O((i+1)^2/n)`$, and $`r_n^d f_{n-d}/f_n`$ has logarithm of the same order. The Poisson weights in (5) have $`(i+1)^2`$ moment $`q_n^2+3q_n+1`$.

For the remaining terms we use (4) over the entire product. If $`d\le n`$, then

```math
r_n^d\frac{f_{n-d}}{f_n}
\le\sqrt{\frac{n^d}{n(n-1)\cdots(n-d+1)}}
\le e^{d/2}.
```
**(6)**

The last inequality follows because the geometric mean of the largest $`d`$ integers in $`1,\ldots,n`$ is at least $`(n!)^{1/n}\ge n/e`$. Together with $`\binom{n-i-1}{i}\le n^i/i!`$, this gives

```math
w_{n,i}\le e^{1/2-q_n}\frac{(e q_n)^i}{i!}.
```
**(7)**

For $`i>20\log n`$, $`q_n\le\log n`$ and $`i!\ge(i/e)^i`$ give a summable geometric tail of size $`O(n^{-2})`$. The omitted Poisson tail is also $`O(n^{-2})`$. Including the even-length terminal term, (5)–(7) imply

```math
\sum_{i=0}^{\lfloor(n-1)/2\rfloor}w_{n,i}
+\frac{\mathbf1_{\{2\mid n\}}}{f_n}
=1+O\!\left(\frac{\log^2 n}{n}\right).
```
**(8)**

## 3. A uniform logarithmic comparison

Set $`G_j(t)=Z_j(t)/f_j`$ and $`T_n(t)=\log f_n`$. The normalised recurrence expresses $`G_n`$ as a nonnegative weighted sum of earlier $`G_j`$ values, with the even terminal branch having value $`G_0=1`$. By (8), its weights sum to $`1+O(\log^2n/n)`$.

Choose $`n_0`$ so that $`\delta_j=C\log^2j/j<1/2`$ for $`j>n_0`$, with $`C`$ large enough for (8). Continuity and positivity provide constants $`0<m\le1\le M`$ with $`m\le G_j(t)\le M`$ for $`0\le j\le n_0`$ and $`|t|\le1`$. Induction gives

```math
m\prod_{j=n_0+1}^n(1-\delta_j)
\le G_n(t)\le
M\prod_{j=n_0+1}^n(1+\delta_j).
```

Since $`\sum_{j\le n}\log^2j/j=O(\log^3n)`$,

```math
\sup_{|t|\le1}\bigl|\log Z_n(t)-T_n(t)\bigr|
=O(\log^3n).
```
**(9)**

## 4. Extracting the expectation

Let $`v_j(t)=W(2je^{-2t})`$. Direct differentiation yields

```math
\frac{\partial}{\partial t}\log r_j(t)=\frac1{1+v_j(t)},
\qquad
\frac{\partial^2}{\partial t^2}\log r_j(t)
=\frac{2v_j(t)}{(1+v_j(t))^3}.
```

For $`j\le\sqrt n`$, the second derivatives sum to $`O(\sqrt n)`$. For $`j>\sqrt n`$, $`v_j(t)\ge c\log n`$ uniformly in $`|t|\le1`$, so

```math
\sup_{|t|\le1}|T_n''(t)|=O\!\left(\frac n{\log^2n}\right).
```
**(10)**

The function $`\log Z_n(t)`$ is convex and its derivative at $`0`$ is $`\mathbb E S`$. Bracketing that derivative by the difference quotients at $`\pm h`$ and applying (9)–(10) gives

```math
\left|\mathbb E S-T_n'(0)\right|
=O\!\left(\frac{\log^3n}{h}+\frac{hn}{\log^2n}\right).
```

Taking $`h=\sqrt{\log^5n/n}`$ makes the error $`O(\sqrt{n\log n})`$. The function $`x\mapsto(1+W(2x))^{-1}`$ is bounded and decreasing, so its sum over $`1\le j\le n`$ differs from its integral over $`[0,n]`$ by $`O(1)`$. As

```math
\frac{d}{dx}\left(\frac{x}{W(2x)}\right)
=\frac1{1+W(2x)},\qquad
\lim_{x\downarrow0}\frac{x}{W(2x)}=\frac12,
```

we obtain

```math
T_n'(0)=\sum_{j=1}^n\frac1{1+W(2j)}
=\frac{n}{W(2n)}+O(1).
```

This proves the first assertion of (1). A $`321`$ window has its middle entry at an internal singleton run, and each such singleton gives one $`321`$ window. Therefore $`S-2\le N_{321}\le S`$ for every avoider. Dividing by the actual number $`n-2`$ of windows proves the second assertion.

Finally, $`W(2n)+\log W(2n)=\log(2n)`$ implies $`W(2n)/\log n\to1`$, proving the stated limit. The difference-quotient argument uses the uniform bound (9) and does not differentiate its error term.
