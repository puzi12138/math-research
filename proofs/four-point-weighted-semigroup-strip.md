# A positivity bound for four-point convolution on two arithmetic progressions

[简体中文](four-point-weighted-semigroup-strip.zh-CN.md)

Let $`0\lt u\lt v\lt w`$ be integers, $`0\lt s\lt 1`$, $`0\lt t\le1`$, and suppose

```math
P=1+s x^u+t x^v+x^w,\qquad PB=C,\qquad
B=\sum_n b_nx^n,\quad b_n\ge0,\quad b_0=1,\quad c_n=[x^n]C\in\{0,1\}.
```

The polynomials are finite. Extend their coefficients by zero outside their supports. Nonnegativity gives $`0\le b_n\le1`$.

**Theorem.** Pick an integer $`0\le a\lt v`$ with $`b_a=1`$. The choice $`a=0`$ always qualifies. Suppose that

```math
w=a+i v+j u,\qquad i,j\ \text{positive integers}.
```

Either of the following width conditions suffices.

* $`a+ju\lt v`$, for every $`0\lt t\le1`$.
* $`a+ju\lt 2v`$, when $`t\gt 1-s(1-s)`$. An alternative sufficient condition for this width is $`t\gt (1+s^{J+1})/(1+s)`$, where $`J=\lceil(v-a)/u\rceil`$.

Put

```math
K=\max\left\{\frac{(1+s)^2}{s},\frac{1+s}{1-s}\right\},
\qquad r=\frac{1+s}{2}.
```

Then $`K^i r^j\ge1`$ is necessary for the factorization. In the whole range $`0\lt s\le1/2`$, the simpler condition $`j\ge\lceil7i/2\rceil`$ precludes the factorization. Neither conclusion depends on the degree or the number of terms of $`B`$. The exponents need not be coprime.

## The progression starting at a unit coefficient

Write $`p_0=1`$, $`p_k=1-s p_{k-1}`$. These numbers lie in $`[1-s,1]`$. We claim $`b_{a+ku}=p_k`$ for $`0\le k\le j`$. Under the first width condition, the only contribution apart from the current entry is the positive $`s p_{k-1}`$, so the output digit must be one.

For the wider condition, prove at the same time that $`b_{a+ku-e}=0`$ for $`e=v,w`$. Both vanish at $`k=0`$ since $`a\lt v`$. At step $`k`$, each index $`a+ku-e`$ lies below $`v`$, and its predecessor at distance $`u`$ vanished at step $`k-1`$. Thus each of these entries is binary. At degree $`a+ku`$, the contribution $`s p_{k-1}\gt 0`$ precludes a unit in the $`w`$ term. A unit in the $`v`$ term is impossible if $`t+s p_{k-1}\gt 1`$, which follows from $`t\gt 1-s(1-s)`$. For the alternative test such a unit is possible only at $`k\ge J`$, and then

```math
p_{k-1}=\frac{1-(-s)^k}{1+s}\ge\frac{1-s^J}{1+s}.
```

The alternative lower bound on $`t`$ gives the same strict inequality. The two entries vanish and $`b_{a+ku}=p_k`$, as claimed.

## Positivity below the fourth exponent

Set $`d_{h,k}=b_{a+h v+k u}`$ for $`0\le h\lt i`$, $`0\le k\le j`$. Every index in this rectangle is less than $`w`$. Define $`L_{-1}=0`$ and $`(1+s)L_h=1-t L_{h-1}`$. Then

```math
L_h=\frac{1-(-t/(1+s))^{h+1}}{1+s+t},\qquad
1\ge L_h\ge L_1=\frac{1+s-t}{(1+s)^2}\ge\frac{s}{(1+s)^2}.
```

The odd-indexed values increase from $`L_1`$, and each even-indexed value exceeds their common limit.

More generally, take $`K\ge1`$, $`0\lt r\lt 1`$ satisfying

```math
K L_h\ge1\quad(h\ge0),\qquad t/K+s/r\le1,\qquad r\ge s .
```

Throughout the rectangle we have

**Equation (1)**

```math
|d_{h,k}-L_h|\le K^h r^k.
```

On $`h=0`$ the left side is $`s^k|1-L_0|`$ by the first progression. On $`k=0`$ both $`d_{h,0}`$ and $`L_h`$ lie in $`[0,1]`$. Proceed by induction on $`h+k`$. If $`d_{h-1,k}\gt 0`$, it contributes positively to the current output digit, which must be one. Subtracting the equation for $`L_h`$ from the coefficient equation bounds the new error by $`tK^{h-1}r^k+sK^h r^{k-1}\le K^h r^k`$. If $`d_{h-1,k}=0`$, induction gives $`K^{h-1}r^k\ge L_{h-1}`$, so $`K^h r^k\ge1`$ and (1) holds as well. This induction only uses coefficient equations at the indicated exponents and allows different grid points to name the same exponent.

The theorem's choice satisfies the three conditions since $`1/K\le(1-s)/(1+s)`$. At degree $`w`$, the contribution $`b_0=1`$ forces $`b_{w-v}=0`$. This coefficient is $`d_{i-1,j}`$, so (1) gives $`K^{i-1}r^j\ge L_{i-1}\ge1/K`$.

For $`0\lt s\le1/2`$, take $`K=9/(4s)`$ and $`r=9s/7`$. The lower bound on $`L_h`$ and $`4s/9+7/9\le1`$ verify the same conditions. When $`j\ge\lceil7i/2\rceil`$, we have $`j\gt i`$ and

```math
K^i r^j\le (9/2)^i(9/14)^j\lt 1,
```

because $`9^9\lt 4\cdot14^7`$. This proves the uniform exclusion.

## A simultaneous bound on both weights

**Theorem.** Under either width condition above, every exact realization with $`0\lt s\lt 1,\ 0\lt t\le1`$ satisfies

**Equation (2)**

```math
(1-s)j\lt 8i,\qquad tj\lt 192i.
```

In particular, on any sequence of such supports with $`j/i\to\infty`$, exact realizations would require $`(s,t)\to(1,0)`$. The weights may vary along the sequence. For fixed $`t\ge\delta\gt 0`$, the second inequality excludes the entire range $`j/i\ge192/\delta`$ simultaneously in $`s`$.

**Proof.** Write $`\eta=1-s`$ and $`\theta=j/i`$. If $`\theta\lt 7/2`$, both bounds hold immediately. Otherwise the first theorem gives $`s\gt 1/2`$ and $`j\ge4`$. For $`1\le m\le j-1`$ we have $`a+v+mu\lt w`$ even if $`i=1`$. The positive bottom input $`d_{0,m}`$ forces the output there to be one. Subtract the equations for $`L_1,L_0`$ and use $`d_{0,m}-L_0=(-s)^m s/(1+s)`$. Solving the first-row recurrence gives

```math
d_{1,m}=L_1+(-s)^m\left(d_{1,0}-L_1-\frac{tm s}{1+s}\right).
```

For every even such $`m`$, nonnegativity and $`0\le L_1,d_{1,0}\le1`$ imply

```math
\frac{tm s^{m+1}}{1+s}\le(1-s^m)L_1+s^m d_{1,0}\le1.
```

Put $`b=\min(j-1,1/(2\eta))`$. If $`b\ge4`$, choose the largest even integer $`m\le b`$. Then $`m\ge b/2`$, $`s^m=(1-\eta)^m\ge1-m\eta\ge1/2`$, and $`s/(1+s)\ge1/3`$. Therefore $`t\le6/m\le12/b`$. If $`b\lt 4`$ then $`t\le1\lt 12/b`$. Hence in both cases

**Equation (3)**

```math
t\le\max\{12/(j-1),24\eta\}.
```

If $`\eta\lt 1/(j-1)`$, then $`\eta\theta\le4/3`$ and $`t\theta\le32`$ since $`\theta\le j`$ and $`j\ge4`$. Otherwise (3) gives $`t\le24\eta`$. In (1) we can now take the absolute constant $`K=48`$ and $`r=1-\eta/2`$. Indeed $`L_h\ge s/(1+s)^2\ge2/9`$ and

```math
t/48\le\eta/2\le1-s/r .
```

The necessary endpoint inequality becomes $`1\le48r^\theta\le48e^{-\eta\theta/2}`$. Thus $`\eta\theta\le2\log48\lt 8`$ and $`t\theta\le24\eta\theta\lt 192`$. This proves (2).

For instance, take $`u=n,\ v=n^3+1,\ i=n,\ j=n^2,\ w=n^4+n^3+n`$ for $`n\ge2`$. Then $`ju\lt v`$, $`\gcd(u,v)=1`$ and $`\theta=n`$. Both $`v/u`$ and $`w/v`$ tend to infinity. Any exact realization would require $`1-s\lt 8/n`$ and $`t\lt 192/n`$. No fixed admissible pair $`0\lt s\lt 1,\ 0\lt t\le1`$ can occur along an unbounded subsequence.

**Example.** For each integer $`n\ge2`$ take $`u=n`$, $`v=15n+1`$, $`w=74n+4=4v+14u`$. The first width condition holds with $`a=0`$ and $`14=7\cdot4/2`$. These primitive supports have different reduced ratios $`u:v`$. Every $`0\lt s\le1/2`$ and $`0\lt t\le1`$ is excluded. For a pair with both weights fractional, choose the real root $`s`$ of $`X^5+2X-1`$ and $`t=2s-s^2`$. Monotonicity and endpoint signs give $`2/5\lt s\lt 1/2`$, so $`0\lt t\lt 1`$ and $`s+t\gt 1`$. The field has nonreal embeddings. Indeed the quintic modulo two is $`(X+1)(X^4+X^3+X^2+X+1)`$ with irreducible quartic, since two has order four modulo five. A rational factorization would require a rational root, and neither $`1`$ nor $`-1`$ is a root.
