# 任意奇数桥长下外臂长度重复的双分叉树

[English](weighted-tree-colorings-endpoint-association.md) · **简体中文**

设有 $`q\ge3`$ 种颜色，颜色 $`i`$ 的权重 $`w_i`$ 为正实数。对树 $`T`$，记

```math
Z_T(w)=\sum_{\sigma\ \mathrm{proper}}\prod_{v\in V(T)}w_{\sigma(v)},
```

其中求和遍历每条边两端颜色不同的染色。

**定理。** 设树 $`T`$ 恰有两个度数至少为三的分叉点，两点之间的连接路径长为奇数 $`d`$。从分叉点出发到叶子且不经过连接路径上任何边的路径称为外臂。所有长度均按边数计算。对每种出现的外臂长度 $`b`$，记 $`h_b`$ 为它在两端合计出现的次数。若每个 $`h_b\ge2`$ 且外臂总长度 $`S=\sum_b b h_b`$ 为偶数，则

```math
Z_T(w)\ge Z_{P_n}(w),\qquad n=1+d+S.
```

当且仅当所有颜色权重相等时取等。同一长度的臂可以全部在同一个分叉点。例如，两端的外臂长度可以分别为 $`(1,1)`$ 和 $`(2,2,2)`$，两分叉点之间的距离可取任意正奇数。

奇偶条件保证整棵树的边数为奇数。结论将已有的等臂定理与相邻双中心的多臂长结论推广到任意奇数距离和多种臂长。颜色权重取正整数时，这也是完全多部目标图的树同态极值问题的一个情形。[等臂和相邻中心的早期证明](weighted-tree-colorings-equal-arms.zh-CN.md) · [Galvin 等人的问题 6.4](https://arxiv.org/html/2512.23828v1#S6)

## 1. 转移矩阵与路径配分函数

记 $`w=(w_1,\ldots,w_q)^{\mathsf T}`$，令 $`W=\mathrm{diag}(w_1,\ldots,w_q)`$、$`A_{ij}=w_j\mathbf 1_{\{i\ne j\}}`$，记 $`\mathbf 1`$ 为全一向量，令 $`M_b=A^b\mathbf 1`$。当分叉点颜色为 $`i`$ 时，一条长度为 $`b`$ 的臂贡献 $`M_b(i)`$，其中不计分叉点本身的权重。细致平衡 $`w_i A_{ij}=w_j A_{ji}`$ 使 $`A`$ 在下列加权内积中自伴。$`r`$ 边路径的合法染色权重和记为 $`L_r`$。

```math
\langle f,g\rangle_w=\sum_i w_i f_i g_i,\qquad
L_r=\langle \mathbf 1,A^r\mathbf 1\rangle_w=Z_{P_{r+1}}(w).
```

按 $`w_1\le\cdots\le w_q`$ 排列颜色，等权时任意定序。每个 $`M_b`$ 都随该顺序非增。具体地说，对于 $`w_i\ge w_j`$，从 $`M_0=\mathbf 1`$ 出发可以同时归纳证明 $`M_b(i)\le M_b(j)`$ 与 $`w_iM_b(i)\ge w_jM_b(j)`$。归纳所用恒等式为

```math
\begin{aligned}
M_{b+1}(i)-M_{b+1}(j)
&=w_jM_b(j)-w_iM_b(i),\\[0pt]
w_iM_{b+1}(i)-w_jM_{b+1}(j)
&=(w_i-w_j)\sum_{k\ne i,j}w_kM_b(k)
+w_iw_j\bigl(M_b(j)-M_b(i)\bigr).
\end{aligned}
```

对称矩阵 $`R=W^{1/2}AW^{-1/2}`$ 与 $`\mathbf 1\mathbf 1^{\mathsf T}-I`$ 合同。后者恰有一个正特征值和 $`q-1`$ 个负特征值，所以 $`A`$ 有一个正特征值 $`\lambda`$，其余特征值均严格为负。当 $`q\ge3`$ 时，$`A^2`$ 逐项为正。连接两个不同颜色的两步转移可以经过第三色，返回起点颜色的两步转移可以经过其他任一色。由 Perron–Frobenius 定理，每个负特征值 $`\theta`$ 都满足 $`|\theta|<\lambda`$。

## 2. 排序后端点颜色的正关联

令 $`(I,J)`$ 为按染色权重抽取的连接路径两端颜色，其有序分布为 $`\pi(i,j)=w_i(A^d)_{ij}/L_d`$。细致平衡保证 $`\pi`$ 对称。以下证明，排序颜色对 $`(\min(I,J),\max(I,J))`$ 的两个逐坐标非增函数 $`f,g`$ 的协方差非负。

使用对称矩阵 $`K=A^dW^{-1}`$。排序状态 $`(i,j)`$（$`i\le j`$）的未归一化质量为 $`m_{ij}=(2-\mathbf 1_{\{i=j\}})w_iw_j K_{ij}`$。对角状态有一个方向，每个非对角状态有两个方向。

### 四个不同的指标

对 $`\alpha<\beta<\gamma<\delta`$，所需的不等式为

```math
K_{\alpha\delta}K_{\beta\gamma}
\le K_{\alpha\beta}K_{\gamma\delta}+K_{\alpha\gamma}K_{\beta\delta}.
```

记 $`e_r(w)`$ 为颜色权重的 $`r`$ 次初等对称多项式。由 $`A=\mathbf 1 w^{\mathsf T}-W`$ 可知，$`I-zA`$ 是对角矩阵 $`I+zW`$ 的秩一扰动。对逆矩阵的非对角项 $`(i,j)`$ 取 $`z^d`$ 的系数再除以 $`w_j`$，得到

```math
K_{ij}
=[z^{d-1}]\frac{\prod_{h\ne i,j}(1+w_hz)}
{1-\sum_{r=2}^q(r-1)e_r(w)z^r}.
```

秩一求逆给出的非对角项为 $`zw_j/((1+w_i z)(1+w_j z)(1-\sum_h zw_h/(1+w_hz)))`$。将分母的最后一个因子乘以 $`\prod_h(1+w_hz)`$ 得到 $`1-\sum_{r=2}^q(r-1)e_r(w)z^r`$。这个多项式的形式幂级数倒数的系数都非负。

固定这四个指标。任取其中两个，记另两个的权重为 $`s,t`$。对应矩阵元为 $`Q(s,t)=u+v(s+t)+p st`$，其中 $`u,v,p\ge0`$ 对这六对指标相同。它们依次是上式中从分子删去这四个颜色因子后所得级数的 $`d-1,d-2,d-3`$ 次系数，负次数的系数取零。将四个权重依次记为 $`a\le b\le c\le e`$。展开

```math
Q(a,b)Q(c,e)+Q(a,c)Q(b,e)-Q(a,e)Q(b,c)
```

可得 $`u^2,uv,up,v^2,vp,p^2`$ 的系数依次为

```math
1,\quad a+b+c+e,\quad (e-b)(c-a)+ac+be,\quad
2(ae+bc),\quad abc+abe+ace+bce,\quad abce .
```

所有系数均非负，故所需不等式成立。四个不同指标对应的颜色可以具有相等权重。

### 中间两个指标重合

对 $`\alpha<\beta<\delta`$，所需的不等式为

```math
K_{\alpha\delta}K_{\beta\beta}\le 2K_{\alpha\beta}K_{\beta\delta}.
```

若 $`K_{\beta\beta}=0`$，右侧因子非负，故不等式成立。其余情形下，$`K_{\beta\beta}`$ 在 $`K`$ 中的 Schur 补为负半定。这是因为 $`K=W^{-1/2}R^dW^{-1/2}`$ 与 $`R^d`$ 合同。由于 $`d`$ 为奇数，$`R^d`$ 恰有一个正特征值，而正的主元 $`K_{\beta\beta}`$ 已占据一个正方向。在 Schur 补的相反数上应用 Cauchy–Schwarz 不等式，得到

```math
\begin{aligned}
K_{\alpha\delta}K_{\beta\beta}
&\le K_{\alpha\beta}K_{\beta\delta}
+\sqrt{(K_{\alpha\beta}^2-K_{\alpha\alpha}K_{\beta\beta})
(K_{\beta\delta}^2-K_{\delta\delta}K_{\beta\beta})}\\[0pt]
&\le 2K_{\alpha\beta}K_{\beta\delta}.
\end{aligned}
```

最后一步使用 $`K`$ 逐项非负。

### 协方差

设 $`u,v`$ 为不同的排序状态。无序对 $`\{u,v\}`$ 给 $`\mathrm{Cov}(f,g)`$ 的贡献为

```math
\frac{m_um_v}{L_d^2}(f(u)-f(v))(g(u)-g(v)).
```

按两个状态中的四个颜色指标构成的多重集分组。出现负贡献要求两状态在坐标序下不可比较。每组只有 $`(\alpha,\delta)`$ 与 $`(\beta,\gamma)`$ 的配对可能产生负贡献，其中 $`\alpha<\beta\le\gamma<\delta`$。四个指标互异时，另两种配对为 $`((\alpha,\beta),(\gamma,\delta))`$ 和 $`((\alpha,\gamma),(\beta,\delta))`$。在每种配对中，较低状态逐坐标不超过那两个不可比较的状态，较高状态逐坐标不小于它们。因此两个非增函数的差值乘积都至少等于负项差值乘积的绝对值。第一个核不等式保证两种可比较配对的质量乘积之和不小于不可比较配对的质量乘积。若 $`\beta=\gamma`$，由第二个核不等式，唯一可比较配对 $`((\alpha,\beta),(\beta,\delta))`$ 已足够。它的两个状态各有两个方向，而 $`(\beta,\beta)`$ 只有一个方向。故每组贡献和均非负，正关联得证。

## 3. 与同阶路径比较

令 $`t_b=h_b/2\ge1`$、$`Y_b=M_b(I)M_b(J)`$。固定端点颜色，交换两端外臂的配置并取算术平均，再用算术–几何平均不等式。无论长 $`b`$ 的臂如何分布于两端，这一几何平均都从长 $`b`$ 的臂中得到因子 $`Y_b^{t_b}`$。各个 $`Y_b^{t_b}`$ 及其乘积均为正，并且随排序颜色对的两个坐标分别非增。反复应用正关联，再用 Jensen 不等式，得到

```math
\begin{aligned}
\frac{Z_T(w)}{L_d}
&\ge \mathbb E_\pi\!\left[\prod_b Y_b^{t_b}\right]
\ge \prod_b \mathbb E_\pi[Y_b^{t_b}]
\ge \prod_b \left(\frac{L_{d+2b}}{L_d}\right)^{t_b},\\[0pt]
\mathbb E_\pi Y_b
&=\frac{\langle A^b\mathbf 1,A^d A^b\mathbf 1\rangle_w}{L_d}
=\frac{L_{d+2b}}{L_d}.
\end{aligned}
```

对 $`A`$ 的每个特征值 $`\theta`$，记 $`c_\theta`$ 为 $`\mathbf 1`$ 在相应特征子空间上的加权正交投影的平方范数。对实数 $`x\ge0`$，令

```math
H(x)=\lambda c_\lambda-\sum_{\theta\lt 0}|\theta|c_\theta
\left(\frac{\theta^2}{\lambda^2}\right)^x.
```

谱展开给出 $`L_{2j+1}=\lambda^{2j}H(j)`$（整数 $`j\ge0`$）。各底数均在 $`(0,1)`$ 中，所以 $`H`$ 非减且为凹函数，并满足 $`H(x)\ge H(0)=L_1>0`$。因此 $`G(x)=2x\log\lambda+\log H(x)`$ 是 $`\log L_{2j+1}`$ 的凹插值。权重不全相等时，$`A`$ 的行和有差异，因而 $`\mathbf 1`$ 在至少一个负特征空间上的投影非零。相应的 $`c_\theta>0`$ 使 $`H`$ 与 $`G`$ 均严格凹。

令 $`s=(d-1)/2`$、$`B=S/2=\sum_b t_b b`$，两者均为整数。任一出现的长度 $`b`$ 均满足 $`0<b<B`$。若还有其他长度，对 $`B`$ 的贡献为正。若所有臂同长，则至少有四条臂。由凹性可得

```math
G(s+b)-G(s)\ge\frac bB\bigl(G(s+B)-G(s)\bigr).
```

各式乘以 $`t_b`$ 后求和，再取指数，得到

```math
\prod_b\left(\frac{L_{d+2b}}{L_d}\right)^{t_b}
\ge \frac{L_{d+S}}{L_d}.
```

由于 $`L_{d+S}=Z_{P_n}(w)`$，定理得证。权重不全相等时，凹性比较给出严格不等式。若所有颜色的权重均为 $`c`$，每棵 $`n`$ 点树的值均为 $`c^n q(q-1)^{n-1}`$，因为根的颜色有 $`q`$ 种选法，其余每个点在父点颜色确定后均有 $`q-1`$ 种选法。
