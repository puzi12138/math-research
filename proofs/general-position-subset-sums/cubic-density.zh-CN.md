# 分离型三次图的整数代表中，实帽集的密度趋于零

[English](cubic-density.md) · **简体中文** · [四维整数格盒中的无三点共线集](grid-capacity.zh-CN.md)

设 $`p>3`$ 为素数，记 $`P=\{0,\ldots,p-1\}`$，以 $`[r]_p`$ 表示 $`r\in\mathbb F_p`$ 在 $`P`$ 中的标准代表。取非平方元 $`d\in\mathbb F_p^\times`$ 和多项式 $`g(z)=az^3+bz^2+cz+h\in\mathbb F_p[z]`$，其中 $`a\ne0`$。对 $`X=(x,y)`$ 记 $`Q(X)=x^2-dy^2`$。考虑整数点集

```math
H_g=\{(X,z,[Q(X)+g(z)]_p):X\in P^2,\ z\in P\}\subset\mathbb R^4.
```

若一个点集中没有三个互异点落在同一条实仿射直线上，就称它为*实帽集*。记 $`r_3(k)`$ 为 $`\{1,\ldots,k\}`$ 中不含非平凡三项等差数列的子集的最大基数。

**定理。** 取 $`k=\lfloor p^{1/100}\rfloor`$。对每个实帽集 $`S\subseteq H_g`$，有

```math
\left(\frac{|S|}{p^3}\right)^2\le C\,\frac{r_3(k)}{k},
\tag{1}
```

其中 $`C`$ 为绝对常数。特别地，对每个 $`\varepsilon>0`$，存在 $`p_0(\varepsilon)`$，使得对于每个素数 $`p\ge p_0(\varepsilon)`$ 和每种上述 $`d,g`$，从图中任取至少 $`\varepsilon p^3`$ 个点，其中必有分处三个不同 $`z`$ 层的实共线三点。各系数均可随 $`p`$ 改变，每层都可逐点任意选取。密度趋于零由 Roth 定理 $`r_3(k)=o(k)`$ 得出。[K. F. Roth，《On Certain Sets of Integers》（1953），出版记录](https://api.crossref.org/works/10.1112/jlms/s1-28.1.104)

## 1. 通过两个已选端点的整数弧

记 $`B(X,u)=xu_1-dyu_2`$。先设 $`p`$ 充分大，使 $`k\ge16`$ 且 $`3k<p`$。固定整数 $`k/4\le t\le k/2`$，按所选点的四个整数坐标对 $`3t`$ 的余数分组。在同组内取有序端点 $`P_i=(X_i,z_i,w_i)`$，把它们分别置于参数 $`t,-2t`$。令

```math
u=\frac{X_1-X_2}{3t},\qquad e=\frac{z_1-z_2}{3t},\qquad
A=\frac{2X_1+X_2}{3},\qquad Z=\frac{2z_1+z_2}{3}.
```

这些数或向量均为整数，且 $`A\in P^2`$、$`Z\in P`$。取 $`ae^3\bmod p`$ 在 $`[-(p-1)/2,(p-1)/2]`$ 中的代表 $`s`$。只计满足 $`e\ne0`$、$`3aZ+b\ne0\bmod p`$ 并满足下式的端点对。

```math
Q(u)+(3aZ+b)e^2=0\pmod p,\qquad |s|\le p/k^3.
\tag{2}
```

由两个端点的实际整数高度确定

```math
D=\frac{w_1-w_2}{3t}-3t^2s,\qquad
W=w_1-tD-t^3s=\frac{2w_1+w_2}{3}+2t^3s.
```

于是整数弧 $`\Gamma(j)=(A+ju,Z+je,W+jD+j^3s)`$ 满足 $`\Gamma(t)=P_1`$、$`\Gamma(-2t)=P_2`$，这两个等式在 $`\mathbb Z^4`$ 中成立。再将 $`Q(A+ju)+g(Z+je)`$ 按 $`j`$ 展开。由 (2)，二次项系数模 $`p`$ 为零，三次项系数模 $`p`$ 等于 $`s`$。与弧高相减只余仿射式，而该式在两个互异的域参数处为零，故

```math
D\equiv 2B(A,u)+g'(Z)e,\qquad W\equiv Q(A)+g(Z)\pmod p.
\tag{3}
```

端点公式还给出 $`|e|,\|u\|_\infty\le2p/k`$、$`|D|\le3p/k`$ 和 $`-p/4\le W\le5p/4`$。

对每条由上述参数标定的弧，记 $`T_\Gamma`$ 为使 $`\Gamma(t)`$、$`\Gamma(-2t)`$ **同时**属于 $`S`$ 的所有整数 $`t\in[k/4,k/2]`$。若其中有 $`v_1<v_2<v_3`$ 满足 $`v_1+v_3=2v_2`$，则参数 $`v_1,v_3,-2v_2`$ 对应的三个端点均已选取，且因 $`e\ne0`$ 而分处不同层。高度函数 $`x\mapsto W+xD+x^3s`$ 在互异实参数 $`i,j,\ell`$ 处的二阶差商为 $`s(i+j+\ell)`$。此处三个参数之和为零，三个整数高度因而落在同一个参数仿射函数上。底部三个坐标本来就是参数的仿射函数，故这三个已选端点在实数上共线。弧在其他参数处可以离开格盒。由此，只要 $`S`$ 中没有跨三个不同层的实共线三点，就有 $`|T_\Gamma|\le r_3(k)`$。

## 2. 两个有限域计数估计

记 $`e_p(x)=\exp(2\pi i x/p)`$，傅里叶变换取未归一化的和。以下隐常数均为绝对常数。

**范数圆。** 对 $`R\ne0`$ 和 $`U,V\subseteq\mathbb F_p^2`$，有

```math
\#\{(x,y)\in U\times V:Q(x-y)=R\}
=\frac{p+1}{p^2}|U|\,|V|+O\!\left(p^{3/4}\sqrt{|U|\,|V|}\right).
\tag{4}
```

事实上，$`C_R=\{Q=R\}`$ 是 $`\mathbb F_{p^2}^\times`$ 中范数为 $`R`$ 的纤维，含 $`p+1`$ 个点。令 $`r(v)=|C_R\cap(v+C_R)|`$。对 $`v\ne0`$，两式相减给出直线 $`2B(x,v)=Q(v)`$。由于 $`Q`$ 各向异性，它在该直线上的二次项系数非零，所以 $`r(v)\le2`$。结合 $`r(0)=p+1`$ 与 $`\sum_v r(v)=(p+1)^2`$，得到 $`\sum_v r(v)^2\le3(p+1)^2`$。由正交性，$`1_{C_R}`$ 的傅里叶系数模的四次方和为 $`p^2\sum_v r(v)^2`$。这些模在范数一乘法群的每个对偶轨道上相等。当 $`\gamma\ne1`$ 时，乘以 $`\gamma-1`$ 的线性映射可逆，因此每个非零频率的轨道都有 $`p+1`$ 项。每个非零频率的系数由此为 $`O(p^{3/4})`$，再用傅里叶反演与 Cauchy–Schwarz 不等式即得 (4)。

**落入短区间的立方值。** 对循环区间 $`I\subset\mathbb F_p`$ 及 $`\lambda\ne0`$，置 $`K(y)=1_I(\lambda y^3)`$。它在频率 $`\xi`$ 的傅里叶系数为 $`1_{\xi=0}|I|+O(p^{3/4}\log p)`$。将 $`1_I`$ 作特征展开，等比求和给出其归一化系数的绝对值之和为 $`O(\log p)`$。对 $`m\ne0`$，把 $`\sum_y e_p(my^3+\xi y)`$ 的模平方按两个自变量之差分组。差为零的一组贡献 $`p`$，差非零时每组是模长 $`\sqrt p`$ 的二次 Gauss 和。因此原三次和为 $`O(p^{3/4})`$，上述系数界随即成立。对非负权 $`n_z`$ 用 Parseval 恒等式，再对另一个循环区间 $`J`$ 作傅里叶展开，分别得到

```math
\sum_{z,z'}n_zn_{z'}K(z-z')=\frac{|I|}{p}\Big(\sum_z n_z\Big)^2+
 O\!\left(p^{3/4}\log p\sum_z n_z^2\right)
\tag{5a}
```

```math
\#\{e\in J:\lambda e^3\in I\}=\frac{|I|\,|J|}{p}+O(p^{3/4}\log^2p).
\tag{5b}
```

## 3. 端点对和整数弧的计数

令 $`\delta=|S|/p^3`$、$`I=[-\lfloor p/k^3\rfloor,\lfloor p/k^3\rfloor]\bmod p`$。固定 $`t`$，以 $`N_t`$ 计数第 1 节的有序端点对。在一个余数组中，记第 $`z`$ 层的水平点数为 $`n_z`$，组大小为 $`M=\sum_z n_z`$。对于一对层，条件 (2) 要求

```math
Q(X_1-X_2)=-\big(a(2z_1+z_2)+b\big)(z_1-z_2)^2\pmod p.
```

保留满足 $`\lambda(z_1-z_2)^3\in I`$ 的层对，其中 $`\lambda=a/(3t)^3`$ 在域中计算。排除 $`z_1=z_2`$ 及 $`a(2z_1+z_2)+b=0`$ 后，其余层对的半径均非零，可用 (4)。距离计数的总误差至多为 $`O(p^{3/4}(\sum_z\sqrt{n_z})^2)=O(p^{7/4}M)`$。主项中被排除的层对总权至多 $`2p^2M`$，因为给定第一层后被排除的第二层最多两个，且 $`n_z\le p^2`$。将 (5a)乘以 $`(p+1)/p^2`$，用 $`\sum_z n_z^2\le p^2M`$，得到该组的贡献至少为

```math
\frac{(p+1)|I|}{p^3}M^2-O(p^{7/4}\log p\,M).
```

总共至多 $`(3t)^4=O(k^4)`$ 组，大小之和为 $`\delta p^3`$。由 Cauchy–Schwarz 不等式及 $`|I|\asymp p/k^3`$，有

```math
N_t\ge c_0\delta^2p^5/k^7-C_0p^{19/4}\log p .
\tag{6}
```

所有 $`t`$ 共用同一族有标号的弧。由 (5b)，满足 $`|e|\le2p/k`$ 且 $`ae^3\in I\bmod p`$ 的整数 $`e`$ 至多有 $`O(p/k^4+p^{3/4}\log^2p)=O(p/k^4)`$ 个，每个 $`e`$ 都确定 $`s`$。水平步 $`u`$ 有 $`O(p^2/k^2)`$ 种。给定 $`e,u`$，由于 $`3ae^2\ne0\bmod p`$，(2) 唯一确定 $`Z\in P`$。又有 $`u\ne0\bmod p`$。当 $`A`$ 取遍 $`P^2`$ 时，$`2B(A,u)+g'(Z)e`$ 的每个剩余类恰出现 $`p`$ 次。因此 (3) 与 $`|D|\le3p/k`$ 只允许 $`O(p^2/k)`$ 种 $`A`$。每个 $`A`$ 确定唯一的短代表 $`D`$，而给定范围内的整数提升 $`W`$ 至多两个。弧的总数因而为 $`O(p^5/k^7)`$。

若 $`\delta\ge p^{-1/100}`$，(6) 中正项为 $`\gg p^{5-9/100}`$，在 $`p`$ 充分大时吸收误差。共有 $`\gg k`$ 个可选 $`t`$，每个都贡献 $`\gg\delta^2p^5/k^7`$ 个端点对。固定 $`t`$ 时，一条有标号的弧唯一确定其有序端点对。对 $`t`$ 求和，有

```math
k\,\delta^2 p^5/k^7\ll\sum_t N_t
\le\sum_\Gamma |T_\Gamma|\ll (p^5/k^7)r_3(k).
```

这就证明了 (1)。若 $`\delta<p^{-1/100}`$，则由 $`\delta^2 k\le1\le r_3(k)`$ 得到同一结论。其余有限多个小素数可并入常数 $`C`$。

**定量推论。** 对数取自然对数。存在绝对常数 $`c_1,C_1>0`$，使每个充分大的素数 $`p`$ 均有

```math
|S|\le C_1p^3\exp\!\left[-c_1\left(\frac{\log p}{\log\log p}\right)^{1/6}\right].
```

这里在 (1) 中代入 Raghavan 预印本定理 1.4 的整数等差列上界。取平方根及用 $`\log k\sim(\log p)/100`$ 替换尺度，只会改变绝对常数。[R. Raghavan，《Improved Bounds for 3-Progressions》，v3，定理 1.4](https://arxiv.org/html/2603.27045v3#S1.Thmlemma4)

该三次图族能否容纳 $`p^{3-o(1)}`$ 个点的实帽集，仍有待确定。
