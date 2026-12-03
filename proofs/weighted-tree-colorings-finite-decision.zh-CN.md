# 固定颜色数时，加权树染色的路径极小性可作有限精确判定

[English](weighted-tree-colorings-finite-decision.md) · **简体中文** · [课题导读](weighted-tree-colorings.zh-CN.md) · [近两色边界的证明](weighted-tree-colorings-two-color-boundary.zh-CN.md)

给定 $`q\ge3`$ 种颜色及正实权 $`w_i`$。记 $`Z_T`$ 为树 $`T`$ 的所有相邻异色染色按顶点色权之积求得的总和。我们区分两种失败：$`Z_T<Z_{P_n}`$ 反驳路径极小；在色权不全相等时，非路径满足 $`Z_T\le Z_{P_n}`$ 即反驳严格极小。

**定理。** 令 $`L_0=10^{82}`$。上述任一种失败若发生，失败树的叶数一定小于 $`L_0`$。而且，在同一色权向量下，取阶数最小的失败树，若有 $`s`$ 个不同权值，则其阶数至多为
```math
 N(s)=1+(s-1)(2L_0-3).
```
因此对每个给定的有限 $`q`$，都有一个能终止的算法，分别判定路径是否对**所有正实色权、所有树阶**极小，以及非等权时是否唯一极小。该结论给出判定问题的有限上界；本文没有完成这些有限判定的枚举。

叶数界本身给出一个对所有颜色数成立的树形定理：每棵至少有 $`10^{82}`$ 片叶的树，在任意不全相等的正色权下都严格高于同阶路径。顶点很多的树也可以只有少数几片叶，因为度二路径可以任意延长。

## 一、反例必须远离两个颜色的边界

按权重从大到小排列。写 $`X=w_1`$，$`S=\sum_{i=2}^q w_i`$，$`M=X/S`$，$`p_i=w_i/S\ (i\ge2)`$，以及 $`\rho=1-\sum_{i=2}^q p_i^2`$。以下将所有权重同时除以 $`S`$。同阶比较不受影响。记 $`A_{ij}=w_j\mathbf1_{i\ne j}`$ 为归一化后的转移矩阵，$`\lambda`$ 为其 Perron 根。

三个全树定理给出反例必须满足的条件。

* 由 $`\lambda\ge M`$ 时的路径极小性，失败时 $`\lambda<M`$，且 $`M>1`$。若 $`M\le1`$，最大权至多等于其余权之和，已在该定理范围内。[Perron 权重条件](weighted-tree-colorings-perron.zh-CN.md)
* 当 $`M\ge10^{20}`$ 时已有严格比较，所以失败时 $`M<10^{20}`$。[绝对主导色定理](weighted-tree-colorings-dominant-color.zh-CN.md)
* 取 $`\delta=10^{-67}`$。若第三色及以下的权重总和至多为 $`\delta w_2`$，则任意非路径的比较严格成立，覆盖所有 $`w_1/w_2`$、全部树阶和任意色数。因而在失败情形 $`p_2<1/(1+\delta)`$，进而

**(1)**

```math
 \rho\ge1-p_2>\frac{\delta}{1+\delta}.
```
此处用 $`\sum_{i\ge2}p_i^2\le p_2`$。近两色定理先在前两权之比的紧区间用孤立稀色点的两种暂定标记证明，再以七、八边段的凸组合处理任意长段，最后与绝对主导色定理拼接。[近两色全树定理和有效常数](weighted-tree-colorings-two-color-boundary.zh-CN.md)

## 二、任意一棵失败树的叶数有绝对上界

设 $`t=\sqrt M`$。对称转移矩阵为 $`\sqrt{w_iw_j}\,\mathbf1_{i\ne j}`$。只保留主色与余色的连接得到范数为 $`t`$ 的星形矩阵；余色主子矩阵与行和至多为一的非负矩阵相似。因此
```math
 t\le\lambda\le t+1\le2t .
```
置 $`a_i=w_i/(\lambda+w_i)`$，$`D=1-\sum_i a_i^2`$，
```math
 \pi_i=\frac{a_i(1-a_i)}D,\qquad
 P_{ij}=\frac{a_j}{1-a_i}\mathbf1_{i\ne j},\qquad Y_i=1+w_i/\lambda .
```
由 Perron 方程 $`\sum_i a_i=1`$，故 $`P`$ 是以 $`\pi`$ 为平稳分布的转移矩阵。记各行的对数 Jensen 差均值为
```math
 c=\sum_i\pi_i\{\log(PY)_i-(P\log Y)_i\}.
```
对于有 $`L`$ 片叶的树，平稳树链的叶条件化给出

**(2)**

```math
 \log(Z_T/Z_{P_n})\ge Lc-2\log(1+t).
```
具体地，取 Perron 向量 $`u_i\propto1/Y_i`$，设 $`g_i=\log u_i-\mathbb E_\pi\log u`$。同阶各树相差的因子是 $`\mathbb E_T\exp(\sum_v(\deg(v)-2)g(C_v))`$，其中各子点依 $`P`$ 分支取色。给定所有非叶颜色，先独立积分各片叶子，再用 Jensen，这一因子的对数至少为 $`Lc`$。路径只有两端的因子 $`e^{-g}`$，乘积至多为 $`(\max Y/\min Y)^2\le(1+t)^2`$。[树链恒等式](weighted-tree-colorings-leaf-bound.zh-CN.md)

下证在剩余区域中

**(3)**

```math
 c\ge\frac{\rho}{1152\sqrt M}.
```
因为 $`(-\log y)''\ge1/Y_1^2`$ 在所有 $`Y`$ 值之间成立，各行的 Jensen 差至少是该行 $`Y`$ 方差除以 $`2Y_1^2`$。在第 $`i`$ 个余色行，仅保留方差中主色与另一个余色 $`j\ne i`$ 的项。代入 $`\pi_i,P_{i1},P_{ij}`$，再用 $`1/(1-a_i)\ge1`$，得
```math
 c\ge\frac{a_1}{2D}
 \sum_{\substack{i,j\ge2\\i\ne j}} a_i a_j
 \left(\frac{M-p_j}{M+\lambda}\right)^2 .
```
在有序对 $`(i,j),(j,i)`$ 间取平均。因 $`p_i+p_j\le1`$，平方的平均至少是 $`(M-1/2)^2/(M+\lambda)^2\ge1/16`$，最后一步用 $`M\ge1,\ \lambda<M`$。又 $`D\le 2(1-a_1)`$，$`a_1/(1-a_1)=M/\lambda`$，$`a_i\ge p_i/(\lambda+1)`$。因而
```math
 c\ge\frac{M\rho}{64\lambda(\lambda+1)^2}\ge \frac{\rho}{1152t},
```
这里 $`\lambda+1\le3t`$，证得 (3)。失败时 (2) 的右侧至多为零，由此
```math
 L\le \frac{2304\sqrt M\log(1+\sqrt M)}{\rho}
 \lt 2304\cdot10^{10}\cdot24\cdot(10^{67}+1)\lt 10^{82}.
```
该叶数界适用于每棵失败树，尚未使用同权分组或最小阶假设。

## 三、缩短路径段与判定算法

固定色权并选最小阶失败树。将相等的颜色权值分为 $`s`$ 组，组权为 $`b_i`$，重数为 $`m_i`$。分组转移矩阵 $`B_{ij}=m_j b_j-\mathbf1_{i=j}b_i`$ 的特征多项式为
```math
 \det(zI-B)=z^s-\sum_{j=1}^s c_j z^{s-j},\qquad
 c_j=\sum_{|J|=j}\left(\sum_{i\in J}m_i-1\right)\prod_{i\in J}b_i .
```
这是对角矩阵加秩一矩阵的主子式公式。沿一段内部点均为二度的极大路径，只改变其边数 $`\ell`$。树和同阶路径的配分差对 $`B^\ell`$ 都是线性的：在端点固定色类，乘上其余分支的条件权重即可。长度零时合并两端，只计一次顶点权重。于是 Cayley–Hamilton 恒等式给
```math
 \Delta_\ell=\sum_{j=1}^s c_j\Delta_{\ell-j}\qquad(\ell\ge s).
```
各系数非负。对非严格极小的失败，最小性已使右侧非负。对严格极小的失败，若 $`s\ge3`$，还可取 $`j=2`$ 的正系数项，缩段后长度仍正，树仍非路径，故该项严格正。若 $`s=2`$，$`q\ge3`$ 保证 $`c_1>0`$，取 $`j=1`$。等权 $`s=1`$ 时所有树同值。故最小失败树中每段至多 $`s-1`$ 条边。$`L`$ 叶非路径树至多有 $`L-2`$ 个分叉点，略去二度点后至多有 $`2L-3`$ 段，得出 $`N(s)`$。[分组递推的端点约定](weighted-tree-colorings-leaf-bound.zh-CN.md)

给出 $`q`$ 后，枚举顶点数不超过 $`N(q)`$ 的全部非路径树。对每棵树，$`Z_T-Z_{P_n}`$ 是 $`q`$ 个色权变量的整数系数齐次多项式，可由有根树递推精确生成。通过实闭域量词消去，可判定是否存在正实数 $`w_i`$ 使它为负；检验严格性时，加入 $`\sum_{i<j}(w_i-w_j)^2>0`$，并将条件改为多项式非正。这给出对每个输入 $`q`$ 的有限精确判定。即使允许每种权值有任意重数，$`N(s)`$ 的树阶界仍适用；在算法中固定 $`q`$ 才直接得到这里使用的有限维实多项式系统。[Tarski 的实代数判定法](https://www.ucpress.edu/books/a-decision-method-for-elementary-algebra-and-geometry/epub-pdf)
