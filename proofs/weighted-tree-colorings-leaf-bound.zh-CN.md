# 加权树染色的叶数界与有限归约

[English](weighted-tree-colorings-leaf-bound.md) · **简体中文**

固定 $`q\ge 3`$ 种颜色，权值 $`w_1,\ldots,w_q`$ 均为正。对树 $`T`$，记

```math
Z_T(w)=\sum_{\sigma\ {\rm proper}}\prod_{v\in V(T)}w_{\sigma(v)}.
```

下面给出固定不等权值下与树阶无关的叶数界、固定权值向量下的有限归约，以及等权点附近的阶数无关邻域。

## 1. 固定权值的叶数界

令

```math
A_{ij}=w_j{\bf 1}_{i\ne j},\qquad
\langle f,h\rangle_w=\sum_iw_if_ih_i.
```

矩阵 $`A`$ 关于这个内积自伴。令 $`\lambda>0`$ 为 Perron 特征值，取正特征向量 $`p`$，使

```math
\sum_iw_ip_i^2=1.
```

定义

```math
P_{ij}=\frac{A_{ij}p_j}{\lambda p_i},\qquad
\pi_i=w_ip_i^2,\qquad
m=\sum_i\pi_i\log p_i,\qquad
g_i=\log p_i-m.
\tag{1}
```

于是 $`P`$ 是以 $`\pi`$ 为可逆平稳分布的 Markov 矩阵，并且 $`\sum_i\pi_i g_i=0`$。

在一棵有根树上生成颜色过程。根颜色服从 $`\pi`$，每个子节点在给定父节点后按 $`P`$ 的对应行独立抽取。每个顶点的边际分布都是 $`\pi`$。直接相乘转移概率得到

```math
\frac{Z_T(w)}{\lambda^{|T|-1}}
=e^{-2m}\,
 {\mathbb E}_T\exp\!\left(\sum_{v\in V(T)}
 (\deg_T(v)-2)g(X_v)\right).
\tag{2}
```

事实上，这个过程给定合法染色 $`\sigma`$ 的概率为

```math
\lambda^{-(|T|-1)}
\prod_{v\in V(T)}w_{\sigma(v)}
\prod_{v\in V(T)}p_{\sigma(v)}^{\,2-\deg_T(v)},
```

概率式中的指数 $`2-\deg_T(v)`$ 合计为 $`2`$。回代式 (2) 时取倒数，指数变为 $`\deg_T(v)-2`$，合计为 $`-2`$。

定义

```math
c_g=\sum_i\pi_i\log\bigl((Pe^{-g})_i\bigr),\qquad
D_g=\log\left(\sum_i\pi_i(Pe^{-g})_i^2\right).
\tag{3}
```

若 $`L`$ 是叶子数，条件于所有非叶点的颜色，并在式 (2) 中先对叶子积分，再使用 Jensen 不等式，得到

```math
\frac{Z_T(w)}{\lambda^{|T|-1}}
\ge e^{-2m}e^{Lc_g}.
\tag{4}
```

非叶点项的均值为零，每个叶子项的均值都是 $`c_g`$。

对 $`n`$ 点路径，式 (2) 中只有两个端点的系数非零。令 $`h=e^{-g}`$，则

```math
{\mathbb E}_{P_n}e^{-g(X_1)-g(X_n)}
=\langle h,P^{\,n-1}h\rangle_\pi.
\tag{5}
```

与 $`A`$ 相似的对称矩阵是

```math
vv^{\mathsf T}-\mathrm{diag}(w),\qquad v_i=\sqrt{w_i}.
```

它在 $`v^\perp`$ 上负定。因此 $`P`$ 除特征值 $`1`$ 外的其他特征值都在 $`[-1,0)`$ 内。对 $`n\ge2`$，每个这样的特征值 $`\theta`$ 都满足 $`\theta^{n-1}\le\theta^2`$。谱定理给出

```math
{\mathbb E}_{P_n}e^{-g(X_1)-g(X_n)}
\le \langle h,P^2h\rangle_\pi
=\sum_i\pi_i(Pe^{-g})_i^2=e^{D_g}.
\tag{6}
```

权值不全相等时，特征方程给出 $`p_i`$ 与 $`(\lambda+w_i)^{-1}`$ 成正比，因此 $`g`$ 非常数。由于 $`q\ge3`$，至少有一行 $`P`$ 对两个不等的 $`g`$ 值赋予正概率。该行使用严格 Jensen，其余各行使用普通 Jensen，得到 $`c_g>0`$。

所以，对每个固定的不全相等正权值向量，

```math
L>\frac{D_g}{c_g}
\quad\Longrightarrow\quad
Z_T(w)>Z_{P_{|T|}}(w).
\tag{7}
```

这个阈值与树阶、臂长和分叉点数量无关。顶点数小于 3 时树本身是路径。

## 2. 固定权值向量的有限归约

设不同权值为 $`a_1,\ldots,a_s`$，重数为 $`m_1,\ldots,m_s`$。在每个权值组内恒定的消息由矩阵

```math
B_{ij}=m_ja_j-\delta_{ij}a_i
\tag{8}
```

传递。其特征多项式为

```math
\det(zI-B)=z^s-\sum_{k=1}^s c_kz^{s-k},
\qquad
c_k=
\sum_{\substack{J\subseteq\{1,\ldots,s\}\\|J|=k}}
\left(\sum_{j\in J}m_j-1\right)\prod_{j\in J}a_j.
\tag{9}
```

这由主子式的秩一行列式更新公式得到。所有 $`c_k`$ 都非负。当 $`s\ge2`$ 时 $`c_2>0`$。当 $`s=2`$ 时，由于 $`q\ge3`$，有 $`c_1>0`$。

压掉非路径树的二度点，固定一条细分段并改变其长度 $`\ell`$，允许 $`\ell=0`$ 表示收缩该段。树的贡献和路径的贡献都是 $`B^\ell`$ 的线性形式，且两边的阶数同步变化。因此

```math
\Delta_\ell
=Z_{T_\ell}(w)-Z_{P_{|T_\ell|}}(w)
=\sum_{k=1}^s c_k\Delta_{\ell-k}
\qquad(\ell\ge s).
\tag{10}
```

树项保留两端的装饰因子， $`B^0`$ 让两端颜色相同，并且只计算一次合并顶点的权值。

缩短或收缩细分段不会增加叶子数。当 $`s\ge3`$ 时，式 (10) 中的 $`k=2`$ 项仍保留正长度细分段和非路径。当 $`s=2`$ 时，由 $`c_1>0`$， $`k=1`$ 项具有这一性质。因此较短非路径实例的严格不等式能沿递推传回，即便另一个缩短实例恰好是路径。

一棵有 $`L`$ 个叶子的树至多有 $`L-2`$ 个分叉点，压掉二度点后至多有 $`2L-3`$ 条极大细分段。取整数

```math
L_0>\frac{D_g}{c_g},\qquad L_0\ge3.
\tag{11}
```

在固定不等权 $`w`$ 下，要建立所有树都满足 $`Z_T(w)\ge Z_{P_{|T|}}(w)`$，只需检查叶子数小于 $`L_0`$ 且每条细分段长度不超过 $`s-1`$ 的有限个非路径骨架。它们的阶数至多为

```math
1+(s-1)(2L_0-5).
\tag{12}
```

若这些约化骨架都严格满足不等式，同一有限列表也足以推出所有非路径都严格满足不等式。这是固定权值向量的有限判据。它本身没有给出所有约化骨架的统一正性证明。

## 3. 等权点附近的阶数无关邻域

把权值缩放到平均值为 $`1`$，令权值趋于相等。记

```math
\sigma^2=\sum_i\pi_i g_i^2,\qquad
\rho=-\frac1{q-1}.
```

矩阵 $`P`$ 的可逆对称形式在零均值子空间上收敛为乘法 $`\rho`$。因此，对所有零均值方向一致地有

```math
\|Pg\|_\pi^2=(\rho^2+o(1))\sigma^2.
\tag{13}
```

写 $`u=Pe^{-g}-1`$，带一致余项的 Taylor 展开给出

```math
c_g=\frac{1-\rho^2+o(1)}2\,\sigma^2,\qquad
D_g=(1+\rho^2+o(1))\,\sigma^2.
\tag{14}
```

这里的一致性来自 $`\|g\|_\infty\to0`$，以及有限维零均值子空间上的对称算子一致收敛。因此

```math
\frac{D_g}{c_g}\longrightarrow
\frac{2(1+\rho^2)}{1-\rho^2}
\le\frac{10}{3}<4.
\tag{15}
```

所以存在一个等权点邻域，去掉等权点后，其中每棵至少有四片叶子的树都严格大于同阶路径。三片叶子的树是蜘蛛，由[并臂恒等式](weighted-tree-colorings-three-colors.zh-CN.md#1-路径消息与并臂)可知，不等权时路径严格极小。于是这个邻域中每棵非路径树都满足

```math
Z_T(w)>Z_{P_{|T|}}(w).
\tag{16}
```

在等权点本身，若所有权值都等于 $`c>0`$，则每棵树都有

```math
Z_T(w)=q(q-1)^{|T|-1}c^{|T|}
```

## 范围

叶数界和有限递推给出严格的结构归约。对任意正权的一般树问题，还需要对每个不同权值数目的有限约化骨架证明正性。
