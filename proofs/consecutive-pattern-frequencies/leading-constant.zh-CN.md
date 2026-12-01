# 连续排列模式频率的首项常数

[English](leading-constant.md) · **简体中文**

对 $`n\ge3`$，令 $`\mathcal A_n`$ 为 $`[n]=\{1,\ldots,n\}`$ 上连续回避 $`123`$、$`132`$、$`312`$ 的排列集。从 $`\mathcal A_n`$ 中均匀抽取排列 $`\pi`$，再从其 $`n-2`$ 个连续三项窗口中均匀抽取一个，记所得窗口为 $`321`$ 的概率为 $`p_n(321)`$。全文的对数均为自然对数。

前稿证明了 $`p_n(321)=\Theta(1/\log n)`$，并求出三个允许模式的极限频率。Kitaev 给出了此回避类的计数递推。Hassler 与 Kirgizov 将该类局部模式频率列为第 10 类问题。[前稿](proof.zh-CN.md) · [Kitaev](https://spider-v.science.strath.ac.uk/sergey.kitaev/Papers/multi_avoid.pdf) · [Hassler 与 Kirgizov](https://arxiv.org/html/2511.02442v3#S1)

**定理。** 当 $`n`$ 沿全体整数趋于无穷时，

```math
(\log n)p_n(321)\longrightarrow1.
```

令 $`S`$ 为均匀随机排列中长度为 1 的极大连续递增段数。对每个固定 $`\varepsilon>0`$，存在 $`\gamma_\varepsilon>0`$，使得所有充分大的 $`n`$ 均满足

```math
\Pr\!\left(\left|\frac{S\log n}{n}-1\right|\ge\varepsilon\right)
\le e^{-\gamma_\varepsilon n}.
```
**(1)**

因此 $`S\log n/n\to1`$ 在 $`L^1`$ 中成立。$`321`$ 的经验窗口频率乘以 $`\log n`$ 后也在 $`L^1`$ 中收敛到 $`1`$。定理针对均匀抽取的窗口。

## 一、按递增段精确计数

由于禁止 $`123`$，每个极大连续递增段都是单元素段 $`U`$ 或上升对 $`P`$。固定 $`S=s`$，记上升对个数为 $`k=(n-s)/2`$。可行参数满足 $`0\le s\le n`$ 和 $`s\equiv n\pmod2`$。段序列唯一写成

```math
P^{i_0}UP^{i_1}U\cdots UP^{i_s},
\qquad i_j\ge0,\qquad i_0+\cdots+i_s=k.
```

记 $`H_j=\sum_{a<j}i_a`$、$`b_j=\max(j-1,0)`$，并令 $`a_{n,s}`$ 为 $`\mathcal A_n`$ 中满足 $`S=s`$ 的排列数。

**引理 1。** 对每组可行的 $`n,s`$，

```math
a_{n,s}=
\sum_{i_0+\cdots+i_s=k}
\prod_{j=0}^{s}\binom{2H_j+b_j+i_j}{i_j}.
```
**(2)**

*证明。* 若最小元后还有两项，以它开头的窗口只能是 $`123`$ 或 $`132`$。因此最小元位于末两位。末段是 $`U`$ 时，它是末位最小元。末段是 $`P`$ 时，它的第一项是倒数第二位的最小元。删去末段并标准化前缀，留下的段保持不变。

在合法前缀后追加 $`U`$，只需追加一个新最小元。设合法前缀长 $`m\ge1`$，末项秩为 $`r`$。追加 $`P`$ 时，先放新最小元 $`1`$，再放末项秩为 $`h`$ 的元素。原末项和这对元素组成的窗口必须是 $`213`$，故允许的秩恰为 $`r+2\le h\le m+2`$。若还有另一个新窗口，它以 $`1`$ 结尾，必为 $`231`$ 或 $`321`$。上述构造与删去末段互逆。

初始段串 $`P^{i_0}`$ 有唯一填法。首对是 $`12`$，之后每对的末项秩也唯一。空的初始段串计一种。对 $`j\ge1`$，第 $`j`$ 个 $`U`$ 之前的长度为 $`M=2H_j+j-1`$。追加这个 $`U`$ 后末项秩为 $`1`$。令 $`h_\ell`$ 为随后第 $`\ell`$ 个上升对加入后的末项秩，允许的选择等价于

```math
1\le h_1-2\le h_2-4\le\cdots\le h_{i_j}-2i_j\le M+1.
```

选择数是 $`\binom{M+i_j}{i_j}`$，其中 $`i_j=0`$ 时贡献为 $`1`$。各组相乘，再对段序列求和，得到式 (2)。特别地，$`s=0`$ 时，可行的偶长度只有一种纯上升对段串填法。$`\square`$

## 二、对数尺度上的计数估计

记 $`g=s+1`$。下界和上界中的因子 $`2`$ 对首项常数有影响。

**引理 2。** 对可行的 $`n,s`$，若 $`k\ge1`$，令 $`D=\lceil k/g\rceil`$，则

```math
(2g)^k\frac{\exp[-D(1+\log k)]}{\binom{k+s}{s}}
\le a_{n,s}\le
(2g)^k\binom{k+s}{s}.
```
**(3)**

若 $`k=0`$，则 $`a_{n,n}=1`$，上界仍成立。

*证明。* 在式 (2) 的一个乘积中令 $`t=H_j+\ell`$，其中 $`1\le\ell\le i_j`$。遍历所有组时，$`t`$ 恰好各取一次 $`1,\ldots,k`$。将二项式逐因子拆开，得到

```math
\prod_{j=0}^{s}\binom{2H_j+b_j+i_j}{i_j}
=\frac{2^kk!}{\prod_{j=0}^{s}i_j!}
\prod_{j=0}^{s}\prod_{\ell=1}^{i_j}
\left(1+\frac{b_j-\ell}{2t}\right).
```
**(4)**

每个校正因子至多为 $`1+s/t`$，故校正乘积至多为 $`\binom{k+s}{s}`$。由多项式定理，对全部分配求和后即得上界。

下界保留一个各组大小相差至多 $`1`$ 的分配。此时最大组大小至多为 $`D`$，且多项式系数 $`k!/\prod i_j!`$ 最大。分配共有 $`\binom{k+s}{s}`$ 种，因此这个系数至少为 $`g^k/\binom{k+s}{s}`$。由于 $`b_j\ge0`$ 且 $`\ell/(2t)\le1/2`$，每个校正因子的对数至少为

```math
\log\!\left(1-\frac{\ell}{2t}\right)\ge-\frac{\ell}{t}\ge-\frac Dt.
```

对 $`t`$ 求和，并用 $`\sum_{t=1}^k1/t\le1+\log k`$，即得下界。$`\square`$

## 三、集中位置与窗口概率

记 $`L=\log n`$，定义

```math
f_n(x)=\frac{n-x}{2}\log\bigl(2(x+1)\bigr),
\qquad 0\le x\le n.
```

对每个固定 $`B>1`$，引理 2 给出以下一致估计，其中 $`s\le Bn/L`$ 且 $`s`$ 可行：

```math
\log a_{n,s}\le f_n(s)+o(n).
```
**(5)**

事实上，$`k+s\le n`$，且 $`s\ge1`$ 时，
$`\log\binom{k+s}{s}\le s\log(en/s)=O_B(n\log L/L)=o(n)`$。$`s=0`$ 时误差为零。全区间还有 $`\log a_{n,s}\le f_n(s)+n\log2`$。

取与 $`n/L`$ 最接近的可行 $`s_0`$，则 $`|s_0-n/L|\le1`$，且引理 2 下界中的 $`D=O(L)`$。于是

```math
\log|\mathcal A_n|\ge\log a_{n,s_0}\ge f_n(s_0)-o(n).
```
**(6)**

这里 $`D(1+\log k)=O(L^2)=o(n)`$，二项式系数的对数也为 $`o(n)`$。对每个固定 $`c>0`$，

```math
f_n(cn/L)=
\frac n2\bigl(L-\log L+\log2+\log c-c\bigr)+o(n).
```
**(7)**

在 $`n/L`$ 附近把 $`x`$ 改变 $`O(1)`$，只使 $`f_n(x)`$ 改变 $`O(L)`$。因此式 (6) 中可用 $`f_n(n/L)`$ 代替 $`f_n(s_0)`$，误差仍为 $`o(n)`$。函数 $`\log c-c`$ 在 $`c=1`$ 处唯一取最大值。

为覆盖全部可行的 $`s`$，注意到

```math
2f_n'(x)=\frac{n+1}{x+1}-1-\log\bigl(2(x+1)\bigr)
```

严格递减，并且对固定 $`c>0`$，有 $`2f_n'(cn/L)/L\to1/c-1`$。固定 $`0<\varepsilon<1`$，取 $`B=8`$。充分大 $`n`$ 时，$`f_n`$ 在 $`x\le(1-\varepsilon)n/L`$ 上递增，在 $`x\ge(1+\varepsilon)n/L`$ 上递减。由式 (5) 和 (7)，对每个满足 $`s\le Bn/L`$ 及 $`|sL/n-1|\ge\varepsilon`$ 的可行 $`s`$，其计数的对数比式 (6) 中的下界至少低某个正数乘 $`n`$。

对 $`s>Bn/L`$，全区间上界和单调性给出

```math
\log a_{n,s}\le f_n(Bn/L)+n\log2.
```

由于 $`(B-1-\log B)/2>\log2`$，式 (7) 再次给出线性的严格差距。对至多 $`n+1`$ 个 $`s`$ 求和，并除以式 (6) 的下界，适当缩小 $`\gamma_\varepsilon`$ 即得式 (1)。当 $`\varepsilon\ge1`$ 时，应用较小正数对应的界。上述比较始终保留奇偶约束，因此涵盖所有充分大的整数长度。

记 $`X_n=SL/n`$。由于 $`0\le X_n\le L`$，式 (1) 蕴含

```math
\mathbb E|X_n-1|
\le\varepsilon+(L+1)e^{-\gamma_\varepsilon n}.
```

先令 $`n\to\infty`$，再令 $`\varepsilon\downarrow0`$，便知 $`X_n\to1`$ 在 $`L^1`$ 中成立。

一个 $`321`$ 窗口的中点恰是一个内部单元素段。记 $`N_{321}`$ 为 $`321`$ 窗口数，则

```math
N_{321}=S-\mathbf1_{\{\text{首段是单元素段}\}}
          -\mathbf1_{\{\text{末段是单元素段}\}}.
```
**(8)**

对 $`n\ge3`$，以实际窗口数 $`n-2`$ 归一化，得到

```math
(\log n)p_n(321)
=\frac n{n-2}\mathbb E X_n
 +O\!\left(\frac{\log n}{n-2}\right)\longrightarrow1.
```

式 (8) 还给出 $`N_{321}\log n/(n-2)\to1`$ 在 $`L^1`$ 中成立。

带权递推进一步给出均值的精细估计。两份 Python 3.8 及以上版本的脚本分别按段序列穷举核对权重至 10 阶，以两套独立递推逐系数比较单点数分布至 30 阶。在 checks 目录分别运行脚本，并启用断言。[Lambert W 估计](lambert-estimate.zh-CN.md) · [段权穷举](checks/verify_leading_weights.py) · [单点分布核验](checks/check_singleton_leading.py)
