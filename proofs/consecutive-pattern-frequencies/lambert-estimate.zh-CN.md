[English](lambert-estimate.md) · **简体中文** · [首项常数证明](leading-constant.zh-CN.md)

# 321 窗口频率的 Lambert W 估计

对 $`n\ge0`$，令 $`\mathcal A_n`$ 为 $`[n]`$ 上连续回避 $`123`$、$`132`$、$`312`$ 的排列集合，其中 $`\mathcal A_0`$ 包含空排列。当 $`n\ge3`$ 时，先从 $`\mathcal A_n`$ 中均匀抽取 $`\pi`$，再从其 $`n-2`$ 个连续三项窗口中均匀抽取一个，以 $`p_n(321)`$ 表示抽中 $`321`$ 的概率。令 $`S`$ 为 $`\pi`$ 中单元素极大递增段的个数。本文的对数均为自然对数。

取 Lambert 函数的非负实分支 $`W`$，满足 $`W(x)e^{W(x)}=x`$（$`x\ge0`$）。下面的估计细化了[首项常数定理](leading-constant.zh-CN.md)。

**定理。** 当 $`n`$ 沿全体正整数趋于无穷时，

```math
\mathbb E S=\frac{n}{W(2n)}+O\bigl(\sqrt{n\log n}\bigr),
\qquad
p_n(321)=\frac1{W(2n)}+O\!\left(\sqrt{\frac{\log n}{n}}\right).
```
**(1)**

特别地，$`W(2n)\sim\log n`$，所以 $`(\log n)p_n(321)\to1`$。

## 一、按单点数加权的递推

由于禁止 $`123`$，每个极大递增段是单点 $`U`$ 或上升对 $`P`$。记 $`b_{s,k}`$ 为恰有 $`s`$ 个单点段和 $`k`$ 个上升对段的合法排列数。只含上升对的段序列有唯一填法，包括空序列，故 $`b_{0,k}=1`$。

对 $`s\ge1`$，设最后一个单点之后有 $`i`$ 个上升对，则该单点之前的前缀长度为 $`m=s-1+2(k-i)`$。各段首严格递减，连续上升对的右端严格递增，而单点之后第一个上升对的右端大于该单点。因此末串 $`UP^i`$ 的各段首恰为最小的 $`i+1`$ 个值，并按降序排列。从剩余的 $`m+i`$ 个值中选出 $`i`$ 个，按升序放入上升对的右端，其余值按任一标准化合法前缀填入。交界窗口均合法，这一构造可逆，所以

```math
b_{s,k}=\sum_{i=0}^k
\binom{s-1+2(k-i)+i}{i}\,b_{s-1,k-i}.
```
**(2)**

这是该回避类删尾递推保留单点数的形式。令

```math
Z_n(t)=\sum_{\pi\in\mathcal A_n}e^{tS(\pi)},\qquad Z_0(t)=1.
```

对所有 $`s+2k=n`$ 将式 (2) 求和，得到 $`n\ge1`$ 时

```math
Z_n(t)=\mathbf1_{\{2\mid n\}}+
e^t\sum_{i=0}^{\lfloor(n-1)/2\rfloor}
\binom{n-i-1}{i}Z_{n-2i-1}(t).
```
**(3)**

指示项计入偶长度时唯一的纯上升对排列。该回避类的递推也见 [Kitaev 的枚举](https://spider-v.science.strath.ac.uk/sergey.kitaev/Papers/multi_avoid.pdf)。

## 二、比较权重

对 $`|t|\le1`$ 和 $`x>0`$，定义

```math
q(x)=\tfrac12 W(2xe^{-2t}),\qquad
r(x)=e^{t+q(x)},\qquad
q_j=q(j),\quad r_j=r(j),\quad
f_n=\prod_{j=1}^n r_j,\quad f_0=1.
```

于是 $`q(x)=x/r(x)^2`$，$`e^t/r(x)=e^{-q(x)}`$。求导得到

```math
0<\frac{d}{dx}\log r(x)
=\frac{q(x)}{x(1+2q(x))}\le\frac1{2x}.
```
**(4)**

以下估计对 $`|t|\le1`$ 一致成立。充分大 $`n`$ 时，$`q_n\le\log n`$。由 $`r_j=\sqrt{j/q_j}`$，对每个固定 $`A>0`$ 还有 $`1/f_n=O(n^{-A})`$，且关于 $`t`$ 一致。

置 $`d=2i+1`$，将式 (3) 的第 $`i`$ 项归一化为

```math
w_{n,i}=e^t\binom{n-i-1}{i}\frac{f_{n-d}}{f_n}.
```

当 $`i\le20\log n`$ 时，比较二项式系数的分子各项，并利用式 (4)，得到

```math
w_{n,i}
=e^{-q_n}\frac{q_n^i}{i!}
\left(1+O\!\left(\frac{(i+1)^2}{n}\right)\right).
```
**(5)**

具体地，二项式分子除以 $`n^i`$ 后的对数为 $`O((i+1)^2/n)`$，而 $`r_n^d f_{n-d}/f_n`$ 的对数也有同阶界。式 (5) 中泊松权重的 $`(i+1)^2`$ 矩为 $`q_n^2+3q_n+1`$。

其余项使用式 (4) 控制整个乘积。当 $`d\le n`$ 时，

```math
r_n^d\frac{f_{n-d}}{f_n}
\le\sqrt{\frac{n^d}{n(n-1)\cdots(n-d+1)}}
\le e^{d/2}.
```
**(6)**

后一不等式成立，是因为 $`1,\ldots,n`$ 中最大 $`d`$ 个数的几何平均数至少为 $`(n!)^{1/n}\ge n/e`$。再由 $`\binom{n-i-1}{i}\le n^i/i!`$，得

```math
w_{n,i}\le e^{1/2-q_n}\frac{(e q_n)^i}{i!}.
```
**(7)**

当 $`i>20\log n`$ 时，由 $`q_n\le\log n`$ 和 $`i!\ge(i/e)^i`$，尾和被大小为 $`O(n^{-2})`$ 的几何级数控制。被截去的泊松尾也为 $`O(n^{-2})`$。加上偶长度的终止项，式 (5)–(7) 给出

```math
\sum_{i=0}^{\lfloor(n-1)/2\rfloor}w_{n,i}
+\frac{\mathbf1_{\{2\mid n\}}}{f_n}
=1+O\!\left(\frac{\log^2 n}{n}\right).
```
**(8)**

## 三、一致的对数比较

令 $`G_j(t)=Z_j(t)/f_j`$、$`T_n(t)=\log f_n`$。归一化递推将 $`G_n`$ 表为较短长度的 $`G_j`$ 的非负加权和，其中偶长度终止分支的值为 $`G_0=1`$。由式 (8)，权重之和为 $`1+O(\log^2n/n)`$。

取充分大的 $`n_0`$ 和常数 $`C`$，使 $`j>n_0`$ 时 $`\delta_j=C\log^2j/j<1/2`$，且式 (8) 的误差绝对值不超过 $`\delta_j`$。由连续性和正性，可取 $`0<m\le1\le M`$，使 $`0\le j\le n_0`$、$`|t|\le1`$ 时 $`m\le G_j(t)\le M`$。归纳得到

```math
m\prod_{j=n_0+1}^n(1-\delta_j)
\le G_n(t)\le
M\prod_{j=n_0+1}^n(1+\delta_j).
```

利用 $`\sum_{j\le n}\log^2j/j=O(\log^3n)`$，可得

```math
\sup_{|t|\le1}\bigl|\log Z_n(t)-T_n(t)\bigr|
=O(\log^3n).
```
**(9)**

## 四、提取期望

置 $`v_j(t)=W(2je^{-2t})`$，直接微分得到

```math
\frac{\partial}{\partial t}\log r_j(t)=\frac1{1+v_j(t)},
\qquad
\frac{\partial^2}{\partial t^2}\log r_j(t)
=\frac{2v_j(t)}{(1+v_j(t))^3}.
```

当 $`j\le\sqrt n`$ 时，二阶导数之和为 $`O(\sqrt n)`$。当 $`j>\sqrt n`$ 时，$`|t|\le1`$ 上一致有 $`v_j(t)\ge c\log n`$，因此

```math
\sup_{|t|\le1}|T_n''(t)|=O\!\left(\frac n{\log^2n}\right).
```
**(10)**

$`\log Z_n(t)`$ 为凸函数，其在 $`0`$ 的导数为 $`\mathbb E S`$。以 $`\pm h`$ 处的差商夹住这一导数，应用式 (9)–(10)，得到

```math
\left|\mathbb E S-T_n'(0)\right|
=O\!\left(\frac{\log^3n}{h}+\frac{hn}{\log^2n}\right).
```

取 $`h=\sqrt{\log^5n/n}`$，右侧为 $`O(\sqrt{n\log n})`$。函数 $`x\mapsto(1+W(2x))^{-1}`$ 有界且递减，故它在 $`1\le j\le n`$ 的求和与在 $`[0,n]`$ 的积分相差 $`O(1)`$。由于

```math
\frac{d}{dx}\left(\frac{x}{W(2x)}\right)
=\frac1{1+W(2x)},\qquad
\lim_{x\downarrow0}\frac{x}{W(2x)}=\frac12,
```

有

```math
T_n'(0)=\sum_{j=1}^n\frac1{1+W(2j)}
=\frac{n}{W(2n)}+O(1).
```

这证明了式 (1) 的第一式。$`321`$ 窗口的中点恰为内部单点段，每个内部单点段恰给出一个 $`321`$ 窗口，故逐排列有 $`S-2\le N_{321}\le S`$。以实际窗口数 $`n-2`$ 归一化，即得式 (1) 的第二式。

最后，$`W(2n)+\log W(2n)=\log(2n)`$ 蕴含 $`W(2n)/\log n\to1`$，得到所述极限。差商论证使用了一致界 (9)，没有对误差项求导。
