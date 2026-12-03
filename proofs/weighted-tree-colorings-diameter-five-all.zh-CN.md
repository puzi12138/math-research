# 直径至多五的全部树均以同阶路径为极小

[English](weighted-tree-colorings-diameter-five-all.md) · **简体中文** · [课题导读](weighted-tree-colorings.zh-CN.md) · [直径六定理](weighted-tree-colorings-diameter-six.zh-CN.md)

给 $`q\ge3`$ 个实际颜色赋予正权 $`w_1,\ldots,w_q`$。每个相邻点异色的染色以各顶点颜色权值之积为权，记在树 $`T`$ 上的总和为 $`Z_T`$。

**定理。** 每棵直径至多五的树 $`T`$ 均满足 $`Z_T\ge Z_{P_{|T|}}`$。权值不全相等时，非路径树严格大于同阶路径。颜色数、同一权值的重数、树阶与顶点度数均可任取。

本稿解决奇数阶直径五的全部树。先对两个任意非负整数指数证明标量不等式，再沿中央边将其用于原树。其余直径与奇偶情形已有独立证明。[直径至多四](weighted-tree-colorings-diameter.zh-CN.md#一直径至多四的树及其中心) · [偶数阶直径五](weighted-tree-colorings-diameter.zh-CN.md#四直径为五且阶数为偶数)

## 路径消息的分解

以 $`A_{ij}=w_j{\bf1}_{i\ne j}`$ 的 Perron 根除所有色权，下文的 $`w,A`$ 均取归一化值。树与同阶路径的配分函数乘上同一因子。记

```math
\begin{aligned}
 &\int f=\sum_i w_i f_i,\quad \langle f,k\rangle=\int f k,
 \\[0pt] &M_j=A^j{\bf1},\quad N_j=\int M_j,
 \\[0pt] &g=M_1,\quad U=M_2,\quad V=M_3 .
\end{aligned}
```

$`N_j`$ 的下标是路径的边数。向量乘除与幂运算均逐色进行。设 $`p_i=(1+w_i)^{-1}`$。Perron 方程给出 $`Ap=p,\ \int p=1`$。令 $`C=(\int p^2)^{-1}`$。向量 $`f`$ 在 Perron 特征直线上的正交投影的范数平方为 $`C(\int p f)^2`$。

矩阵 $`A`$ 在上述内积下自伴，其对称表示合同于 $`{\bf1}{\bf1}^{\mathsf T}-I`$，且 $`A^2`$ 的元素均正。因此除 1 外的特征值均可写成 $`-t`$，其中 $`0\lt t\lt 1`$。由零迹，计入重数时 $`\sum t=1`$。将同一特征值的投影合并后，有

```math
N_j=C+(-1)^j\sum_t b_t t^j,\qquad b_t\ge0 .
```

非等权时 $`A{\bf1}`$ 非常，至少一个 $`b_t\gt 0`$。于是奇数下标的路径矩严格小于 $`C`$，偶数下标的路径矩在 $`C`$ 上方严格递减。

用 $`e_j`$ 表示所有实际色权的第 $`j`$ 个基本对称多项式，设

**(1)**

```math
\begin{aligned}
 &c=e_2=\tfrac12\mathrm{tr}(A^2),
 \\[0pt] &R=\frac{V-cg}{1-c},
 \\[0pt] &Y=V/g=c+(1-c)R/g .
\end{aligned}
```

因为 $`2c=1+\sum t^2`$，故每个负特征值满足 $`t^2\lt c\lt 1`$。其中上界用了至少两个正的特征值模长之和为 1。写 $`W=\sum_i w_i`$，递推给出 $`g_i=W-w_i,\ U_i=2c-w_i g_i,\ N_2=Wc+3e_3,\ V_i=N_2-w_iU_i`$。逐项化简得到

```math
V_i-cg_i=2e_3+e_3(w_{\ne i})\gt 0 .
```

因此 $`R`$ 为正，且随色权非增。消息 $`g,U`$ 也具有此顺序。若 $`w_i\gt w_j`$，则 $`U_j-U_i=(w_i-w_j)(W-w_i-w_j)\gt 0`$。向量 $`R`$ 由 $`A`$ 的一个多项式作用于 $`{\bf1}`$ 得到。该多项式在 Perron 根处等于 1，在每个 $`-t`$ 处等于

**(2)**

```math
r(t)=\frac{t(c-t^2)}{1-c}\gt 0 .
```

特别地，$`\int pR=\int pU=1`$。非等权时有

**(3)**

```math
\begin{aligned}
 &S_0=\int gR=C-\sum_t b_t t r(t)\lt C,
 \\[0pt] &\int VR=C-\sum_t b_t t^3 r(t)\lt C .
\end{aligned}
```

详细平衡给出以下恒等式，对 $`a\ge0`$ 均成立：

**(4)**

```math
\int M_a f k-\langle f,A^a k\rangle
 =\tfrac12\sum_{i,j} w_i(A^a)_{ij}(f_i-f_j)(k_i-k_j).
```

两向量同序或 $`f=k`$ 时，右端非负。令 $`k=M_b`$，即可在保留反序测试消息的同时将长 $`a,b`$ 的两臂并成长 $`a+b`$ 的一臂。每个 $`M_b`$ 都随色权非增。用 $`A`$ 的逐坐标递推可归纳证明，$`M_b(i)`$ 与 $`w_i`$ 反序，而 $`w_iM_b(i)`$ 与 $`w_i`$ 同序；当 $`b\ge1,\ w_i\gt w_j`$ 时两种顺序均严格。于是非路径蜘蛛严格大于同阶路径：每次并臂保留至少一条正长度的其他臂，其消息及 $`M_b`$ 在异权颜色对上都严格有序，该对在 $`A^a`$ 中有正的非对角元。[蜘蛛定理证明](weighted-tree-colorings-branch-parity.zh-CN.md#2-合并末端臂)

## 三次及更高次项

对整数 $`h\ge0,\ k\ge3`$，我们证明

**(5)**

```math
\int U^hR^k g^{2-k}\ge C .
```

以下取非等权。令 $`L=\int pUR`$。在概率测度 $`w_i p_i`$ 下，$`U,R`$ 同序且各自的均值为 1，故 $`L\ge1`$。

先比较 $`S_1=\int gUR`$ 与 $`CL^2`$。向量 $`H=2Cp-g`$ 随色权非增。事实上，记 $`d_i=w_i/(1+w_i)`$，则 $`\sum d_i=1,\ C^{-1}=1-\sum d_i^2`$，且对 $`i\ne j`$ 有

```math
2(1-d_i)(1-d_j)-1/C=(1-d_i-d_j)^2+\sum_{\ell\ne i,j}d_\ell^2\gt 0 .
```

当 $`w_i\gt w_j`$ 时，$`H_j-H_i=(w_i-w_j)(2C/[(1+w_i)(1+w_j)]-1)\gt 0`$。式 (4) 取 $`a=2,\ f=H,\ k=R`$，得到

```math
2CL-S_1=\int UHR\ge\langle H,A^2 R\rangle
                    =2C-\int VR\gt C .
```

因此 $`S_1\lt C(2L-1)\le CL^2`$。对任意 $`0\le b\le1`$，由 Hölder 与 (3) 有

**(6)**

```math
\int gR U^b\le S_0^{1-b}S_1^b\lt CL^2 .
```

对每个整数 $`a\ge2`$，$`J_a=\int U^aR^2`$ 满足 $`J_a\ge CL^2`$。保留 $`(UR)^2`$，依 (4) 将另外 $`a-2`$ 条长度二的臂合并，即得 $`J_a\ge\int M_{2a-4}(UR)^2`$，其中 $`a=2,3`$ 也成立。再于 (4) 取 $`f=k=UR`$，并在半正定 $`A^{2a-4}`$ 的二次型中保留 Perron 项，得到所需下界。

若 $`s=h/(k-1)\gt 1`$，令 $`a=\lceil s\rceil\ge2`$，$`b=((k-1)a-h)/(k-2)`$。由整数取整，$`0\le b\le1`$。Hölder 不等式给出

**(7)**

```math
\int U^hR^k g^{2-k}\ge
         \frac{J_a^{\,k-1}}{(\int gR U^b)^{\,k-2}}\gt C ,
```

其中使用了 (6) 与 $`CL^2\ge C`$。

若 $`0\le s=h/(k-1)\le1`$，采用可逆马尔可夫矩阵 $`K_{ij}=A_{ij}p_j/p_i`$，其平稳分布为 $`\pi_i=Cw_i p_i^2`$。设 $`f=1/p`$，则 $`U=K^2 f/f`$。在每行对倒数取 Jensen，不等式再用可逆性得到

```math
\begin{aligned}
 \mathbb E_\pi U^{-1}&=\mathbb E_\pi\frac{f}{K^2f}
 \\[0pt] &\le\mathbb E_\pi\big[fK(1/Kf)\big]
 \\[0pt] &=\mathbb E_\pi\big[(Kf)(1/Kf)\big]=1 .
\end{aligned}
```

由 $`x^s`$ 的凹性，$`\mathbb E_\pi U^{-s}\le1`$。Cauchy–Schwarz 给出 $`\int U^sR^2\ge(\int pR)^2/\int p^2U^{-s}\ge C`$。此时沿用 (7) 的 Hölder 不等式，分子为 $`(\int U^sR^2)^{k-1}`$，分母为 $`S_0^{k-2}\lt C^{k-2}`$。这就证明了 (5)，且非等权时一律严格。

## 任意指数与同阶路径

对任意整数 $`h,z\ge0`$，有

**(8)**

```math
F(h,z)=\int g^2U^hY^z\ge N_{e+2z},\qquad e=2+2h .
```

依 (1) 作二项展开，令 $`p_k=\binom zk c^{z-k}(1-c)^k,\ 0\le k\le z`$。各系数为正且和为 1。对应各项为 $`I_k=\int U^hR^k g^{2-k}`$。当 $`k\ge3`$ 时，(5) 支付其 Perron 常数 $`C`$。前三项满足

**(9)**

```math
\begin{aligned}
 I_0&\ge N_e,
 \\[0pt] I_1&\ge\langle R,M_{2h+1}\rangle,
 \\[0pt] I_2&\ge\langle R,A^{2h}R\rangle .
\end{aligned}
```

第一行是有两条长一臂与 $`h`$ 条长二臂的蜘蛛树。第二行保留 $`R`$，将各路径臂并合。第三行保留 $`R^2`$，并合长度二的臂后，在 (4) 中令两个向量同为 $`R`$。当 $`h=0`$ 时三行均为等式。

对于一个有非零投影的特征值 $`-t`$，令 $`u=(c-t^2)/(1-c)`$。依 (2)，式 (9) 三个右端中 $`b_t`$ 的系数依次为 $`t^e,-t^e u,t^e u^2`$。当 $`z\ge2`$ 时，在区间 $`[t^2,c]`$ 上对函数 $`x^z`$ 在 $`c`$ 端点作 Taylor 展开得到

**(10)**

```math
\begin{aligned}
 (t^2)^z &\le c^z-zc^{z-1}(c-t^2)+\tbinom z2 c^{z-2}(c-t^2)^2
 \\[0pt] &=p_0-p_1u+p_2u^2 .
\end{aligned}
```

$`z=2`$ 时为等式；$`z\ge3`$ 时三阶导数非负，而增量 $`t^2-c`$ 为负。$`z=0,1`$ 时保留相应项，使用常数或一次展开的等式。将 (10) 乘 $`b_t t^e`$ 后对各 $`t`$ 求和，再加上 $`C\sum p_k=C`$，即证 (8)。非等权且 $`h\ge1`$ 时，非路径蜘蛛给出 $`I_0\gt N_e`$。当 $`z\ge3`$ 时，(5) 给出 $`p_3 I_3\gt p_3C`$。故 (8) 在 $`h\ge1`$ 或 $`z\ge3`$ 时严格。

## 中央边两端的计数

考虑奇数阶、直径五的树。中央边两端各有 $`r,s`$ 个外部一层邻点，分别共有 $`P,Q`$ 个外部二层顶点。这四个数均正。选定方向使两部大小的奇数差 $`D=r-s-P+Q\gt 0`$。记 $`n=2+r+s+P+Q`$，并令 $`\Phi(\alpha,\beta,\gamma)=\int g^\alpha U^\beta V^\gamma`$。

有 $`j`$ 个叶子子节点的外邻点给出的消息为 $`A(g^j)`$。将 $`A`$ 的每一行除以行和 $`g_i`$，行内用 Jensen 得 $`A(g^j)\ge U^j g^{1-j}`$，在 $`j=0`$ 时也成立。对行内期望 $`E_i`$，有

```math
E_i[U^Q g^{s-Q}]\ge(E_iU)^Q(E_i g)^{s-Q}.
```

若 $`Q\le s`$，由同序正关联与 Jensen 即得。若 $`Q\gt s`$，先由 Hölder 得到 $`(E_i U^{Q/(Q-s+1)})^{Q-s+1}/(E_i g)^{Q-s}`$，再用 $`Q/(Q-s+1)\ge1`$。代入 $`E_iU=V_i/g_i,\ E_i g=U_i/g_i`$ 并乘上左端各分支贡献，即有

**(11)**

```math
Z_T\ge\Phi(1+D-Q,r-D,Q).
```

取 $`h=\lceil r/D\rceil-1,\ z=\lceil Q/D\rceil`$。若 $`D=1`$，(11) 的右端等于 $`F(h,z)`$，同阶路径值为 $`N_{2+2h+2z}`$。若同时有 $`h=0,\ z\le2`$，四个计数都正迫使 $`(r,s,P,Q)=(1,1,1,2)`$，原树是非路径蜘蛛。其余情形由 (8) 得到严格比较。

若 $`D\gt 1`$，设 $`b=(Dh-r+D)/(D-1)`$，$`d=(Dz-Q)/(D-1)`$。整数取整给 $`b,d\in[0,1]`$，且

```math
(2-z,h,z)=D^{-1}(1+D-Q,r-D,Q)+(1-D^{-1})(1-d,b,d).
```

由 Hölder，$`\log\Phi`$ 是凸函数。取 $`b,d\in\{0,1\}`$ 的四个角点时，$`\Phi(1-d,b,d)`$ 依次取奇数边路径矩 $`N_1,N_3,N_3,N_5`$ 中的对应值，均严格小于 $`C`$。另一方面 $`\Phi(2-z,h,z)=F(h,z)\ge N_{2+2h+2z}\gt C`$。于是 (11) 的右端严格大于 $`F(h,z)`$。将边数的线性函数 $`(\alpha,\beta,\gamma)\mapsto\alpha+2\beta+3\gamma`$ 作用于上式，可知 $`2+2h+2z`$ 是 $`n-1\ge6`$ 和某个至多五的数的严格凸组合。由于 $`n-1`$ 和 $`2+2h+2z`$ 都是偶数，偶矩严格递减给出 $`Z_T\gt N_{n-1}`$。奇数阶情形证毕。所有色权同为 $`c_0`$ 时，任一 $`n`$ 点树都有 $`Z_T=q(q-1)^{n-1}c_0^n`$。任意直径的原猜想仍未解决。
