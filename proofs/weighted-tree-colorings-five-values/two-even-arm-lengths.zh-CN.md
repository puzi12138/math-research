# 相邻双中心树的两类偶长臂与单类奇长臂

[English](two-even-arm-lengths.md) · **简体中文** · [五种权值定理](../weighted-tree-colorings-five-values.zh-CN.md)

设 $`q\ge3`$，颜色 $`i`$ 的权重为 $`w_i>0`$。对任一树 $`T`$，将每个合法染色的各点颜色权相乘，再对所有合法染色求和，所得配分函数记为 $`Z_T`$。记 $`P_n`$ 为 $`n`$ 点路径。

**定理。** 取一条边为两中心的连接边。在第一个中心接上 $`m`$ 条二边臂和 $`p`$ 条四边臂，在第二个中心接上 $`k`$ 条长度均为 $`b`$ 的臂。设 $`m,p\ge0`$、$`k\ge1`$ 为整数，$`b\ge1`$ 为奇数，且所有外臂内部点和末端点互异。所得树 $`T`$ 满足 $`Z_T\ge Z_{P_{|V(T)|}}`$。若权重不全相等，且 $`T`$ 有分叉点，则不等式严格。

## 路径消息与谱分解

令 $`A_{ij}=w_j\mathbf1_{i\ne j}`$。把所有颜色权同时除以 $`A`$ 的 Perron 根，可使新矩阵的 Perron 根为 $`1`$。对同阶树，这一步将配分函数乘以相同的正数。以下使用归一化的权重。记

```math
M_j=A^j\mathbf1,\qquad N_j=\sum_iw_iM_j(i)=Z_{P_{j+1}},
\qquad U=M_2,\qquad W=M_4,\qquad P_i=w_iM_1(i).
```

$`M_j(i)`$ 是固定起点颜色为 $`i`$ 时的 $`j`$ 边路径贡献，省略起点权。矩阵 $`A`$ 关于加权内积 $`\langle f,g\rangle_w=\sum_i w_i f_i g_i`$ 自伴。设 $`v_i=\sqrt{w_i}`$，其对称矩阵形式为 $`vv^\mathsf{T}-\operatorname{diag}(w)`$，在 $`v^\perp`$ 上负定。因而 $`A`$ 的其余 $`q-1`$ 个特征值都为负。又因 $`A^2`$ 的元素全为正，Perron–Frobenius 定理给出每个负特征值 $`\theta`$ 都满足 $`0\lt |\theta|\lt 1`$。

设 $`C`$ 为 $`\mathbf1`$ 在 Perron 特征空间上正交投影的加权平方范数，$`c_\theta`$ 为其在负特征值 $`\theta`$ 的特征空间上的相应平方范数。则

```math
N_j=C+(-1)^jB_j,\qquad B_j=\sum_{\theta\lt 0}c_\theta|\theta|^j. \tag{1}
```

若权重不全相等，$`A\mathbf1`$ 的坐标亦不全相等，故 $`\mathbf1`$ 具有非零负谱投影。此时 $`B_j>0`$ 且严格递减。

## 带负指数的插值点

以下证明，权重不全相等时有

```math
\min\left\{\sum_i P_i\frac{U_i}{W_i},\
           \sum_i P_i\frac{W_i}{U_i}\right\}\lt C. \tag{2}
```

写 $`e=\sum_{i\lt j}w_iw_j`$。由 $`\mathrm{tr} A=0`$，所有负特征值的绝对值按重数相加为 $`1`$。计算 $`\mathrm{tr}(A^2)=2e`$，得

```math
2e=1+\sum_{\theta\lt 0}\theta^2,\qquad \frac12\lt e\lt 1,
```

其中平方和按重数求和。另有

```math
U_i=2e-w_iM_1(i)\in[e,2e],\qquad
\frac{W_i}{U_i}\in[e,2e],\qquad W_i\ge e^2.
```

第一个区间使用 $`w_iM_1(i)=\sum_{j\ne i}w_iw_j\le e`$。第二个区间来自 $`W=A^2U`$ 与 $`U=A^2\mathbf1`$，因此 $`W_i/U_i`$ 是 $`U`$ 各坐标的加权平均。式 (2) 中两和的算术平均记为 $`D`$。由 $`W_i/U_i\in(1/2,2)`$，有

```math
D=N_1+\frac12\sum_i w_i M_1(i)\frac{(U_i-W_i)^2}{U_iW_i}
  \lt \frac54N_1,\qquad N_1=2e. \tag{3}
```

若 $`C\ge 5N_1/4`$，即得 (2)。否则令 $`a_i=w_i/(1+w_i)`$、$`\alpha=\max_i a_i`$。对 Perron 向量 $`f`$，方程 $`Af=f`$ 给出 $`(1+w_i)f_i=\sum_jw_j f_j`$，由此可取 $`f_i=(1+w_i)^{-1}`$，且 $`\sum_i a_i=1`$。因此

```math
C^{-1}=\sum_i \frac{w_i}{(1+w_i)^2}
=1-\sum_i a_i^2,\qquad
\frac{\sum_i w_i}{C}
=\left(\sum_i\frac{a_i}{1-a_i}\right)(1-\sum_i a_i^2)
\le \frac{1-\alpha^2}{1-\alpha}\le 2.
```

在 $`C\lt 5N_1/4`$ 的情形，$`\sum_i w_i\le 2C\lt 5e`$，故

```math
\frac{M_1(i)}{2U_iW_i}\lt \frac{5}{2e^2}\le10.
```

由谱分解，写 $`t=|\theta|`$，可得

```math
\|U-W\|_w^2=\sum_{\theta\lt 0}c_\theta t^4(1-t^2)^2
            \lt \frac{B_1}{10}.
```

这里 $`t^3(1-t^2)^2`$ 在 $`0\le t\le1`$ 上的最大值为
$`(3/7)^{3/2}(4/7)^2\lt 1/10`$，在 $`t^2=3/7`$ 处取到。故 (3) 中的增量严格小于 $`B_1=C-N_1`$。此时 $`D\lt C`$。第一种情形也有 $`D\lt C`$，故 (2) 成立。

## 从蜘蛛树作凸性外推

设权重不全相等。对任意实数 $`x,y,z`$，定义

```math
\Phi(x,y,z)=\sum_{i\ne j}w_iw_jU_i^xW_i^y M_b(j)^z.
```

非负整数坐标对应实际臂数。$`\log\Phi`$ 在整个 $`\mathbb R^3`$ 上为凸函数，这是 Hölder 不等式对同一和式的两个参数点的直接应用。三个点 $`(0,0,0),(1,0,0),(0,1,0)`$ 分别对应 $`1,3,5`$ 边路径，由 (1) 其值均严格小于 $`C`$。由 (2)，$`(1,-1,0),(-1,1,0)`$ 中至少有一点的函数值也严格小于 $`C`$。

若 $`k=1`$，第二个中心为二度点，所得即蜘蛛树或路径，结论由单分叉树的并臂比较给出。设 $`k\ge2`$。寻找整数 $`0\le h_2\le m`$、$`0\le h_4\le p`$，使

```math
(h_2,h_4,1)=\left(1-\frac1k\right)(s_2,s_4,0)+\frac1k(m,p,k),\qquad
(s_2,s_4)=\left(\frac{kh_2-m}{k-1},\frac{kh_4-p}{k-1}\right), \tag{4}
```

且 $`\Phi(s_2,s_4,0)\lt C`$。先令 $`h_2=\lceil m/k\rceil`$、$`h_4=\lceil p/k\rceil`$。若 $`kh_2-m+kh_4-p\le k-1`$，则 $`s_2,s_4\ge0`$ 且 $`s_2+s_4\le1`$。点 $`(s_2,s_4,0)`$ 属于上述三个奇边数路径点的凸包。

若两项取整差之和超过 $`k-1`$，则余数 $`a=m\bmod k`$、$`d=p\bmod k`$ 均至少为 $`1`$，且 $`a+d\le k`$。此时按 (2) 选取一种取整方向。

- 若 $`\Phi(-1,1,0)\lt C`$，令 $`h_2=\lfloor m/k\rfloor`$、$`h_4=\lceil p/k\rceil`$。由 $`s_2=-a/(k-1)`$、$`s_4=(k-d)/(k-1)`$ 得 $`0\le -s_2\le s_4\le1`$。于是 $`(s_2,s_4,0)`$ 是 $`(0,0,0),(0,1,0),(-1,1,0)`$ 的凸组合，系数依次为 $`1-s_4,s_4+s_2,-s_2`$。
- 若 $`\Phi(1,-1,0)\lt C`$，令 $`h_2=\lceil m/k\rceil`$、$`h_4=\lfloor p/k\rfloor`$。同理 $`0\le -s_4\le s_2\le1`$，且 $`(s_2,s_4,0)`$ 是 $`(0,0,0),(1,0,0),(1,-1,0)`$ 的凸组合，系数依次为 $`1-s_2,s_2+s_4,-s_4`$。

各情形中，凸性均给出 $`\Phi(s_2,s_4,0)\lt C`$。点 $`(h_2,h_4,1)`$ 对应有 $`j=1+2h_2+4h_4+b`$ 条边的蜘蛛树或路径。$`b`$ 为奇数，故 $`j`$ 为偶数。对单分叉树的比较和式 (1) 给出 $`\Phi(h_2,h_4,1)\ge N_j>C`$。由 (4) 得

```math
\Phi(m,p,k)\ge
\Phi(h_2,h_4,1)
\left(\frac{\Phi(h_2,h_4,1)}{\Phi(s_2,s_4,0)}\right)^{k-1}>N_j .
```

原树边数为 $`r=1+2m+4p+bk>j`$。若 $`r`$ 为偶数，则 $`N_r\lt N_j`$。若 $`r`$ 为奇数，则 $`N_r\lt C\lt N_j`$。两种情形均得 $`Z_T>Z_{P_{r+1}}`$。恢复原权重时，比较不变。若所有颜色权都为 $`c`$，每棵 $`n`$ 点树的配分函数均为 $`q(q-1)^{n-1}c^n`$。

[单分叉树的并臂比较](../weighted-tree-colorings-four-values.zh-CN.md#1-路径消息与并臂)
