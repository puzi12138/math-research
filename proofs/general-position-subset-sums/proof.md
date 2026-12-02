# Subset sums of vectors in three-dimensional general position

**English** · [简体中文](proof.zh-CN.md)

For a finite set $`A`$ in an abelian group, write

```math
\mathrm{FS}(A)=\left\{\sum_{a\in I}a:I\subseteq A\right\},
\qquad
\Sigma_j(A)=\left\{\sum_{a\in I}a:I\subseteq A,\ |I|=j\right\}.
```

Both sets count distinct sums. The empty sum is included in $`\mathrm{FS}(A)`$.

**Theorem.** There is an absolute constant $`c>0`$ such that, for every $`n\ge3`$ and every $`n`$-element set $`A\subset\mathbb R^3`$ whose every three distinct elements are linearly independent,

```math
|\mathrm{FS}(A)|\ge c n^5.
```

An explicit construction below gives $`|\mathrm{FS}(A)|=O(n^5)`$. Let $`f_3(n,2)`$ be the minimum of $`|\mathrm{FS}(A)|`$ over $`n`$-element subsets of $`\mathbb R^3`$ with at most two elements in each proper linear subspace. For $`n\ge3`$ this condition is equivalent to the hypothesis of the theorem. Hence $`f_3(n,2)=\Theta(n^5)`$, establishing Conjecture 5.1 of Carpenter, Defant and Kravitz. Their Theorem 1.3 gives an $`\Omega(n^4)`$ lower bound, and Section 5.3 records an $`O(n^5)`$ construction. [Carpenter–Defant–Kravitz, *Sets with few subset sums*, Theorem 1.3 and Section 5.3](https://arxiv.org/html/2605.05498v2#S5.SS3)

The proof uses a long-range inverse theorem for ordinary iterated sumsets. For a finite set $`X`$, we write

```math
kX=\{x_1+\cdots+x_k:x_1,\ldots,x_k\in X\}.
```

The same element of $`X`$ may be used more than once in $`kX`$. In contrast, every element is used at most once in a subset sum.

## 1. Covering a lattice box by planes

**Lemma 1.** Let $`1\le L_1\le L_2\le L_3`$ be integers and put $`V=L_1L_2L_3`$. The lattice points in $`\prod_{i=1}^3[-L_i,L_i]`$ can be covered by at most $`729\sqrt V`$ planes through the origin.

**Proof.** Set $`D=\sqrt V`$. If $`L_3\ge L_1L_2`$, then for each nonzero integer pair $`(a,b)\in[-L_1,L_1]\times[-L_2,L_2]`$ take the plane $`bx_1-ax_2=0`$. These planes also contain the third coordinate axis, and their number is at most $`9L_1L_2\le9D`$.

Otherwise $`L_3<L_1L_2`$, so $`L_i\le D`$ for every $`i`$. Put $`H_i=\lfloor4D/L_i\rfloor`$. For a fixed lattice point $`x`$ in the box, there are at least $`64D`$ integer vectors $`u`$ with $`0\le u_i\le H_i`$. The integer $`u\cdot x`$ lies in $`[-12D,12D]`$, which contains at most $`24D+1`$ integers. Two distinct vectors therefore have the same dot product with $`x`$. Their nonzero difference $`v`$ satisfies $`v\cdot x=0`$ and $`|v_i|\le H_i`$.

The collection of all nonzero candidate $`v`$ is common to every $`x`$, and its size is at most

```math
\prod_{i=1}^3(2H_i+1)\le\prod_{i=1}^3\frac{9D}{L_i}=729D
```

Their orthogonal planes cover the box. $`\square`$

## 2. Growth of an ordinary iterated sumset

We use the following theorem of Nguyen and Vu. For every fixed $`\gamma>0`$ there is a constant $`C_\gamma`$ with the following property. If $`X`$ is a finite subset of a torsion-free abelian group, $`0\in X`$, $`k\ge2`$ is an integer, and $`|kX|\le k^\gamma|X|`$, then $`X`$ lies in a proper symmetric generalized arithmetic progression

```math
Q=\left\{\sum_{i=1}^{r}t_i g_i:t_i\in\mathbb Z,\ |t_i|\le L_i\right\}
```

of rank $`r=O_\gamma(1)`$ and size $`|Q|\le C_\gamma k^{-r}|kX|`$. Properness means that the displayed parameter map is injective on its integer box. The integer $`k`$ may depend on $`X`$. [Nguyen–Vu, *Optimal inverse Littlewood–Offord theorems*, Theorem 3.2](https://arxiv.org/html/1004.3967#S3)

**Lemma 2.** There is an absolute constant $`b>0`$ such that, whenever $`E\subset\mathbb R^3`$ has $`m\ge3`$ elements with every three distinct elements linearly independent, $`X=E\cup\{0\}`$, and $`k\ge2`$,

**(1)**

```math
|kX|\ge b\min\{k^3m^2,\,k^4m\}.
```

**Proof.** If $`|kX|>k^4|X|`$, the bound holds with $`b\le1`$. Otherwise apply the theorem above with $`\gamma=4`$. Round down the coordinate bounds to integers and remove any zero-length coordinates from $`Q`$. Its size bound holds with the new rank. The generators of $`Q`$ span $`\mathbb R^3`$, since $`E`$ contains three linearly independent vectors, so its effective rank $`r`$ is at least three. The size estimate gives

```math
|kX|\ge C_4^{-1}k^r|Q|.
```

If $`r\ge4`$, use $`|Q|\ge m`$ to obtain $`|kX|\ge C_4^{-1}k^4m`$.

If $`r=3`$, the three generators form a real basis. Their inverse coordinate map sends $`E`$ into the integer box of $`Q`$ and preserves linear independence. Every plane through the origin contains at most two of these coordinate points. By Lemma 1, the box can be covered by $`729\sqrt{L_1L_2L_3}`$ such planes, after sorting its positive side parameters. Since $`L_1L_2L_3\le|Q|`$, we get

```math
m\le1458\sqrt{|Q|},\qquad
|kX|\ge\frac{k^3m^2}{1458^2C_4}.
```

Taking $`b`$ sufficiently small proves (1) in both cases. $`\square`$

## 3. Translation counting and the fifth-power lower bound

For a finite nonempty set $`S`$ and a vector $`x`$, define

```math
d_S(x)=|(S+x)\setminus S|=\tfrac12|(S+x)\triangle S|.
```

**Lemma 3.** Let $`X`$ be a finite set containing $`0`$. If $`d_S(x)\le\eta|S|`$ for all $`x\in X`$ and $`k\eta<1`$, then

**(2)**

```math
|S|\ge(1-k\eta)|kX|.
```

**Proof.** Translation invariance and the triangle inequality for symmetric difference give $`d_S(x+y)\le d_S(x)+d_S(y)`$. Hence $`|S\cap(S+y)|\ge(1-k\eta)|S|`$ for every $`y\in kX`$, including sums with repeated terms. Counting ordered pairs in $`S^2`$ by their difference yields

```math
|S|^2=\sum_{y\in S-S}|S\cap(S+y)|
\ge |kX|(1-k\eta)|S|.
```

The inclusion $`kX\subseteq S-S`$ follows from the strict positivity of these intersections. Division by $`|S|`$ gives (2). $`\square`$

**Proof of the theorem.** Choose a constant

```math
0\lt c\le\min\left\{200^{-5},\frac{3b}{20\cdot200^4}\right\},
```

where $`b`$ is from Lemma 2. We prove the lower bound by strong induction on $`n`$. For $`3\le n<200`$, the empty sum gives $`|\mathrm{FS}(A)|\ge1\ge cn^5`$.

Let $`n\ge200`$ and put

```math
h=\lfloor n/2\rfloor,\quad t=\lfloor n/4\rfloor,\quad
k=\lfloor n/100\rfloor,\quad\eta=40/n.
```

Choose any $`h`$ elements as $`B`$ and put $`S=\mathrm{FS}(B)`$. While fewer than $`t`$ elements have been added and an unused $`a\in A\setminus B`$ satisfies $`d_S(a)>\eta|S|`$, adjoin $`a`$ to $`B`$ and replace $`S`$ by $`S\cup(S+a)=\mathrm{FS}(B\cup\{a\})`$.

If $`t`$ elements are added, the induction hypothesis gives

```math
|\mathrm{FS}(A)|\ge (1+40/n)^t c h^5\ge cn^5.
```

Indeed $`h\ge n/3`$, $`t\ge n/5`$, and $`\log(1+40/n)\ge100/(3n)`$ for $`n\ge200`$. The multiplier is at least $`e^{20/3}/3^5>1`$.

Otherwise let $`E=A\setminus B`$, $`m=|E|`$, and $`X=E\cup\{0\}`$. Then $`m\ge n/4`$, $`d_S(x)\le\eta|S|`$ for every $`x\in X`$, and $`k\eta\le2/5`$. Also $`2\le k\le m`$ and $`k\ge n/200`$. Applying Lemmas 2 and 3, with $`k^4m\le k^3m^2`$, gives

```math
|\mathrm{FS}(A)|\ge |S|
\ge\frac35 b k^4m
\ge\frac{3b}{20\cdot200^4}n^5\ge cn^5.
```

Both branches use the same constant $`c`$, completing the induction. $`\square`$

## 4. Fixed-size layers and a matching construction

For $`0\le j\le n`$, write $`h_j=\min(j,n-j)`$. The theorem also implies that an absolute constant $`c_1>0`$ satisfies

**(3)**

```math
|\Sigma_j(A)|\ge c_1(1+h_j)^4.
```

For $`h_j\ge3`$, select a subset $`B\subset A`$ of size $`h_j`$. Its subset sums are the union of $`h_j+1`$ fixed-size layers, so at least one layer $`\Sigma_s(B)`$ has at least $`ch_j^5/(h_j+1)`$ elements. Since $`0\le j-s\le j\le n-h_j`$, choose $`j-s`$ elements outside $`B`$ and translate this layer by their sum. It embeds in $`\Sigma_j(A)`$. For $`h_j<3`$, each layer is nonempty and a smaller absolute $`c_1`$ gives (3).

If $`P\subset\mathbb R^2`$ has no three collinear points, the lifted vectors $`A=\{(p,1):p\in P\}`$ satisfy the theorem's hypothesis. In each fixed-size layer their third coordinate is constant, so projection onto the first two coordinates is injective on the layer. Thus for each fixed $`0<\alpha<1/2`$, all layers with $`\alpha n\le j\le(1-\alpha)n`$ have $`\Omega_\alpha(n^4)`$ different planar sums. The set of planar subset sums of all sizes also has $`\Omega(n^4)`$ elements.

For matching upper bounds, use Erdős's modular parabola and choose by Bertrand's postulate a prime $`n<p<2n`$. [Roth, *On a Problem of Heilbronn* (1951), bibliographic record](https://api.crossref.org/works/10.1112/jlms/s1-26.3.198) · [Nagy–Nagy–Woodroofe, Section 1](https://real.mtak.hu/173480/1/the_extensible_no_three-in-line.pdf)

Define

```math
P_n=\{(x,r_x):0\le x\lt n\},\qquad
A_n=\{(x,r_x,1):0\le x\lt n\},
```

where $`r_x\in\{0,\ldots,p-1\}`$ represents $`x^2\pmod p`$. The determinant of any three lifted vectors is a nonzero Vandermonde determinant modulo $`p`$. Thus the lifted vectors are in general position, and the planar points have no three collinear. Every planar subset sum is an integer point in $`[0,n(n-1)]\times[0,n(p-1)]`$, while its lifted third coordinate belongs to $`\{0,\ldots,n\}`$. Consequently

```math
|\Sigma_j(P_n)|=O(n^4),\qquad
|\mathrm{FS}(P_n)|=O(n^4),\qquad
|\mathrm{FS}(A_n)|=O(n^5).
```

Together with the lower bounds, this single family achieves $`\Theta_\alpha(n^4)`$ for every fixed-proportion central layer, $`\Theta(n^4)`$ for all planar subset sums, and $`\Theta(n^5)`$ for the lifted subset sums. The optimal constants and extremal configurations remain open.
