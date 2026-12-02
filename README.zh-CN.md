# 数学研究

[English](README.md) · **简体中文**

## 课题目录

| 课题 | 问题或结论 | 状态与证明 |
| --- | --- | --- |
| 多标签分配的贪心紧界 | 固定标签数且各标签的整数容量相同时，在 $`0\le\beta\lt\alpha\lt1`$ 下，有序候选清单给出精确最坏贪心比。有限容量比值以显式 $`O(n^{-1})`$ 误差界逼近等容量极限。三个标签各有三个名额、曲率为 (0.9, 0.2) 时，精确值为 8694/27065。 | [主要结果](https://github.com/puzi12138/k-bp-greedy-ratios/blob/main/README.zh-CN.md) · [有限等容量证明](https://github.com/puzi12138/k-bp-greedy-ratios/blob/4956465fa8e7a3b2d54172b878ca5e6a7bf89796/proofs/k-bp-finite-branches/finite-branch-index.zh-CN.md) · [指定容量比例](https://github.com/puzi12138/k-bp-greedy-ratios/blob/main/proofs/k-bp-fixed-n-directions/capacity-directions.zh-CN.md) |
| Toeplitz 带宽与平方和 | 对实 Toeplitz 矩阵，使 Böttcher–Wenzel 型可表为平方和的最大半带宽除以矩阵阶数后无条件收敛。极限等于连续乘子首次达到 1 的带宽比例。 已证极限严格大于 0.960096，且小于 1。 | [完整证明](https://github.com/puzi12138/toeplitz-sos-bandwidth/blob/d1ad3d610cd2781e39c7ec045f9761ea1c2a4fbf/proofs/toeplitz-sos-threshold-selection.zh-CN.md) · [带宽界](proofs/banded-toeplitz-bw.zh-CN.md) · [连续变分刻画](proofs/toeplitz-sos-bandwidth-limit.zh-CN.md) · [极限的数值界](https://github.com/puzi12138/toeplitz-sos-bandwidth/blob/b7cee05d766a03e7480e22764f0f1d262bab9b6a/proofs/threshold-location/toeplitz-threshold-location.zh-CN.md) |
| 四点均匀卷积 | 两个独立的有限支撑整数随机变量之和在其支撑上均匀，且其中一个变量恰取四个值，两者是否都必须在各自的支撑上均匀？ | 阶段成果 · [中点定理](proofs/four-point-midpoint-all.zh-CN.md) · [有限权重候选](proofs/four-point-finite-candidates.zh-CN.md) · [其他支撑族](proofs/four-point-initial-progression.zh-CN.md) · [间距界](proofs/four-point-gap-bound.zh-CN.md) · [整数均值的例子](proofs/four-point-integer-mean-examples.zh-CN.md) · [半群判据](proofs/four-point-semigroup-boundary.zh-CN.md) · [逐支撑判定](proofs/four-point-fixed-support-decision.zh-CN.md) |
| 树上共同最优运输 | 树的最大度数至多为四时，共同实现各对 $W_1$ 距离有精确的子族检验规模，从五度起不存在统一的有限检验规模。 | 已证明 · [分类与证明](https://github.com/puzi12138/tree-simultaneous-optimal-transport/blob/main/README.zh-CN.md) |
| 加权树染色 | 路径何时使合法染色总权重最小？等权附近对所有树成立，另有多类双分叉树满足比较。 | 阶段成果 · [定理与证明](proofs/weighted-tree-colorings.zh-CN.md) · [四种不同权值](proofs/weighted-tree-colorings-four-values.zh-CN.md) · [四色十四叶](proofs/weighted-tree-colorings-fourteen-leaves.zh-CN.md) |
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
| [连续排列模式的极限频率](https://github.com/puzi12138/consecutive-pattern-frequencies/blob/main/README.zh-CN.md) | 连续回避 123、132、312 时，随机窗口为 213、231、321 的极限概率依次为 1/2、1/2、0。321 窗口总数在奇、偶格点上具有不同权重，共享高斯形状，方差渐近于 $`2n/(\log n)^2`$。 | 已证明 · [极限频率](proofs/consecutive-pattern-frequencies/proof.zh-CN.md) · [首项常数](proofs/consecutive-pattern-frequencies/leading-constant.zh-CN.md) · [Lambert W 估计](proofs/consecutive-pattern-frequencies/lambert-estimate.zh-CN.md) · [高斯波动](proofs/consecutive-pattern-frequencies/singleton-fluctuations.zh-CN.md) · [单点段数的局部极限](proofs/consecutive-pattern-frequencies/local-limit.zh-CN.md) · [321 窗口数的局部极限](proofs/consecutive-pattern-frequencies/window-321-local.zh-CN.md) · [奇偶质量余项](proofs/consecutive-pattern-frequencies/parity-remainder.zh-CN.md) |
| 树的零强制集单峰性 | 脊点数充分大的每棵毛虫树，其普通零强制集计数都弱单峰，各脊点的附叶数任意。固定叶数上界时，非单峰树至多有有限个同构类型。任意树的单峰性仍待解决。 | 阶段成果 · [长脊定理](proofs/zero-forcing-trees/long-spines.zh-CN.md) · [结果与证明](proofs/zero-forcing-trees/README.zh-CN.md) · [有界弱段](proofs/zero-forcing-trees/weak-segments.zh-CN.md) |
| [三维一般位置向量的子集和](https://github.com/puzi12138/general-position-subset-sums/blob/main/README.zh-CN.md) | 任三线性无关时，不同子集和的最少个数为 $`\Theta(n^5)`$。恰选 $`h`$ 项且 $`n^{1/6}\le h\le\sqrt n`$ 时，最少个数为 $`\Theta(h^3n^{3/2})`$。 | 已证明 · [全部子集和](proofs/general-position-subset-sums/proof.zh-CN.md) · [平方根层及以上](proofs/general-position-subset-sums/sparse-layer.zh-CN.md) · [六次根至平方根层](proofs/general-position-subset-sums/sixth-root-layer.zh-CN.md) · [十次根层与四维格点](proofs/general-position-subset-sums/tenth-root-layer.zh-CN.md) · [更薄的层](proofs/general-position-subset-sums/very-thin.zh-CN.md) · [四维格盒帽集](proofs/general-position-subset-sums/grid-capacity.zh-CN.md) |
| 四维整数格盒中的帽集 | 八个对角方向给出的下界系数为 $`15\cdot2^{5/3}/16`$。帽容量除以 $`L^{8/3}`$ 的极限等于所有有限盒比值的上确界。 | [定理、证明及相关篇目](proofs/general-position-subset-sums/affine-caps.zh-CN.md) |
| 凸六边形的外接四边形面积 | 给定有六个极点的凸六边形，是否存在包含它的凸多边形，至多四边，各边平行于六边形的边或对角线，且面积严格小于六边形面积的 $`3/\sqrt{5}`$ 倍？ | 研究中 · [Vígh，猜想 2.2](https://arxiv.org/html/2610.08168v1#S2) |
| 整数线上最近前驱树的原点度数 | 各整数的到达时刻独立且均匀分布于 $`(0,1)`$，每点连向已到达的最近点，等距时选左侧。原点度数 $`D`$ 是否满足 $`\Pr(D=1+m)\sim B\rho^m`$（$`m\to\infty`$），其中 $`B>0`$、$`0\lt\rho\lt1`$？ | 研究中 · [Huang，猜想 4.11](https://arxiv.org/html/2611.29929v1#S4.SS4) |
