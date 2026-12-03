# The eighth and ninth endpoints in the second layer

**English** · [简体中文](four-point-second-layer-nine.zh-CN.md)

Let $`j\in\{8,9\}`$, $`0\lt ju\lt v`$, and $`w=2v+ju`$. For $`0\lt t\lt 1`$ there are no binary polynomial $`C`$ and finite nonnegative polynomial $`B`$ with $`B(0)=1`$ satisfying

```math
C=(1+x^u+t x^v+x^w)B.
```

Together with the preceding second-layer results, this proves fairness on every support $`\{0,u,v,2v+ju\}`$ with $`1\le j\le9`$ and $`ju\lt v`$, for every finite cofactor. The fourth-layer argument below covers the eighth and ninth endpoints at once. It also gives a conditional obstruction for every $`j\ge8`$.

### The first nine entries

Set $`b_n=[x^n]B`$, with $`b_n=0`$ off the support. Nonnegativity gives $`0\le b_n\le1`$. The weight $`t`$ is an algebraic integer, since $`P=1+x^u+t x^v+x^w`$ is a monic factor of the monic integer polynomial $`C`$. Its degree is at least three. In fact, if $`\mathbb{Q}(t)`$ were totally real, every integer $`z`$ of this field would satisfy $`\operatorname{Tr}(z^2-z)\ge0`$ with equality only for $`z=0,1`$, by AM–GM on the squared conjugates of $`2z-1`$. The coefficients $`q_n`$ of $`x^wP(1/x)B`$ belong to $`\mathbb{Z}[t]`$, and their mass and autocorrelation give $`\sum q_n=\sum q_n^2`$. Taking traces would force them all to be binary. But the coefficient at $`w`$ is at least $`1+tb_v=1+t(1-t)`$. Here $`b_{v-u}`$ is binary and must vanish in the row at $`v`$. [Totally real argument](four-point-second-layer-eight.md)

Write $`A_k=b_{ku}`$ for $`0\le k\le j`$. These coefficients are binary, since $`ju\lt v`$, and adjacent entries cannot both be one. The unit endpoint forces $`b_{w-v}=b_{w-u}=0`$. The formal coefficients

```math
[x^n]\frac{C(x)}{1+x^u+Tx^v+x^w},\qquad n=w-v,\ w-u ,
```

are integer polynomials in $`T`$ of degree at most one and two, respectively. Both vanish at $`t`$, so both vanish identically. In their highest possible coefficients one only needs $`C=(1+x^u)B`$ in degrees below $`v`$. Thus $`A(X)=\sum_{k=0}^j A_kX^k`$ satisfies

```math
[X^j]\frac{A(X)}{1+X}=0,\qquad
 [X^{j-1}]\frac{A(X)}{(1+X)^2}=0 .
```

These are the alternating zeroth and first moment conditions. They imply $`(1+X)^2\mid A(X)`$. In particular $`A(1)`$ is a positive multiple of four. At most five ones fit in $`0,\ldots,j`$, so there are four. Their two even positions are $`0,e`$ and their two odd positions are $`h\lt k`$, with $`e=h+k`$. Nonadjacency forces $`h\ge3`$ and $`k\ge5`$. As $`e\le9`$ is even, the four positions are exactly $`0,3,5,8`$.

### Two rows forced by the endpoint

Put $`D_i=b_{v+iu}`$ and $`E_i=b_{2v+iu}`$. The first row is determined through index eight:

```math
(D_0,\ldots,D_8)=(1-t,t,1-t,0,0,1-t,t,1-t,0).
```

Indeed $`D_{-1}=0`$ and $`D_i+D_{i-1}+tA_i`$ is binary. The entry $`D_4`$ can only be zero or one, and $`tA_5\gt 0`$ forces zero.

For $`j=8`$, saturation at $`w`$ gives $`E_7=0`$. For $`j=9`$ it gives $`E_8=0`$. In the latter case the row at $`2v+8u`$ makes $`E_7`$ binary since $`D_8=0`$, whereas the row at $`2v+7u`$ already receives $`tD_7\gt 0`$. Thus $`E_7=0`$ in both cases.

The rows at $`2v+7u`$ and $`2v+6u`$ now give $`E_6=1-t+t^2`$ and $`E_5=t-2t^2`$. Hence $`t\lt 1/2`$, with equality precluded by integrality. The backward recurrence gives

```math
E_0=E_6=1-t+t^2,
```

```math
E_1=E_5=t-2t^2,
```

```math
E_2=E_4=1-2t+3t^2,
```

```math
E_3=2t-3t^2 .
```

All seven coefficients are positive. At indices 3 and 4, where $`D_i=0`$, the positive known $`E_i`$ still forces the output digit one. The alternating sum is

```math
B_{\mathrm{alt}}=\sum_{r=0}^6(-1)^r E_r=4-10t+15t^2 .
```

### A contradiction in the fourth row

Write $`F_i=b_{3v+iu}`$ and $`G_i=b_{4v+iu}`$. The output at $`3v+(j+2)u`$ contains the two unit-weight inputs $`F_{j+1}`$ and $`D_2=1-t`$. The output at $`3v+(j+5)u`$ contains $`F_{j+5}`$ and $`D_5=1-t`$. Hence

```math
F_{j+1}\le t,\qquad F_{j+5}\le t .
```

At $`4v+(j+r)u`$, for $`0\le r\le6`$, the endpoint input $`E_r\gt 0`$ forces the output to be one. The seven equations are

```math
G_{j+r}+G_{j+r-1}=1-E_r-tF_{j+r}.
```

In their alternating sum, the three negative terms of $`\sum_{r=0}^6(-1)^r F_{j+r}`$ have magnitudes at most $`t,1,t`$, and all other terms are nonnegative. It follows that

```math
0\le G_{j-1}+G_{j+6} \le 1-B_{\mathrm{alt}}+t(1+2t) =-3+11t-13t^2\lt 0 .
```

The final quadratic has discriminant $`-35`$ and negative leading coefficient.

For every $`j\ge8`$ with $`ju\lt v`$, the same argument forbids the following combination. The first nine entries $`A_i`$ are one precisely at $`0,3,5,8`$, and $`b_{2v+7u}=0`$. Both conditions were proved above for $`j=8,9`$. The general single-fraction boundary for $`j\ge10`$ and the unrestricted four-point fairness question remain open here.

[Full theorem and the preceding cases](four-point-second-layer-fairness.md)
