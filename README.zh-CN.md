# 数学研究

[English](README.md) · **简体中文**

## 课题目录

[部分已证明与待解问题](#部分已证明与待解问题) · [已有定理与反例](#已有定理与反例) · [特定情形与构造](#特定情形与构造)

展开课题可查看题意或已有成果。每题以 M 加三位数字编号，中英文与同题后续成果沿用同一编号。

### 部分已证明与待解问题

<a name="m002"></a>

<details>
<summary><strong>M002 Toeplitz 带宽与平方和</strong> · 收敛已证明 · Proved (convergence) · 精确阈值待解 · <a href="https://github.com/puzi12138/toeplitz-sos-bandwidth/blob/main/README.zh-CN.md">成果仓</a></summary>

对实 Toeplitz 矩阵，能使 Böttcher–Wenzel 型成为平方和的最大半带宽与矩阵阶数之比，收敛到连续乘子首次达到 1 的带宽比例。所有使连续乘子等于 1 的比例都已严格夹在 0.99218841 与 1 之间。极限的精确值以及乘子能否在一段正长度区间上恒等于 1，仍然开放。

[已认证的数值夹界](https://github.com/puzi12138/toeplitz-sos-bandwidth/blob/1387be9817163633545bbe18db17ca66aa8d590d/proofs/corner-transfer/README.zh-CN.md) · [固定秩误差界与端点条件](https://github.com/puzi12138/toeplitz-sos-bandwidth/blob/1387be9817163633545bbe18db17ca66aa8d590d/proofs/critical/README.zh-CN.md) · [完整证明](https://github.com/puzi12138/toeplitz-sos-bandwidth/blob/1387be9817163633545bbe18db17ca66aa8d590d/proofs/toeplitz-sos-threshold-selection.zh-CN.md) · [带宽界](proofs/banded-toeplitz-bw.zh-CN.md) · [连续变分刻画](proofs/toeplitz-sos-bandwidth-limit.zh-CN.md) · [极限的数值界](https://github.com/puzi12138/toeplitz-sos-bandwidth/blob/1387be9817163633545bbe18db17ca66aa8d590d/proofs/threshold-location/toeplitz-threshold-location.zh-CN.md) · [区间搜索的停机证明](https://github.com/puzi12138/toeplitz-sos-bandwidth/blob/1387be9817163633545bbe18db17ca66aa8d590d/proofs/threshold-location/threshold-bracketing.zh-CN.md)

</details>

<a name="m003"></a>

<details>
<summary><strong>M003 四点均匀卷积</strong> · 部分已证明 · Partially proved</summary>

两个独立的有限支撑整数随机变量之和在其支撑上均匀，且其中一个变量恰取四个值，两者是否都必须在各自的支撑上均匀？四点支撑决定一个可计算的长度，只要和的支撑含有这样长的一段连续整数，两变量就都均匀。若和的整个支撑由同一块等距重复得到，间距大于块的跨度且每块至多四个点，则两变量的支撑大小任意也都均匀。

设两个内点指数为 $`pd,qd`$，其中 $`p,q`$ 互素、$`d\ge1`$，对应的归一权重满足 $`0\lt s\le1`$、$`0\lt t\lt1`$。若和在其支撑上均匀，则第四个指数满足 $`w\lt K(p,q)d`$，且 $`K(p,q)`$ 可计算。对 $`(p,q)=(2,3)`$，额外满足 $`s+t\le1`$ 时可取阈值 $`128`$。[固定内步长比定理及证明](proofs/four-point-inner-ratio.zh-CN.md)

当 $`t=1`$ 时，固定内步长比的远端公平性定理覆盖次数至多五的权重；若 $`q\gt 3\lfloor p/2\rfloor`$ 则覆盖至七次。比例变化时，若 $`0\lt s\lt 1`$ 且 $`w=iv+ju`$、$`i,j\ge1`$、$`ju\lt v`$，则必须 $`(1-s)j\lt 8i`$ 且 $`tj\lt 192i`$。另有一片内权开区域，对任意四点支撑都能给出严格正的系数误差下界。[定理、误差界与精确证书](proofs/four-point-weight-and-span.zh-CN.md)

若 $`w=2v+ju`$ 且 $`ju\lt v`$，和均匀时，对所有 $`j\ge1`$ 都可排除 $`s\lt 1`$。$`1\le j\le8`$ 对所有权重均公平，第四组系数方程又将结论扩展至 $`j=9`$。$`j\ge10`$ 仅余 $`s=1`$、$`0\lt t\lt 1`$ 的边界待解。 [第二层公平性定理](proofs/four-point-second-layer-fairness.zh-CN.md)

若等距重复的间距大于块的跨度，重复前后可实现的非均匀四点因子完全相同。因此每块至多十三个支撑点就能排除所有这样的四点因子。任何反例的和支撑至少有十四点。若四点指数的最大公因数为一，和支撑还必须占满模二至模六各自的全部余类。对含零的有限集 $`A,D`$，若 $`(A+A-A)\cap(D-D-D)=\{0\}`$，则和集 $`A+D`$ 的全部有序归一非负分解都可按两个坐标拆开。

[等距重复还原到单块](proofs/four-point-exact-repetition.zh-CN.md) · [按坐标分解](proofs/four-point-coordinate-factorizations.zh-CN.md) · [和支撑点数与余类](proofs/four-point-output-residues.zh-CN.md)

若和在其支撑上均匀，且四点加数的跨度为 $`w`$，则两个加数各自均匀当且仅当另一支撑没有相差 $`w`$ 的两点。若存在不公平分解，和支撑中必须出现两个在端点相接的四点支撑平移。有限群标记还可强制同一七点构型在每个非空输出层分别出现。

[跨度充要条件与七点构型](proofs/four-point-required-span-difference.zh-CN.md) · [平移交数四定理](proofs/four-point-four-overlaps.zh-CN.md) · [标签差的连通性](proofs/four-point-label-collisions.zh-CN.md) · [固定交数判据的边界](proofs/four-point-label-limits.zh-CN.md) · [最小检测群阶](proofs/four-point-label-order.zh-CN.md)

[中点定理](proofs/four-point-midpoint-all.zh-CN.md) · [有限权重候选](proofs/four-point-finite-candidates.zh-CN.md) · [其他支撑族](proofs/four-point-initial-progression.zh-CN.md) · [间距界](proofs/four-point-gap-bound.zh-CN.md) · [整数均值的例子](proofs/four-point-integer-mean-examples.zh-CN.md) · [半群判据](proofs/four-point-semigroup-boundary.zh-CN.md) · [逐支撑判定](proofs/four-point-fixed-support-decision.zh-CN.md) · [重叠传播](proofs/four-point-overlap-propagation.zh-CN.md) · [全实权重定理](proofs/four-point-totally-real-reflection.zh-CN.md) · [全一段的长度界](proofs/four-point-bounded-one-runs.zh-CN.md) · [重复块与有限判定](proofs/four-point-repeated-cells.zh-CN.md)

</details>

<a name="m005"></a>

<details>
<summary><strong>M005 加权树染色</strong> · 部分已证 · Partially proved</summary>

高至多三的有根树可按层分别选取正奇数细分长度，所得树满足同阶路径比较。若各边独立抽长、同层使用同一有限支撑正奇数分布，则按每次抽样的树阶比较两侧期望。色权不全相等时，非路径基树的两种比较均严格。另有三段层宽的逐树判据，以及适用于任意高度的固定根色比较。[三层细分与三段层宽](proofs/weighted-tree-colorings-three-layers.zh-CN.md) · [任意高度的根树比较](proofs/weighted-tree-colorings-rooted-comparison.zh-CN.md)

任取三种或更多颜色及其正实权，每棵直径至多六的树都满足路径比较。色权不全相等时，每棵非路径树的合法染色总权重都严格大于同阶路径。树阶、顶点度数和同权颜色的重数均可任取。 [直径六及严格取等条件](proofs/weighted-tree-colorings-diameter-six.zh-CN.md) · [奇数阶直径五的证明](proofs/weighted-tree-colorings-diameter-five-all.zh-CN.md)

设两个二分部的大小为 $`a\ge b`$。只要 $`4a\ge5b+2`$，同一结论对任意直径成立。 [二分部大小判据](proofs/weighted-tree-colorings-bipartition.zh-CN.md)

直径至多六的基树若将所有边细分为同一长度，该长度可以是任意正整数。[同长细分](proofs/weighted-tree-colorings-diameter-six.zh-CN.md)

对偶数阶树，若相邻分叉点之间恰有一段为奇长，且这一段包含某条直径的中心边，则在任意不全相等的正色权下，该树的合法染色总权重严格大于同阶路径。[奇连接段反射与深度判据](proofs/weighted-tree-colorings-odd-connector-reflection.zh-CN.md)

颜色数 $`q\ge3`$ 可以任取。对所有正色权，路径是否总使合法染色总权重最小，以及色权不全相等时路径是否为唯一极小树，均可有限判定。若任一命题失败，在原色权及其全部重数下，至多 $`10^{270}`$ 个顶点的树中就有反例。允许另选色盘后，可在同一树阶上界内把实际颜色数也限制在 $`3\le q<10^{292}`$，同权的不同颜色分别计数。两项判定均尚未执行。

[课题导读](proofs/weighted-tree-colorings.zh-CN.md) · [任意颜色数的有限判定](proofs/weighted-tree-colorings-unrestricted-decision.zh-CN.md) · [原色权下的树阶界](proofs/weighted-tree-colorings-same-palette-order.zh-CN.md) · [不同权值数](proofs/weighted-tree-colorings-weight-classes.zh-CN.md) · [奇长路径上的复制与小阶树](proofs/weighted-tree-colorings-odd-path-replication.zh-CN.md)

[有限判定与叶数界](proofs/weighted-tree-colorings-finite-decision.zh-CN.md) · [近两色定理](proofs/weighted-tree-colorings-two-color-boundary.zh-CN.md) · [主导色绝对阈值](proofs/weighted-tree-colorings-dominant-color.zh-CN.md) · [Perron 色权条件](proofs/weighted-tree-colorings-perron.zh-CN.md) · [五种不同权值](proofs/weighted-tree-colorings-five-values.zh-CN.md)

</details>

<a name="m017"></a>

<details>
<summary><strong>M017 棋盘最长蛇形</strong> · 部分已证明 · Partially proved</summary>

<!-- m017-six-begin -->

在 $`n`$ 阶方盘上，记 $`T_n`$ 为共边邻接诱导一条路径时的最大格数，令 $`Q_n=3T_n-2n^2+4n`$。模六余一自 $`n=181`$ 起恒有 $`Q_n=35`$，模六余四自 $`n=112`$ 起恒有 $`Q_n=38`$。$`Q_n`$ 的最终最小周期恰为六，其余四个剩余类的上下界各只差一格。所有 $`n\ge13{,}047`$ 满足 $`T_{n+6}=T_n+8n+16`$。对固定非负亏损 $`d`$，每个指定对称的存在性在 $`n\ge13{,}047+3{,}306d`$ 时每六阶重复。长度恰为 $`T_n-d`$ 的放置数、全等形状数和对称形状数在六个剩余类各有显式公共线性递推。其余四个长度修正值、计数初值和最短计数递推仍待求出。 对 $`n\ge1{,}200{,}000(d+1)`$，可用一个明列的 35 次无重根多项式的 $`20{,}000(d+1)`$ 次幂作为公共消去式。

[模六余四的精确最大格数](proofs/grid-snakes-residue-four.zh-CN.md) · [六相角支出的独立核验](proofs/grid-snakes-phase-anchor-audit.zh-CN.md) · [六步递推的充分起点](proofs/grid-snakes-six-step-sharper.zh-CN.md) · [六步递推的加强起点](proofs/grid-snakes-six-step-onset.zh-CN.md) · [方盘最长格数的六步递推](proofs/grid-snakes-six-step.zh-CN.md) · [三种方盘计数的显式递推](proofs/grid-snakes-square-recurrence.zh-CN.md) · [最短计数递推的阶](proofs/grid-snakes-recurrence-order.zh-CN.md) · [余四类最长形状数的精确增长率](proofs/grid-snakes-growth-four-exact.zh-CN.md) · [最长形状数的不同指数增长率](proofs/grid-snakes-growth-split.zh-CN.md) · [扇区转移谱](proofs/grid-snakes-sector-spectrum.zh-CN.md) · [按余类估计四角上界](proofs/grid-snakes-square-explicit-phase.zh-CN.md) · [偶长度的对称蛇形](proofs/grid-snakes-even-symmetry-exact.zh-CN.md) · [对角反射与方盘最优值](proofs/grid-snakes-diagonal-optimum.zh-CN.md) · [对称蛇形的精确最大格数](proofs/grid-snakes-symmetric-maximum.zh-CN.md)

从 $`n=301`$ 起，每个最长形状均不对称，各有八个放置。从 $`n=589`$ 起，对称蛇的最大格数恰为 $`B_n+2\mathbf{1}_{3\nmid n}`$，其中 $`B_n`$ 为 Beregovsky 的对角下界。最长形状数取 $`n`$ 次根后，模六余一类的极限约为 3.918555，余四类约为 3.460907。[对称性门槛](proofs/grid-snakes-symmetric-peak.zh-CN.md) · [对角反射](proofs/grid-snakes-diagonal-optimum.zh-CN.md) · [偶长度对称蛇](proofs/grid-snakes-even-symmetry-exact.zh-CN.md) · [分余类增长率](proofs/grid-snakes-growth-split.zh-CN.md)

<!-- m017-six-end -->

[三种方盘计数](proofs/grid-snakes-square-counts.zh-CN.md) · [长度周期性的独立证明](proofs/grid-snakes-square-periodicity.zh-CN.md) · [矩形周长项与内部模板](proofs/grid-snakes-second-term.zh-CN.md) · [矩形构造](proofs/grid-snakes-rectangle-construction.zh-CN.md) · [方盘四角改进](proofs/grid-snakes-improved-corners.zh-CN.md)

最长形状数为 $`\exp(\Theta(n))`$。已有证明也给出指定长度形状族的增长界。 [最长形状与对称比例](proofs/grid-snakes-extremal-entropy.zh-CN.md) · [指定长度的形状增长阶](proofs/grid-snakes-bulk-switches.zh-CN.md)

11、12 阶方盘的（最大格数，全等形状数，对称形状数）分别为（77，297，6）和（92，144，0）。固定高度的条带另有独立计数定理，三行结果用到 de Wouters d’Oplinter（2015）的分类。[有限方盘核验](proofs/grid-snakes.zh-CN.md) · [条带定理与方盘对称性](proofs/grid-snakes-strip-counts.zh-CN.md)

</details>

<a name="m019"></a>

<details>
<summary><strong>M019 树的零强制集单峰性</strong> · 部分已证明 · Partially proved</summary>

对至少两点的树，若顶点数 $`n`$ 与叶数 $`L`$ 满足 $`n\ge4L^2-6L-1`$，普通计数弱单峰。所有三臂树及脊点数充分大的毛虫树也弱单峰。一般树的问题仍待解决。

[单峰判据](proofs/zero-forcing-trees/witness-width.zh-CN.md) · [长脊定理](proofs/zero-forcing-trees/long-spines.zh-CN.md) · [四簇有限见证](proofs/zero-forcing-trees/four-cluster-witnesses.zh-CN.md) · [结果与证明](proofs/zero-forcing-trees/README.zh-CN.md)

</details>

<a name="m020-lattice-caps"></a>

<details>
<summary><strong>M020 四维整数格盒中的帽集</strong> · 极限公式和下界已证明 · Proved · 最佳增长阶待定</summary>

八个对角方向给出的下界系数为 $`15\cdot2^{5/3}/16`$。帽容量除以 $`L^{8/3}`$ 的极限等于所有有限盒比值的上确界。

[定理、证明及相关篇目](proofs/general-position-subset-sums/affine-caps.zh-CN.md)

</details>

<a name="m021"></a>

<details>
<summary><strong>M021 凸六边形的外接四边形面积</strong> · 部分已证明 · Partially proved</summary>

最小外接弦四边形面积与六边形面积之比在仿射正六边形处取得严格局部极大值 $`4/3`$。有两对平行边时也有这一锐上界。一般猜想仍开放。若有反例，则在有限个至多四维的代数集合上可找到达到全局最大比的反例。

[平行对角线与等面积族](proofs/hexagon-chord-quadrilaterals/parallel-diagonals.zh-CN.md) · [反例的四维归约](proofs/hexagon-chord-quadrilaterals/counterexample-reduction.zh-CN.md) · [局部极大性与三阶对称](proofs/hexagon-chord-quadrilaterals/local-maximum.zh-CN.md) · [双边线性估计](proofs/hexagon-chord-quadrilaterals/linear-stability.zh-CN.md) · [平行边与交替支撑](proofs/hexagon-chord-quadrilaterals/parallel-sides.zh-CN.md) · [原猜想](https://arxiv.org/html/2610.08168v1#S2)

</details>

<a name="m027"></a>

<details>
<summary><strong>M027 宽度三偏序的交叉乘积</strong> · 部分已证 · Partially proved</summary>

在宽度至多为三的有限偏序集 $`P`$ 中，固定三个互异元素 $`x,y,z`$。用 $`L(v)`$ 表示元素 $`v`$ 在线性扩张 $`L`$ 中的名次。对正整数 $`a,b`$，记 $`F(a,b)`$ 为满足 $`L(y)-L(x)=a`$ 且 $`L(z)-L(y)=b`$ 的线性扩张数。下式是否恒成立？

$`F(a+1,b)\,F(a,b+1) \ge F(a,b)\,F(a+1,b+1)`$

向宽度至多二的偏序并入任意长的独立链，若三个标记均在原偏序，则所有正间距矩形均满足交叉乘积不等式。若至少两个标记在新链上，则原偏序可取任意宽度。两个偏序只在中间标记处拼接时，只要两个端点标记各自在所属部分的名次固定，同一结论便适用于任意宽度。一般宽三问题仍开放。[中间标记拼接定理](proofs/middle-mark-gluing.zh-CN.md) · [三标记均在宽二底偏序的证明](proofs/width-two-base-chain-insertion.zh-CN.md) · [链上标记与固定秩情形](proofs/independent-chain-cross-products.zh-CN.md) · [Chan、Pak 与 Panova 的宽二定理](https://arxiv.org/abs/2104.09009) · [English](README.md#m027)

</details>

<a name="m028"></a>

<details>
<summary><strong>M028 三个方向的空间板覆盖</strong> · 部分已证 · Partially proved</summary>

设三个闭板覆盖三维空间中内部非空的紧凸集 $`K`$。每个闭板是两个平行平面之间含边界的区域。设三个板的单位法向量 $`u_1,u_2,u_3`$ 线性无关，板宽分别为 $`t_1,t_2,t_3`$。用 $`w_K(u)`$ 表示 $`K`$ 在方向 $`u`$ 的直线上的正交投影长度。三个板的相对宽度之和是否总满足下式？

$`\frac{t_1}{w_K(u_1)}+\frac{t_2}{w_K(u_2)}+\frac{t_3}{w_K(u_3)}\ge 1`$

任意有限块板覆盖三维凸体时，相对宽度和至少为 0.7394854882，证明给出了精确的代数常数。对三个线性无关的法向，能否把下界提高到 1 仍待解决。

[通用下界及证明](proofs/m028-spatial-planks.zh-CN.md) · [Bakaev 与 Yehudayoff 的下界](https://arxiv.org/abs/2602.20290) · [English](README.md#m028)

</details>

### 已有定理与反例

<a name="m024"></a>

<details>
<summary><strong>M024 可逆随机游走的首次命中时间</strong> · 已证明 · Proved · <a href="https://github.com/puzi12138/reversible-walk-hitting-times/blob/main/README.zh-CN.md">成果仓</a></summary>

给有限连通简单图的边赋正电导、顶点赋正质量。对任意这样的赋权和任意一对不同的起止点，首次命中时间的分布均无限可分，当且仅当图中每个简单环至多有四条边。条件失效时，取单位顶点质量和正有理电导即可构造反例。

[完整分类与证明](https://github.com/puzi12138/reversible-walk-hitting-times/blob/main/README.zh-CN.md) · [Fill 关于生灭链的论文](https://arxiv.org/abs/0707.4042) · [Miclo 关于吸收时间的论文](https://numdam.org/articles/10.1051/ps:2008037/)

</details>

<a name="m025"></a>

<details>
<summary><strong><a href="https://github.com/puzi12138/enclosing-triangle-stability/blob/main/README.zh-CN.md">M025 用旋转三角形恢复凸体的稳定性</a></strong> · 已证明 · Proved</summary>

固定等腰三角形，在每个转角量取它平移后包住凸体所需的最小尺度。若法向角与 π 的比为部分商有界的无理数，单位圆盘内两凸体在一致数据误差 $`\varepsilon`$ 下，最佳平移对齐后的最坏 Hausdorff 距离为 $`\varepsilon^{2/3}`$ 阶。对任意无理角，相邻的连分数收敛分母给出逐尺度双边界。

[定理与证明](https://github.com/puzi12138/enclosing-triangle-stability/blob/6df0341cb26892dbf2d28ffea9be1b5073193ae1/README.zh-CN.md)

</details>

<a name="m026"></a>

<details>
<summary><strong>M026 单环图上的目标移石</strong> · 已证明 · Proved · <a href="https://github.com/puzi12138/unicyclic-target-pebbling/blob/main/README.zh-CN.md">成果仓</a></summary>

对任意有限连通简单单环图和指定的非负整数需求，结构公式给出从每种初始摆法都能满足需求的最小石子总数。把各棵挂树的供需化为环上的整数余额，还能刻画石子总数最大的全部失败摆法。需求全为零时阈值为零，每种摆法都成功。

[公式与极值摆法的证明](https://github.com/puzi12138/unicyclic-target-pebbling/blob/main/README.zh-CN.md)

</details>

<a name="m001"></a>

<details>
<summary><strong>M001 多标签分配的贪心紧界</strong> · 已证明 · Proved · <a href="https://github.com/puzi12138/k-bp-greedy-ratios/blob/main/README.zh-CN.md">成果仓</a></summary>

固定标签数且各标签的整数容量相同时，在 $`0\le\beta\lt\alpha\lt1`$ 下，有序候选清单给出精确最坏贪心比。有限容量比值以显式 $`O(n^{-1})`$ 误差界逼近等容量极限。三个标签各有三个名额、曲率为 (0.9, 0.2) 时，精确值为 8694/27065。 子模曲率为一时，有理递推给出至少两个标签、任意预定正整数容量的精确最坏比。

[主要结果](https://github.com/puzi12138/k-bp-greedy-ratios/blob/main/README.zh-CN.md) · [有限等容量证明](https://github.com/puzi12138/k-bp-greedy-ratios/blob/070709b141c2bcd1483c07c51fb90217135291d0/proofs/k-bp-finite-branches/finite-branch-index.zh-CN.md) · [指定容量比例](https://github.com/puzi12138/k-bp-greedy-ratios/blob/main/proofs/k-bp-fixed-n-directions/capacity-directions.zh-CN.md) · [曲率一的任意容量公式](https://github.com/puzi12138/k-bp-greedy-ratios/blob/070709b141c2bcd1483c07c51fb90217135291d0/proofs/k-bp-alpha-one-capacities/general.zh-CN.md) · [切换点、精确求值与同比扩容](https://github.com/puzi12138/k-bp-greedy-ratios/blob/070709b141c2bcd1483c07c51fb90217135291d0/proofs/k-bp-alpha-one-followup/REPRODUCE.zh-CN.md)

</details>

<a name="m004"></a>

<details>
<summary><strong>M004 树上共同最优运输</strong> · 已证明 · Proved · <a href="https://github.com/puzi12138/tree-simultaneous-optimal-transport/blob/main/README.zh-CN.md">成果仓</a></summary>

树的最大度数至多为四时，共同实现各对 $W_1$ 距离有精确的子族检验规模，从五度起不存在统一的有限检验规模。

[分类与证明](https://github.com/puzi12138/tree-simultaneous-optimal-transport/blob/main/README.zh-CN.md)

</details>

<a name="m006"></a>

<details>
<summary><strong>M006 半距离球面游走</strong> · 维数分类已证明 · Proved · <a href="https://github.com/puzi12138/half-distance-walk-on-spheres/blob/main/README.zh-CN.md">成果仓</a></summary>

在 2 至 5 维的每个有界 $C^1$ 域中，首次到达边界薄层的步数经归一化后有高斯极限。从 6 维起，每个维数都有反例。

[维数分类与证明](https://github.com/puzi12138/half-distance-walk-on-spheres/blob/main/README.zh-CN.md)

</details>

<a name="m007"></a>

<details>
<summary><strong>M007 重复实验的 Blackwell 支配</strong> · 已证明 · Proved · <a href="https://github.com/puzi12138/sparse-blackwell-dominance/blob/main/README.zh-CN.md">成果仓</a></summary>

两个有限二状态实验共用等比似然比网格且两端相同时，已有判据刻画充分多次独立重复后是否出现 Blackwell 支配。

[判据与证明](https://github.com/puzi12138/sparse-blackwell-dominance/blob/main/README.zh-CN.md)

</details>

<a name="m008"></a>

<details>
<summary><strong>M008 多边形的随机宽度</strong> · 已证明 · Proved · <a href="https://github.com/puzi12138/polygon-width-convex-order/blob/main/README.zh-CN.md">成果仓</a></summary>

固定周长和边数后，存在使均匀随机方向宽度的每一种凸损失期望都最小的凸多边形，当且仅当边数有大于 1 的奇因子。共同最优形恰为 Reinhardt 多边形。

[完整分类与证明](https://github.com/puzi12138/polygon-width-convex-order/blob/main/README.zh-CN.md) · [宽度分布的凸序上下界](proofs/polygon-width-convex-order.zh-CN.md)

</details>

<a name="m009"></a>

<details>
<summary><strong>M009 偶环快慢时钟</strong> · 已证明 · Proved · <a href="https://github.com/puzi12138/alternating-cycle-clocks/blob/main/README.zh-CN.md">成果仓</a></summary>

在快慢指数时钟各半的偶环上，交替布置使随机贪心选点的期望入选数最大。

[证明与证书](https://github.com/puzi12138/alternating-cycle-clocks/blob/main/README.zh-CN.md)

</details>

<a name="m010"></a>

<details>
<summary><strong>M010 二进制单通配符环</strong> · 已证明 · Proved · <a href="https://github.com/puzi12138/binary-single-wildcard-upcycles/blob/main/README.zh-CN.md">成果仓</a></summary>

每窗一个通配符、每词恰匹配一次的二进制环，其大于等于二的可行阶数恰为 $4,8,16,\ldots$。

[分类与构造](https://github.com/puzi12138/binary-single-wildcard-upcycles/blob/main/README.zh-CN.md)

</details>

<a name="m011"></a>

<details>
<summary><strong>M011 排列版 Penney 游戏</strong> · 锐渐近式已证明 · Proved · <a href="https://github.com/puzi12138/permutation-penney-rotation/blob/main/README.zh-CN.md">成果仓</a></summary>

将先手排列模式的末项移到开头作为应对，此策略的最小胜率优势有精确的渐近公式。

[渐近公式与证明](https://github.com/puzi12138/permutation-penney-rotation/blob/main/README.zh-CN.md)

</details>

<a name="m012"></a>

<details>
<summary><strong>M012 有限移位下的首次因数和峰值</strong> · 已证明 · Proved · <a href="https://github.com/puzi12138/divisor-sum-peaks/blob/main/README.zh-CN.md">成果仓</a></summary>

对给定的有限非零移位集 $H$，求得使各 $k+h$ 为正且 $\sigma(k)>t\sigma(k+h)$ 对所有 $h\in H$ 成立的最小正整数 $k$ 的渐近公式。

[渐近定理](https://github.com/puzi12138/divisor-sum-peaks/blob/main/README.zh-CN.md)

</details>

<a name="m013"></a>

<details>
<summary><strong>M013 数位乘积循环</strong> · 精确算法已证明 · Proved · <a href="https://github.com/puzi12138/digit-product-cycles/blob/main/README.zh-CN.md">成果仓</a></summary>

对任意正整数乘数上限，有限图算法都能精确给出可回到自身的最大正整数。已实际算到上限 50。

[归约与核验](proofs/digit-product-cycles.zh-CN.md)

</details>

<a name="m018"></a>

<details>
<summary><strong>M018 连续排列模式的极限频率</strong> · 已证明 · Proved · <a href="https://github.com/puzi12138/consecutive-pattern-frequencies/blob/main/README.zh-CN.md">成果仓</a></summary>

连续回避 123、132、312 时，随机窗口为 213、231、321 的极限概率依次为 1/2、1/2、0。321 窗口总数在奇、偶格点上具有不同权重，共享高斯形状，方差渐近于 $`2n/(\log n)^2`$。

[极限频率](proofs/consecutive-pattern-frequencies/proof.zh-CN.md) · [首项常数](proofs/consecutive-pattern-frequencies/leading-constant.zh-CN.md) · [Lambert W 估计](proofs/consecutive-pattern-frequencies/lambert-estimate.zh-CN.md) · [高斯波动](proofs/consecutive-pattern-frequencies/singleton-fluctuations.zh-CN.md) · [单点段数的局部极限](proofs/consecutive-pattern-frequencies/local-limit.zh-CN.md) · [321 窗口数的局部极限](proofs/consecutive-pattern-frequencies/window-321-local.zh-CN.md) · [奇偶质量余项](proofs/consecutive-pattern-frequencies/parity-remainder.zh-CN.md)

</details>

<a name="m020"></a>

<details>
<summary><strong>M020 三维一般位置向量的子集和</strong> · 已证明 · Proved · <a href="https://github.com/puzi12138/general-position-subset-sums/blob/main/README.zh-CN.md">成果仓</a></summary>

任三线性无关时，不同子集和的最少个数为 $`\Theta(n^5)`$。恰选 $`h`$ 项且 $`n^{1/6}\le h\le\sqrt n`$ 时，最少个数为 $`\Theta(h^3n^{3/2})`$。

[全部子集和](proofs/general-position-subset-sums/proof.zh-CN.md) · [平方根层及以上](proofs/general-position-subset-sums/sparse-layer.zh-CN.md) · [六次根至平方根层](proofs/general-position-subset-sums/sixth-root-layer.zh-CN.md) · [十次根层与四维格点](proofs/general-position-subset-sums/tenth-root-layer.zh-CN.md) · [更薄的层](proofs/general-position-subset-sums/very-thin.zh-CN.md) · [四维格盒帽集](proofs/general-position-subset-sums/grid-capacity.zh-CN.md)

</details>

<a name="m022"></a>

<details>
<summary><strong>M022 整数线上最近前驱树的原点度数</strong> · 已证明 · Proved · K = 1 · <a href="https://github.com/puzi12138/nearest-predecessor-root-degree/blob/main/README.zh-CN.md">成果仓</a></summary>

各整数独立均匀到达，每点连接最近的较早点，等距取左。原点度数 $`D`$ 满足 $`\Pr(D=1+m)\sim B(\sqrt{2}-1)^m`$，其中 $`B>0`$。

已证明 $`K=1`$ 的情形.

[Huang，猜想 4.11](https://arxiv.org/html/2611.29929v1#S4.Thmtheorem11)

</details>

<a name="m023"></a>

<details>
<summary><strong>M023 奇数分拆中的钩长偏差</strong> · 原猜想已否证 · Disproved · <a href="https://github.com/puzi12138/hook-length-bias-odd-partitions/blob/main/README.zh-CN.md">成果仓</a></summary>

在 13 的奇数部件分拆中，钩长为 10 的格子有 5 个，钩长为 11 的格子有 6 个。取 $`(k,n)=(10,13)`$ 即得反例。

[偶数钩长 8 至 20 的精确符号与末次负差界](https://github.com/puzi12138/hook-length-bias-odd-partitions/blob/main/supplement.zh-CN.md) · [末次负差位置的增长阶](https://github.com/puzi12138/hook-length-bias-odd-partitions/blob/main/growth.zh-CN.md) · [Qu–Zang，猜想 1.7（v1）](https://arxiv.org/html/2501.13753v1#S1.Thmthm7)

[归一化奇数差的统一增长](https://github.com/puzi12138/hook-length-bias-odd-partitions/blob/main/increments.zh-CN.md) · [偶数钩长 10 至 384 的全部符号](https://github.com/puzi12138/hook-length-bias-odd-partitions/blob/main/increments-finite.zh-CN.md)

</details>

### 特定情形与构造

<a name="m014"></a>

<details>
<summary><strong>M014 三数和为平方数</strong> · 已证明 · Proved · 五整数情形</summary>

五个互异整数的任意三数和均为平方数时，总和的最小值为 306,618，且取等的集合唯一。

[最小值与证明](proofs/square-triples.zh-CN.md)

</details>

<a name="m015"></a>

<details>
<summary><strong>M015 六格数字方程</strong> · 已证明 · Proved · 唯一性构造 · <a href="https://github.com/puzi12138/unique-six-slot-digit-equation/blob/main/README.zh-CN.md">成果仓</a></summary>

在恰用三种数字的条件下，构造了具有唯一填法的六格方程，其解使用数字 $1,8,9$。

[唯一性证明](proofs/unique-digit-equation.zh-CN.md)

</details>

<a name="m016"></a>

<details>
<summary><strong>M016 用少量数字逼近 $e$</strong> · 误差界已证明 · Proved (error bounds) · 最优性待解</summary>

两个表达式改进了 $e$ 的数字逼近表中的五位和六位条目。

[表达式与误差界](proofs/compound-interest.zh-CN.md)

</details>
