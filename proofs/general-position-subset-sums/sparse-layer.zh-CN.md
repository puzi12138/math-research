# 平面无三点共线点集的固定大小子集和

[English](sparse-layer.md) · **简体中文** · [相关证明](proof.zh-CN.md)

设 $`P\subset\mathbb R^2`$ 有 $`n`$ 个点，任意三点不共线。定义

```math
\Sigma_j(P)=\left\{\sum_{p\in I}p:I\subseteq P,\ |I|=j\right\},
\qquad M(n,j)=\min_P|\Sigma_j(P)|.
```
每个不同的和值只计一次，极小值取遍所有满足上述条件的 $`P`$。

**定理。** 设 $`n\ge3`$、$`1\le j<n`$，记 $`h=\min\{j,n-j\}`$。存在绝对常数 $`c,C>0`$，使

**(1)**

```math
c\min\{h^2n^2,h^4n\}\le M(n,j)\le C h^2n^2.
```
因此 $`M(n,\lfloor\sqrt n\rfloor)=\Theta(n^3)`$。在整个 $`\sqrt n\le h\le n/2`$ 范围内，都有 $`M(n,j)=\Theta(h^2n^2)`$，常数对 $`n,j`$ 一致。对平方根层，当 $`n`$ 充分大时，$`h=\lfloor\sqrt n\rfloor\ge\sqrt n/2`$，所以下界中的两项均为 $`\Omega(n^3)`$。平面点提升成 $`(p,1)`$ 后，每个固定大小层的极小值相同。对任三不同向量线性无关的一般实三维向量集，固定层极小值也相同。

## 1. 普通迭代和集的增长

记 $`tX`$ 为 $`X`$ 中 $`t`$ 个元素的和值集合，允许重复取项。

**引理。** 设 $`E\subset\mathbb R^2`$ 有 $`m\ge3`$ 个点，任三不共线。取 $`p_0\in E`$，令 $`X=E-p_0`$。则对每个整数 $`t\ge2`$，

**(2)**

```math
|tX|\ge b\min\{t^2m^2,t^4m\}
```
其中 $`b>0`$ 是绝对常数。

**证明。** 若 $`|tX|>t^4m`$，取 $`b\le1`$ 即可。否则，在无挠加法群 $`\mathbb R^2`$ 上应用长程逆定理。取增长指数为 $`4`$，注意 $`0\in X`$，可得一个对称广义等差数列

```math
Q=\left\{\sum_{i=1}^r z_i g_i:z_i\in\mathbb Z,\ |z_i|\le L_i\right\}
\supseteq X,\qquad |Q|\le C_4t^{-r}|tX|.
```
整数参数盒上的映射是单射。将 $`L_i`$ 向下取整并删去零长坐标后，大小上界对所得的秩 $`r`$ 仍成立。[Nguyen–Vu，《Optimal inverse Littlewood–Offord theorems》，定理 3.2](https://arxiv.org/html/1004.3967#S3)

记 $`W_i=2L_i+1`$、$`W=|Q|=\prod_i W_i`$。由于 $`X`$ 张成 $`\mathbb R^2`$，有效秩 $`r`$ 至少是二。固定除第 $`i`$ 个以外的所有坐标，所得参数纤维的像落在一条直线上，故最多含 $`X`$ 中的两个点。于是对每个 $`i`$ 均有 $`m\le2W/W_i`$，相乘得到

```math
W\ge(m/2)^{r/(r-1)}.
```
当 $`r=2`$ 时，$`W\ge m^2/4`$。当 $`r=3`$ 时，$`W\ge(m/2)^{3/2}`$。当 $`r\ge4`$ 时，使用 $`W\ge m`$ 即可。由 $`|tX|\ge C_4^{-1}t^rW`$，三种情形分别得到与 $`t^2m^2`$、$`t^3m^{3/2}`$、$`t^4m`$ 成绝对常数倍的下界。中间一项是首尾两项的几何平均，故 (2) 成立。$`\square`$

## 2. 平移计数

对有限非空向量集 $`S`$，定义 $`d_S(x)=|(S+x)\setminus S|=\tfrac12|(S+x)\triangle S|`$。则

**(3)**

```math
|(S+a)\cup(S+b)|=|S|+d_S(a-b),
\qquad d_S(x+y)\le d_S(x)+d_S(y).
```
第一式将并集整体平移 $`-b`$ 即得。第二式来自对称差的三角不等式和平移不变性。

如果每个 $`x\in X`$ 都满足 $`d_S(x)\le\eta|S|`$，且 $`t\eta<1`$，那么每个 $`y\in tX`$ 都满足 $`|S\cap(S+y)|\ge(1-t\eta)|S|`$。按差值计数 $`S^2`$ 中的有序对，得到

**(4)**

```math
|S|^2=\sum_{y\in S-S}|S\cap(S+y)|\ge |tX|(1-t\eta)|S|,
\qquad |S|\ge(1-t\eta)|tX|.
```
这些交集均非空，故 $`tX\subseteq S-S`$。式 (4) 将 $`tX`$ 中的元素用作平移量，所以其中允许重复取项。

## 3. 固定大小层的下界

令 $`F(h,n)=\min\{h^2n^2,h^4n\}`$。首先证明 $`1\le h\le n/4`$ 时 $`|\Sigma_h(P)|\ge cF(h,n)`$。对所有 $`n`$ 同时按 $`h`$ 作强归纳。若 $`h<200`$，固定 $`h-1`$ 个点并遍历最后一个点，得到 $`n-h+1\ge3n/4`$ 个不同和值，而 $`F(h,n)\le200^4n`$。

若 $`h\ge200`$，取大小为 $`n_0=\lfloor n/2\rfloor`$ 的子集 $`B\subseteq P`$，令 $`s=\lfloor h/2\rfloor`$，以 $`S=\Sigma_s(B)`$ 为起始集合。由 $`n_0\ge4s`$、$`s\ge h/3`$ 和 $`n_0\ge n/3`$，归纳假设给出

**(5)**

```math
|S|\ge cF(s,n_0)\ge(c/243)F(h,n).
```
令 $`\eta=40/h`$，初始未用点集为 $`P\setminus B`$。只要累计选出的点对少于 $`s`$，就在未用点中寻找满足 $`d_S(a-b)>\eta|S|`$ 的两个不同点 $`a,b`$。若找到，就将 $`S`$ 换成 $`(S+a)\cup(S+b)`$，同时将 $`a,b`$ 从未用点集中移去。若找不到，则停止。经过 $`\ell`$ 步后，$`S`$ 中每个和值可由 $`B`$ 中恰好 $`s`$ 个点和已有 $`\ell`$ 个不交点对中的各一个点组成。未用点至少还有 $`n-n_0-2\ell\ge n/2-h\ge n/4`$ 个。由于 $`0\le h-s-\ell\le h\le n/4`$，可以固定选择 $`h-s-\ell`$ 个未用点，把它们的和加到 $`S`$ 的每个元素上。这就把 $`S`$ 的一个平移嵌入 $`\Sigma_h(P)`$。

若做满 $`s`$ 步，式 (3) 给出的增长倍数至少为 $`(1+40/h)^s`$。由 $`s\ge h/3`$ 和 $`\log(1+40/h)\ge(40/h)/(1+40/h)\ge100/(3h)`$，该倍数至少为 $`e^{100/9}>243`$。结合式 (5)，所需下界用原来的 $`c`$ 即可成立。

若提前停止，记剩余的未用点集为 $`E`$，令 $`m=|E|\ge n/4`$，取 $`p_0\in E`$ 和 $`X=E-p_0`$。停机条件给出所有 $`x\in X`$ 都满足 $`d_S(x)\le\eta|S|`$。取 $`t=\lfloor h/100\rfloor`$，则 $`t\ge2`$、$`t\ge h/200`$，且 $`t\eta\le2/5`$。由式 (2) 和式 (4)，

```math
|S|\ge\tfrac35 |tX|
\ge\tfrac{3b}{5}\min\{t^2m^2,t^4m\}
\ge c_*F(h,n),\qquad
c_*=\frac{3b}{5}\min\left\{\frac{1}{200^2\,4^2},\frac{1}{200^4\,4}\right\}.
```
因此只要 $`c\le\min\{3/(4\cdot200^4),c_*\}`$，就能统一覆盖基例和两个归纳分支。

对 $`n/4<h\le n/2`$，取大小为 $`n_0=\lfloor n/2\rfloor`$ 的子集，并在其中取 $`s_0=\lfloor n_0/4\rfloor`$ 层。当 $`n`$ 充分大时，$`s_0`$ 与 $`n`$ 成正比，已证下界给出 $`\Omega(n^4)`$ 个和。从子集外固定补上 $`h-s_0`$ 个点，就能把这一层平移到 $`\Sigma_h(P)`$ 中。由于 $`F(h,n)\le n^4`$，所需下界成立。每一层都非空，缩小 $`c`$ 即可覆盖余下有限个小 $`n`$。

最后，记 $`T=\sum_{p\in P}p`$。取补集给出 $`\Sigma_{n-j}(P)=T-\Sigma_j(P)`$，故两层基数相等，下界适用于所有 $`1\le j<n`$。

## 4. 模素数抛物线

对每个 $`n\ge3`$，由伯特兰定理选取素数 $`n<p<2n`$。对 $`0\le x<n`$，令 $`r_x\in\{0,\ldots,p-1\}`$ 表示 $`x^2\bmod p`$ 的整数代表，取 Erdős 的模素数抛物线 $`P_n=\{(x,r_x):0\le x<n\}`$。任意三个不同点所对应的矩阵以 $`(1,x,r_x)`$ 为行，其行列式模 $`p`$ 是范德蒙德行列式。三个横坐标差模 $`p`$ 都非零，所以整数行列式非零。[Roth，《On a Problem of Heilbronn》出版记录（1951）](https://api.crossref.org/works/10.1112/jlms/s1-26.3.198) · [相关证明，第 4 节](proof.zh-CN.md)

任意 $`h`$ 点和的两个坐标分别是 $`[0,h(n-1)]`$ 和 $`[0,h(p-1)]`$ 内的整数。因此

```math
|\Sigma_h(P_n)|\le (h(n-1)+1)(h(p-1)+1)\le2h^2n^2.
```
由补集对称性，取 $`h=\min\{j,n-j\}`$，同样的上界适用于 $`\Sigma_j(P_n)`$。对每个 $`n`$，同一个点集就给出式 (1) 在所有层的上界。

## 5. 平面与三维的固定层极小值相等

将 $`P`$ 提升为 $`A_P=\{(p,1):p\in P\}`$。三点不共线的仿射行列式判据给出相应三个提升向量的线性无关性。对每个 $`j`$，都有 $`\Sigma_j(A_P)=\Sigma_j(P)\times\{j\}`$，因此每种平面层基数都可由提升集实现。

设 $`A\subset\mathbb R^3`$ 有 $`n\ge3`$ 个向量，任三不同向量线性无关。每组三个端点 $`a,b,c`$ 都不共线，所以 $`\mathrm{span}(b-a,c-a)`$ 是二维线性子空间。选一条过原点且不包含于上述任何平面的直线，以此直线为核线性投影到 $`\mathbb R^2`$，记作 $`\pi`$。每组三点的两个差向量投影后仍线性无关，故 $`\pi A`$ 有 $`n`$ 个不同点，任三不共线。由线性性，$`\pi(\Sigma_j(A))=\Sigma_j(\pi A)`$，从而 $`|\Sigma_j(A)|\ge M(n,j)`$。平面提升给出极小值的反向不等式。因此对每个固定的 $`0\le j\le n`$，三类点集的极小值相等。提升集的各层第三坐标互异。一般三维向量集的不同层可能有相同的和。

## 6. 相关估计

相关证明给出固定层的 $`\Omega((1+h)^4)`$ 下界。取一个在各点上取值互异的线性泛函，将点按其值排序，再将每个连续的完整 $`2h`$ 点块取 $`h`$ 层。共有 $`\lfloor n/(2h)\rfloor`$ 个完整块，不同块的和值投影落在互不相交的区间内，因此合计可得 $`\Omega(nh^3)`$。在平方根层，这两项估计依次为 $`\Omega(n^2)`$ 和 $`\Omega(n^{5/2})`$。[相关证明，第 4 节](proof.zh-CN.md)

Stanchescu 关于无三点共线平面格点集的结论处理二项和与差。Wang 的受限和集下界用到归一化整数集的直径，其定理给出的下界至多为 $`2j(n-j)-n+2`$。Szemerédi 和 Vu 的受限和集结构定理以 $`A\subseteq[1,N]`$ 为整数集，对固定正整数 $`d`$ 假设 $`j^d|A|\ge C_dN`$，所得广义等差数列允许秩为一。本文的平方根层估计适用于任意实平面无三点共线点集。[Stanchescu，《Planar sets containing no three collinear points and non-averaging sets of integers》](https://api.crossref.org/works/10.1016/S0012-365X%2801%2900441-1) · [作者讲稿，定理 6，第 15 页](https://www.fields.utoronto.ca/programs/scientific/07-08/harmonic_analysis/combinatorics/Stanchescu.pdf#page=15) · [Wang，预印本](https://arxiv.org/abs/2610.25073) · [Szemerédi–Vu，定理 7.1](https://arxiv.org/pdf/math/0507539#page=31)
