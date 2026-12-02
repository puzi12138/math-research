# 三维一般位置向量的子集和增长

[English](proof.md) · **简体中文**

对阿贝尔群中的有限集合 $`A`$，记

```math
\mathrm{FS}(A)=\left\{\sum_{a\in I}a:I\subseteq A\right\},
\qquad
\Sigma_j(A)=\left\{\sum_{a\in I}a:I\subseteq A,\ |I|=j\right\}.
```

两个集合均按不同的和值计数，$`\mathrm{FS}(A)`$ 包含空集的和。

**定理。** 存在正的绝对常数 $`c`$，使得对任意 $`n\ge3`$，只要 $`n`$ 元集合 $`A\subset\mathbb R^3`$ 的任意三个不同元素线性无关，就有

```math
|\mathrm{FS}(A)|\ge c n^5.
```

下文给出满足 $`|\mathrm{FS}(A)|=O(n^5)`$ 的显式构造。令 $`f_3(n,2)`$ 为满足「每个真线性子空间至多包含两个元素」的 $`\mathbb R^3`$ 中 $`n`$ 元集合的 $`|\mathrm{FS}(A)|`$ 最小值。当 $`n\ge3`$ 时，这一条件等价于定理的假设。因此 $`f_3(n,2)=\Theta(n^5)`$，解决了 Carpenter、Defant 和 Kravitz 的猜想 5.1。他们的定理 1.3 给出 $`\Omega(n^4)`$ 下界，第 5.3 节记录了 $`O(n^5)`$ 上界构造。[Carpenter–Defant–Kravitz，《Sets with few subset sums》，定理 1.3 与第 5.3 节](https://arxiv.org/html/2605.05498v2#S5.SS3)

证明用到普通迭代和集的长程逆定理。对有限集合 $`X`$，记

```math
kX=\{x_1+\cdots+x_k:x_1,\ldots,x_k\in X\}.
```

计算 $`kX`$ 时可以重复使用同一个元素。计算子集和时，每个元素最多使用一次。

## 1. 用过原点的平面覆盖整点盒

**引理 1。** 设 $`1\le L_1\le L_2\le L_3`$ 为整数，$`V=L_1L_2L_3`$。盒 $`\prod_{i=1}^3[-L_i,L_i]`$ 内的整点可由至多 $`729\sqrt V`$ 个过原点的平面覆盖。

**证明。** 置 $`D=\sqrt V`$。若 $`L_3\ge L_1L_2`$，则对每个非零整数对 $`(a,b)\in[-L_1,L_1]\times[-L_2,L_2]`$ 取平面 $`bx_1-ax_2=0`$。这些平面也覆盖第三坐标轴，总数至多为 $`9L_1L_2\le9D`$。

否则 $`L_3<L_1L_2`$，从而每个 $`L_i\le D`$。令 $`H_i=\lfloor4D/L_i\rfloor`$。固定盒内任一整点 $`x`$，满足 $`0\le u_i\le H_i`$ 的整数向量 $`u`$ 至少有 $`64D`$ 个，而整数 $`u\cdot x`$ 落在 $`[-12D,12D]`$ 中，最多取 $`24D+1`$ 个值。因此存在两个不同向量与 $`x`$ 的点积相等。它们的非零差 $`v`$ 满足 $`v\cdot x=0`$ 和 $`|v_i|\le H_i`$。

所有 $`x`$ 可共用同一个候选法向量集合，非零候选向量至多有

```math
\prod_{i=1}^3(2H_i+1)\le\prod_{i=1}^3\frac{9D}{L_i}=729D
```

个。取这些向量的正交平面即得覆盖。$`\square`$

## 2. 普通迭代和集的增长

使用 Nguyen 和 Vu 的如下定理。对每个固定的 $`\gamma>0`$，存在常数 $`C_\gamma`$，满足以下条件。若 $`X`$ 是无挠阿贝尔群的有限子集，$`0\in X`$，整数 $`k\ge2`$ 且 $`|kX|\le k^\gamma|X|`$，则存在包含 $`X`$ 的对称正常广义等差数列

```math
Q=\left\{\sum_{i=1}^{r}t_i g_i:t_i\in\mathbb Z,\ |t_i|\le L_i\right\}
```

其秩为 $`r=O_\gamma(1)`$，大小满足 $`|Q|\le C_\gamma k^{-r}|kX|`$。「正常」表示上式的整数参数盒到群元素的映射单射。整数 $`k`$ 允许依赖于 $`X`$。[Nguyen–Vu，《Optimal inverse Littlewood–Offord theorems》，定理 3.2](https://arxiv.org/html/1004.3967#S3)

**引理 2。** 存在正的绝对常数 $`b`$，使得对每个 $`m\ge3`$ 元集合 $`E\subset\mathbb R^3`$，若任意三个不同元素线性无关，令 $`X=E\cup\{0\}`$，则对任意整数 $`k\ge2`$ 都有

**(1)**

```math
|kX|\ge b\min\{k^3m^2,\,k^4m\}.
```

**证明。** 若 $`|kX|>k^4|X|`$，取 $`b\le1`$ 即得结论。否则以 $`\gamma=4`$ 应用上述定理。将坐标范围向下取整，并删去 $`Q`$ 中长度为零的坐标，以新秩写出的大小上界仍然成立。由于 $`E`$ 含三个线性无关向量，$`Q`$ 的生成元张成 $`\mathbb R^3`$，其有效秩 $`r`$ 至少为三。大小上界给出

```math
|kX|\ge C_4^{-1}k^r|Q|.
```

若 $`r\ge4`$，由 $`|Q|\ge m`$ 得 $`|kX|\ge C_4^{-1}k^4m`$。

若 $`r=3`$，三个生成元构成实基。取其逆坐标映射，$`E`$ 的像落在 $`Q`$ 的整数参数盒中，且保持线性无关。每个过原点的平面至多包含其中两个点。将三个正半边长排序后，由引理 1 和 $`L_1L_2L_3\le|Q|`$ 得

```math
m\le1458\sqrt{|Q|},\qquad
|kX|\ge\frac{k^3m^2}{1458^2C_4}.
```

选取足够小的 $`b`$，两种情况合起来即得 (1)。$`\square`$

## 3. 平移计数与五次方下界

对有限非空集合 $`S`$ 和向量 $`x`$，定义

```math
d_S(x)=|(S+x)\setminus S|=\tfrac12|(S+x)\triangle S|.
```

**引理 3。** 设有限集合 $`X`$ 包含 $`0`$。若对所有 $`x\in X`$ 有 $`d_S(x)\le\eta|S|`$，且 $`k\eta<1`$，则

**(2)**

```math
|S|\ge(1-k\eta)|kX|.
```

**证明。** 对称差的三角不等式与平移不变性给出 $`d_S(x+y)\le d_S(x)+d_S(y)`$。因此对每个 $`y\in kX`$，包括重复取项所得的和，都有 $`|S\cap(S+y)|\ge(1-k\eta)|S|`$。按差值统计 $`S^2`$ 中的有序对，得到

```math
|S|^2=\sum_{y\in S-S}|S\cap(S+y)|
\ge |kX|(1-k\eta)|S|.
```

这些交集的大小严格为正，所以 $`kX\subseteq S-S`$。两边除以 $`|S|`$ 即得 (2)。$`\square`$

**定理的证明。** 取常数

```math
0\lt c\le\min\left\{200^{-5},\frac{3b}{20\cdot200^4}\right\},
```

其中 $`b`$ 来自引理 2。对 $`n`$ 作强归纳。当 $`3\le n<200`$ 时，空和给出 $`|\mathrm{FS}(A)|\ge1\ge cn^5`$。

设 $`n\ge200`$，置

```math
h=\lfloor n/2\rfloor,\quad t=\lfloor n/4\rfloor,\quad
k=\lfloor n/100\rfloor,\quad\eta=40/n.
```

任取 $`h`$ 个元素组成 $`B`$，并令 $`S=\mathrm{FS}(B)`$。只要添加的元素少于 $`t`$ 个，且存在未使用的 $`a\in A\setminus B`$ 满足 $`d_S(a)>\eta|S|`$，就把 $`a`$ 加入 $`B`$，同时将 $`S`$ 更新为 $`S\cup(S+a)=\mathrm{FS}(B\cup\{a\})`$。

若添加满 $`t`$ 个元素，由归纳假设，

```math
|\mathrm{FS}(A)|\ge (1+40/n)^t c h^5\ge cn^5.
```

最后一步使用 $`h\ge n/3`$、$`t\ge n/5`$ 和 $`n\ge200`$ 时的 $`\log(1+40/n)\ge100/(3n)`$。相应乘数至少为 $`e^{20/3}/3^5>1`$。

若提前停止，令 $`E=A\setminus B`$、$`m=|E|`$、$`X=E\cup\{0\}`$。此时 $`m\ge n/4`$，对全部 $`x\in X`$ 有 $`d_S(x)\le\eta|S|`$，并且 $`k\eta\le2/5`$。还满足 $`2\le k\le m`$ 和 $`k\ge n/200`$。结合引理 2、引理 3 与 $`k^4m\le k^3m^2`$，得到

```math
|\mathrm{FS}(A)|\ge |S|
\ge\frac35 b k^4m
\ge\frac{3b}{20\cdot200^4}n^5\ge cn^5.
```

两个分支使用同一个常数 $`c`$，归纳完成。$`\square`$

## 4. 固定大小的层与匹配构造

对 $`0\le j\le n`$，令 $`h_j=\min(j,n-j)`$。定理还推出存在正的绝对常数 $`c_1`$，使

**(3)**

```math
|\Sigma_j(A)|\ge c_1(1+h_j)^4.
```

当 $`h_j\ge3`$ 时，取 $`h_j`$ 元子集 $`B\subset A`$。$`B`$ 的全部子集和是 $`h_j+1`$ 个固定大小层的并，因此至少一层 $`\Sigma_s(B)`$ 有 $`ch_j^5/(h_j+1)`$ 个不同和。由 $`0\le j-s\le j\le n-h_j`$，可从 $`A\setminus B`$ 固定选取 $`j-s`$ 个元素，把它们的和加到整层，得到 $`\Sigma_j(A)`$ 的一个等势子集。$`h_j<3`$ 时各层非空，缩小绝对常数 $`c_1`$ 即得 (3)。

设 $`P\subset\mathbb R^2`$ 无三点共线，提升集 $`A=\{(p,1):p\in P\}`$ 满足定理的假设。固定大小的一层内，第三坐标相同，因此投影到前两个坐标在该层的和值上单射。对每个固定 $`0<\alpha<1/2`$，凡 $`\alpha n\le j\le(1-\alpha)n`$ 的层，都有 $`\Omega_\alpha(n^4)`$ 个不同的平面和。混合全部大小的平面子集和也至少有 $`\Omega(n^4)`$ 个元素。

为构造匹配上界，使用 Erdős 的模素数抛物线，并由伯特兰定理选择素数 $`n<p<2n`$。[Roth，《On a Problem of Heilbronn》出版记录（1951）](https://api.crossref.org/works/10.1112/jlms/s1-26.3.198) · [Nagy–Nagy–Woodroofe，第 1 节](https://real.mtak.hu/173480/1/the_extensible_no_three-in-line.pdf)

取

```math
P_n=\{(x,r_x):0\le x\lt n\},\qquad
A_n=\{(x,r_x,1):0\le x\lt n\},
```

其中 $`r_x\in\{0,\ldots,p-1\}`$ 是 $`x^2\pmod p`$ 的代表。任意三个提升向量的行列式模 $`p`$ 是非零的 Vandermonde 行列式，所以这些向量处于一般位置，平面点也无三点共线。每个平面子集和都是 $`[0,n(n-1)]\times[0,n(p-1)]`$ 中的整点，提升后第三坐标属于 $`\{0,\ldots,n\}`$。于是

```math
|\Sigma_j(P_n)|=O(n^4),\qquad
|\mathrm{FS}(P_n)|=O(n^4),\qquad
|\mathrm{FS}(A_n)|=O(n^5).
```

结合下界，同一构造在每个固定比例的中央层达到 $`\Theta_\alpha(n^4)`$，在平面全部子集和上达到 $`\Theta(n^4)`$，在提升后的全部子集和上达到 $`\Theta(n^5)`$。最优常数和极值构型尚未确定。
