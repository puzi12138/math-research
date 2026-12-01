# 数学研究

[English](README.md) · **简体中文**

## 课题目录

| 课题 | 问题或结论 | 状态与证明 |
| --- | --- | --- |
| 多标签分配的贪心紧界 | 在 $0\le\beta<\alpha<1$ 时，对每个固定标签数 $N\ge2$，各标签按任意正比例扩容都有精确的渐近最坏比。等容量使这一保证达到最大。 | [固定标签数](https://github.com/puzi12138/k-bp-greedy-ratios/blob/main/README.zh-CN.md) · [两标签](https://github.com/puzi12138/k-bp-greedy-ratios/blob/main/proofs/k-bp-fixed-ratio/fixed-ratio.zh-CN.md) · [三个及以上标签](https://github.com/puzi12138/k-bp-greedy-ratios/blob/main/proofs/k-bp-fixed-n-directions/capacity-directions.zh-CN.md) |
| Toeplitz 带宽与平方和 | 实 Toeplitz 矩阵的半带宽有多大时，Böttcher–Wenzel 型仍能表示成平方和？ | 阶段成果 · [充分带宽](proofs/banded-toeplitz-bw.zh-CN.md) · [非平方和上界](proofs/laguerre-band-obstruction.zh-CN.md) · [连续极限](proofs/toeplitz-sos-bandwidth-limit.zh-CN.md) · [条件收敛](proofs/toeplitz-fixed-band-order.zh-CN.md) |
| 四点均匀卷积 | 两个独立的有限支撑整数随机变量之和在其支撑上均匀，且其中一个变量恰取四个值，两者是否都必须在各自的支撑上均匀？ | 阶段成果 · [中点定理](proofs/four-point-midpoint-all.zh-CN.md) · [有限权重候选](proofs/four-point-finite-candidates.zh-CN.md) · [其他支撑族](proofs/four-point-initial-progression.zh-CN.md) · [间距界](proofs/four-point-gap-bound.zh-CN.md) · [整数均值的例子](proofs/four-point-integer-mean-examples.zh-CN.md) · [半群判据](proofs/four-point-semigroup-boundary.zh-CN.md) |
| 树上共同最优运输 | 树的最大度数至多为四时，共同实现各对 $W_1$ 距离有精确的子族检验规模，从五度起不存在统一的有限检验规模。 | 已证明 · [分类与证明](https://github.com/puzi12138/tree-simultaneous-optimal-transport/blob/main/README.zh-CN.md) |
| 加权树染色 | 路径何时使合法染色总权重最小？固定颜色数 $q\ge3$，在色权全等的某个邻域，结论对所有树成立。给定任意一组不全相等的正权，利用叶数界可将问题归约到有限棵树。 | 阶段成果 · [叶数界与有限判据](proofs/weighted-tree-colorings-leaf-bound.zh-CN.md) · [两种权值](proofs/weighted-tree-colorings-two-levels.zh-CN.md) · [三色定理](proofs/weighted-tree-colorings-three-colors.zh-CN.md) · [奇距双三度](proofs/weighted-tree-colorings-odd-bridge.zh-CN.md) · [等长与重复臂长](proofs/weighted-tree-colorings-equal-arms.zh-CN.md) · [四色、分叉度数为 4 和 3](proofs/weighted-tree-colorings-four-colors.zh-CN.md) |
| 半距离球面游走 | 在 2 至 5 维的每个有界 $C^1$ 域中，首次到达边界薄层的步数经归一化后有高斯极限。从 6 维起，每个维数都有反例。 | 已证明 · [维数分类与证明](https://github.com/puzi12138/half-distance-walk-on-spheres/blob/main/README.zh-CN.md) |
| 重复实验的 Blackwell 支配 | 两个有限二状态实验共用等比似然比网格且两端相同时，已有判据刻画充分多次独立重复后是否出现 Blackwell 支配。 | 已证明 · [判据与证明](https://github.com/puzi12138/sparse-blackwell-dominance/blob/main/README.zh-CN.md) |
| 多边形的随机宽度 | 固定周长和边数后，存在使均匀随机方向宽度的每一种凸损失期望都最小的凸多边形，当且仅当边数有大于 1 的奇因子。共同最优形恰为 Reinhardt 多边形。 | 已证明 · [完整分类与证明](https://github.com/puzi12138/polygon-width-convex-order/blob/main/README.zh-CN.md) |
| 偶环快慢时钟 | 在快慢指数时钟各半的偶环上，交替布置使随机贪心选点的期望入选数最大。 | 已证明 · [证明与证书](https://github.com/puzi12138/alternating-cycle-clocks/blob/main/README.zh-CN.md) |
| 二进制单通配符环 | 每窗一个通配符、每词恰匹配一次的二进制环，其大于等于二的可行阶数恰为 $4,8,16,\ldots$。 | 已证明 · [分类与构造](https://github.com/puzi12138/binary-single-wildcard-upcycles/blob/main/README.zh-CN.md) |
| 排列版 Penney 游戏 | 将先手排列模式的末项移到开头作为应对，此策略的最小胜率优势有精确的渐近公式。 | 已证明 · [渐近公式与证明](https://github.com/puzi12138/permutation-penney-rotation/blob/main/README.zh-CN.md) |
| 有限移位下的首次因数和峰值 | 对给定的有限非零移位集 $H$，求得使各 $k+h$ 为正且 $\sigma(k)>t\sigma(k+h)$ 对所有 $h\in H$ 成立的最小正整数 $k$ 的渐近公式。 | 已证明 · [渐近定理](https://github.com/puzi12138/divisor-sum-peaks/blob/main/README.zh-CN.md) |
| 数位乘积循环 | 对给定乘数上限，可用有限归约确定能回到自身的最大整数，并已精确算至上限 50。 | 已有结果 · [归约与核验](proofs/digit-product-cycles.zh-CN.md) |
| 三数和为平方数 | 五个互异整数的任意三数和均为平方数时，总和的最小值为 306,618，且取等的集合唯一。 | 五元素已证明 · [最小值与证明](proofs/square-triples.zh-CN.md) |
| 六格数字方程 | 在恰用三种数字的条件下，构造了具有唯一填法的六格方程，其解使用数字 $1,8,9$。 | 构造已证明 · [唯一性证明](proofs/unique-digit-equation.zh-CN.md) |
| 用少量数字逼近 $e$ | 两个表达式改进了 $e$ 的数字逼近表中的五位和六位条目。 | 误差已核验 · [表达式与误差界](proofs/compound-interest.zh-CN.md) |
| 方格棋盘中的最长蛇形 | 按平移、旋转和反射去重后， $11\times11$ 棋盘上有 297 种最长蛇形， $12\times12$ 棋盘上有 144 种。 | 计数已核验 · [计数证明](proofs/grid-snakes.zh-CN.md) |
| 连续排列模式的极限频率 | 在连续回避 $123,132,312$ 的均匀随机排列中，随机三项窗口呈现 $213,231,321$ 的概率分别趋于 $1/2,1/2,0$，其中 $p_n(321)\sim 1/\log n$。 | 已证明 · [极限频率](proofs/consecutive-pattern-frequencies/proof.zh-CN.md) · [首项常数与集中界](proofs/consecutive-pattern-frequencies/leading-constant.zh-CN.md) · [Lambert W 估计](proofs/consecutive-pattern-frequencies/lambert-estimate.zh-CN.md) |
| 树的零强制集单峰性 | 固定叶数上界时，非单峰树至多有有限个同构类型。任意固定有限简单图的充分大细分都弱单峰，双扫帚的计数经二项式归一化后对数凹。任意树的单峰性仍待解决。 | 阶段成果 · [结果与证明](proofs/zero-forcing-trees/README.zh-CN.md) |
| 三维一般位置向量的子集和 | $\mathbb R^3$ 中的 $n\ge3$ 个向量任意三个线性无关时，不同子集和至少有 $\Omega(n^5)$ 个，且五次方指数最优。 | 已证明 · [定理与证明](proofs/general-position-subset-sums/proof.zh-CN.md) |
