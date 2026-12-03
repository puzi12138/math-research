# 带状 Toeplitz 矩阵的 Böttcher–Wenzel 型平方和

[English](banded-toeplitz-bw.md) · **简体中文**

**定理。** 对任意整数 $n\ge1$ 及 $0\le b\le\min(n-1,\lfloor4n/5\rfloor)$，设 $X,Y$ 为任意两个实 $n$ 阶 Toeplitz 矩阵，且行列下标之差的绝对值超过 $b$ 时矩阵元为零。则多项式

```math
F_{n,b}(x,y)=2\bigl(\|X\|_F^2\|Y\|_F^2-\langle X,Y\rangle_F^2\bigr)-\|XY-YX\|_F^2
```

可表示为有限个实双线性式的平方和。双线性式的两组变量分别是 $X,Y$ 的对角线系数。

直接展开交换子所得的自然 Gram 矩阵有精确的带宽临界比例 $`\alpha_*`$，其中 $`0.7871166810<\alpha_*<0.7871166811`$。在任意有限阶，它所能认证的最大带宽只有 $`\lfloor n\alpha_*\rfloor-1`$ 和 $`\lfloor n\alpha_*\rfloor`$ 两个候选值。当带宽超过矩阵阶数的一半时，移位交换子的对角线上出现边界区间重叠，重叠部分相消。计入这一相消，临界比例便从忽略重叠时的 $1-\exp(-2\pi/(3\sqrt3))$ 提升为 $\alpha_*$。再用 Plücker 恒等式改写一部分二阶子式的乘积，可将平方和范围扩至五分之四。每当 $n$ 是五的正倍数，取 $b=4n/5$ 就得到一个自然 Gram 矩阵不定、原多项式仍为平方和的例子。

László 提出了全带宽 Toeplitz 猜想。Zhu 与 Nie 证明了直至 50 阶的肯定结论，并利用支撑在最外侧对角线的子族证明全带宽问题在所有充分大的阶数上有否定答案。本文在 $2\le n\le10$ 时引用他们的小阶结果。五分之四带宽定理在 $11\le n\le999$ 时由有限次有理数核验完成，在 $n\ge1000$ 时由一致估计证明。[László，第 5 节](https://arxiv.org/abs/1207.6372) · [Zhu 与 Nie，第 2、4 节](https://arxiv.org/pdf/2610.08980v3)

## 有限阶自然 Gram 判据

取整数 $n\ge1$、$`0\le b\le n-1`$。令 $S e_k=e_{k+1}$（$`k\lt n`$）且 $S e_n=0$，记 $T_0=I$、$`T_i=S^i`$、$`T_{-i}=(S^\mathsf{T})^i`$（$`1\le i\le b`$）。写 $X=\sum_a x_aT_a$、$`Y=\sum_a y_aT_a`$，其中 $a$ 遍历 $-b,\ldots,b$。定义 $w_a=n-|a|$，在固定次序 $+1,\ldots,+b,-1,\ldots,-b,0$ 下定义 $z_{ac}=x_ay_c-x_cy_a$（$`a`$ 在 $c$ 前）。各 $T_a$ 在 Frobenius 内积下正交，且 $`\|T_a\|_F^2=w_a`$。展开得

```math
F(x,y)=2\sum_{a\prec c}w_aw_c z_{ac}^2-
\left\|\sum_{a\prec c} z_{ac}[T_a,T_c]\right\|_F^2.
```

把右边的 $z$ 暂视为独立变量所得的对称矩阵称为自然 Gram 矩阵 $G_{\rm nat}$。归一化坐标 $`\sqrt{2w_aw_c}\,z_{ac}`$ 下，涉及 $0$ 的对和同号对都给出单位矩阵块。其余坐标 $z_{i,-j}$（$`1\le i,j\le b`$）按交换子的对角线偏移 $d=i-j$ 分块。

对 $0\le d<b$，令 $L=n-d$、$`i=j+d`$ 及 $m_j=\min(j,L-j)$。对 $1\le k\le L$，交换子 $[S^{j+d},(S^\mathsf{T})^j]$ 在 $(k+d,k)$ 的元素为

```math
\mathbf 1_{\{k>j\}}-\mathbf 1_{\{k\le L-j\}}
=\mathbf 1_{\{k>L-j\}}-\mathbf 1_{\{k\le j\}}.
```

故沿这条对角线，首 $m_j$ 个位置为 $-1$，末 $m_j$ 个位置为 $1$，其余为零。这个公式也包括两个原指示区间重叠的情形，重叠段在差中抵消。同一偏移下两个交换子的 Frobenius 内积为 $2\min(m_j,m_k)$。不同偏移下的交换子正交。转置并交换 $i,j$ 给出负偏移的相同分块。因此偏移 $d\ge0$ 的归一化块为 $I-C^{(d)}$，其中

$$
C^{(d)}_{jk}=
\frac{\min(j,k,n-j-d,n-k-d)}
{\sqrt{(n-j-d)(n-j)(n-k-d)(n-k)}}\qquad(1\le j,k\le b-d).
$$

令 $C=C^{(0)}$。对 $i=j+d$、$`\ell=k+d`$，分子随 $j,k$ 换成 $i,\ell$ 只会增大，而分母至少是 $(1+d/n)(n-i)(n-\ell)$。故逐项有

$$
0<C^{(d)}_{jk}\le \frac{C_{i\ell}}{1+d/n}.
$$

对实对称逐项非负的矩阵，Rayleigh 商的最大值可在非负向量上取到。通过逐项比较和限制到主子矩阵，得 $\lambda_{\max}(C^{(d)})\le\lambda_{\max}(C)/(1+d/n)$。于是

$$
G_{\rm nat}\succeq0\quad\Longleftrightarrow\quad
\lambda_{\max}(C)\le1,\qquad
C_{i\ell}=\frac{\min(i,\ell,n-i,n-\ell)}{(n-i)(n-\ell)}.
$$

当 $b=0$ 时约定空矩阵的最大特征值为 $0$，此时 $F=0$。若 $b>0$ 且 $\lambda_{\max}(C)=1$，则只有偏移零块可能奇异。对 $1\le i\le \ell\le b$ 还可写 $C_{i\ell}=(n-i)^{-1}\min(1,i/(n-\ell))$，因此固定 $b>0$ 时自然判据的最大特征值随 $n$ 严格递减。

### 迹充分条件

令 $t_i=\min(i,n-i)$。分子 $\min(t_i,t_j)$ 是向量 $`\bigl(\mathbf{1}_{\{r\le t_i\}}\bigr)_r`$ 的 Gram 核，故 $C\succeq0$。从而

```math
\lambda_{\max}(C)\le\mathop{\mathrm{tr}}\nolimits C
\le\frac{b(b+1)}{2(n-b)^2}.
```

这证明 $n\ge b+\lceil\sqrt{b(b+1)/2}\rceil$ 时存在自然平方和证书。保留边界截断可给出简单且渐近更强的充分条件。令 $q(x)=\min(x,1-x)/(1-x)^2$，它在 $[0,1)$ 连续且严格递增。当 $b+1\le 3n/4$ 时，

```math
\mathop{\mathrm{tr}}\nolimits C
=\frac{1}{n}\sum_{i=1}^b q(i/n)
\le\int_{1/n}^{(b+1)/n}q(x)\,dx
\le \int_0^{3/4}q(x)\,dx
=(1-\log 2)+\log 2=1.
```

### 有理三对角判据

对 $b\ge1$，令 $m=\min(b,\lfloor n/2\rfloor)$，并定义

```math
W_r=\sum_{\substack{1\le i\le b\\\min(i,n-i)=r}}\frac1{(n-i)^2}
=\frac1{(n-r)^2}+\frac{\mathbf 1_{\{n-r\le b,\ 2r\lt n\}}}{r^2},
\qquad 1\le r\le m.
```

将 $W$ 视为对角矩阵，令 $K_{rs}=\min(r,s)$。矩阵 $C$ 的非零谱等于 $W^{1/2}KW^{1/2}$ 的非零谱。事实上，令 $`B_{ir}=\mathbf 1_{\{t_i=r\}}/(n-i)`$，则 $C=BKB^\mathsf{T}$ 且 $B^\mathsf{T}B=W$。矩阵 $W^{1/2}KW^{1/2}$ 与 $K^{1/2}WK^{1/2}$ 同谱，而 $I-K^{1/2}WK^{1/2}$ 合同于 $K^{-1}-W$，故只需检验后者半正定。由 $K=LL^\mathsf{T}$（$`L_{rs}=\mathbf 1_{\{s\le r\}}`$）可知，$`K^{-1}`$ 为三对角矩阵，上下次对角线为 $-1$，主对角线为 $2,\ldots,2,1$。

令 $u_0=0,u_1=1$，并对 $1\le r\le m$ 递推 $u_{r+1}=(2-W_r)u_r-u_{r-1}$。前 $m-1$ 个顺序主子式为 $u_2,\ldots,u_m$，最后一个为 $u_{m+1}-u_m$。如果三对角矩阵半正定，它的每个真顺序主子矩阵均正定。否则将该子矩阵的零空间向量补零，得到全矩阵的零空间向量，继而由下一行和非零次对角线逐个推出所有分量为零。反之，若所有真顺序主子式为正而全行列式非负，则前 $m-1$ 个消元主元为正，最后一个非负。因此可用 $O(b)$ 次有理运算检验如下条件。

$$
u_2,\ldots,u_m>0,\qquad u_{m+1}-u_m\ge0.
$$

## 连续极限与临界带宽比例

记 $C_{n,b}$ 为下列 $b\times b$ 矩阵，并约定 $\lambda_{\max}(C_{n,0})=0$。
```math
(C_{n,b})_{ij}=\frac{\min(i,j,n-i,n-j)}{(n-i)(n-j)},\qquad 1\le i,j\le b\lt n.
```
令 $`s(x)=\min(x,1-x)`$。对 $`0\lt a<1`$，记 $`\Lambda(a)`$ 为 $`L^2(0,a)`$ 上核为
```math
k(x,y)=\frac{\min(s(x),s(y))}{(1-x)(1-y)}
```
的积分算子的最大特征值，并令 $`\Lambda(0)=0`$。对任意固定 $`A<1`$，在 $`0\le b/n\le A`$ 上一致有
```math
\lambda_{\max}(C_{n,b})=\Lambda(b/n)+O_A(n^{-1}).
```
取区间 $I_i=((i-1)/n,i/n]$，在 $I_i\times I_j$ 上用 $k(i/n,j/n)$ 代替 $k$。所得算子在正交归一阶梯函数 $`\sqrt n\,\mathbf 1_{I_i}`$ 下的矩阵恰为 $C_{n,b}$，并在这些函数的正交补上为零。由于 $k$ 在 $[0,A]^2$ 上为 Lipschitz 函数，核误差一致为 $O_A(n^{-1})$，从而算子范数误差也为 $O_A(n^{-1})$。

取 $L=\min(a,1/2)$，在空间 $`H_L=\{g\in H^1(0,L):g(0)=0\}`$ 上以 $\int_0^L|g'|^2$ 为范数的平方。点值泛函 $g\mapsto g(t)$ 的表示元是 $u\mapsto\min(t,u)$。映射 $g\mapsto g(s(x))/(1-x)$ 从 $H_L$ 到 $L^2(0,a)$，由一维 Sobolev 嵌入可知它是紧算子。该映射与其伴随的乘积恰为上述积分算子。对 $s$ 的两个分支分别换元，得到
```math
\Lambda(a)=\sup_{0\ne g\in H_L}
\frac{\int_0^L \rho_a(t)|g(t)|^2\,dt}{\int_0^L |g'(t)|^2\,dt},
\qquad
\rho_a(t)=\frac1{(1-t)^2}+\frac{\mathbf 1_{\{a>1/2,\ t\ge 1-a\}}}{t^2}.
```
最大值可以达到。对极大元取绝对值，可选取非负极大元。利用点值泛函的表示元写出积分形式，由 $\min(t,u)>0$ 可知该极大元在 $(0,L]$ 上严格为正。对应的边值问题为
```math
-g''=\Lambda(a)^{-1}\rho_a g,\qquad g(0)=0,\quad g'(L)=0.
```
当 $t=1-a$ 位于区间内时，解的 $g,g'$ 在该点连续。由于满足 $g(0)=0$ 的解由初值 $g'(0)$ 唯一确定，最大特征值为单特征值。如果给定一个特征值倒数，上述边值问题存在严格正解，则对应的特征值必为最大特征值。不同特征值的特征函数在以 $\rho_a$ 为权的内积下正交。

将各积分核延零到固定方形 $[0,A]^2$，由 Hilbert–Schmidt 范数收敛可知 $\Lambda$ 在 $[0,1)$ 上连续。它也是严格递增的。设 $0<a<c<1$，将 $(0,a)$ 上非负、归一化的极大特征函数延零到 $(a,c)$。延拓函数在较大区间上的 Rayleigh 商为 $\Lambda(a)$。若 $\Lambda(c)=\Lambda(a)$，延拓函数也应为较大算子的特征函数，但对它施加较大的算子后，在 $(a,c)$ 上严格为正。对任意 $c>0$，也有 $\Lambda(c)>0$。

当 $1/2\le a<1$ 时，取试函数 $g(t)=t(1-t)$。其能量为 $1/6$，加权范数的平方为 $`\int_0^{1/2}t^2\,dt+\int_{1-a}^{1/2}(1-t)^2\,dt=a^3/3`$。所以

$$
\Lambda(a)\ge 2a^3,\qquad \Lambda(4/5)\ge 128/125>1.
$$

因此，存在唯一的 $`\alpha_*\in(0,1)`$ 使 $`\Lambda(\alpha_*)=1`$。下文对未折返核的比较还将给出 $\alpha_*>1/2$。

还可以得到一步网格比较。固定 $y$，$`k(x,y)`$ 中依赖 $x$ 的因子在 $1/2$ 左侧为 $\min(x,s(y))/(1-x)$，在右侧为 $\min(1,s(y)/(1-x))$。两段函数均不减，且连续相接，所以核对每个变量均不减。在 $I_i\times I_j$ 上，右端点采样核逐点大于等于连续核。在右移后的网格 $(i/n,(i+1)/n]\times(j/n,(j+1)/n]$ 上，相同的采样值逐点小于等于连续核。代入非负的最大特征值对应特征函数，在第二个比较中把阶梯函数延零至 $(0,1/n)$，得到
```math
\Lambda(b/n)\ \le\ \lambda_{\max}(C_{n,b})
\le\ \Lambda((b+1)/n),
```
其中上界要求 $b+1<n$。因此，自然 Gram 矩阵能够认证的最大带宽满足
```math
\lfloor n\alpha_*\rfloor-1\ \le\ b_{\mathrm{nat}}(n)\ \le\ \lfloor n\alpha_*\rfloor.
```
具体而言，$`b/n>\alpha_*`$ 时，最大特征值大于 $1$。当 $`(b+1)/n\le\alpha_*`$ 时，最大特征值至多为 $`1`$。特别地，$`b_{\mathrm{nat}}(n)=\alpha_*n+O(1)`$。

## 矩阵边界何时改变自然证书

把 $k$ 中的 $s(x)$ 替换为 $x$，称所得核为未折返比较核，记其最大特征值为 $\widetilde\Lambda(a)$。相应变分问题的区间长度为 $L=a$，权重恒为 $(1-t)^{-2}$。在特征值为 $1$ 时，取满足 $g(0)=0$ 的解
```math
g_0(t)=\sqrt{1-t}\,\sin\!\left(\frac{\sqrt3}{2}\log\frac1{1-t}\right).
```
其第一个驻点为
```math
\alpha_0=1-\exp\!\left(-\frac{2\pi}{3\sqrt3}\right)\approx0.7016.
```
取 $L=\alpha_0$ 时，解在 $(0,L]$ 上严格为正，且满足右端 Neumann 条件。因此 $\widetilde\Lambda(\alpha_0)=1$。未折返算子满足同样的严格单调性，故 $\alpha_0$ 为其唯一临界值。

当 $a\le1/2$ 时，两种核一致。当 $a>1/2$ 时，未折返比较核逐点大于等于 $k$，并且在 $(1/2,a)^2$ 上严格更大。将折返算子的正特征函数代入未折返算子的 Rayleigh 商，得到 $\widetilde\Lambda(a)>\Lambda(a)$。特别地，
```math
\alpha_0<\alpha_*.
```
有限维矩阵也有同样的比较。$`2b\le n`$ 时两者一致。$`2b>n`$ 时，取 $`C_{n,b}`$ 的正 Perron 特征向量，可由 $`(b,b)`$ 元素的严格增大看出最大特征值严格增大。对任何满足 $`b/n\to a\in(\alpha_0,\alpha_*)`$ 的序列，充分大的 $n$ 下，使用折返核的自然 Gram 矩阵半正定，未折返比较矩阵则未通过特征值判据。

在有限维例子 $(n,b)=(6,4)$ 中，矩阵边界已能改变判定。用 $`\mathop{\mathrm{diag}}\nolimits(n-i)_{i=1}^b`$ 对 $`I-C_{n,b}`$ 作合同变换，所得矩阵为对角元 $(n-i)^2$ 构成的对角矩阵减去最小值核矩阵。折返核情形的顺序主子式为 $24,335,1896,1312$，未折返情形为 $24,335,1896,-4383$。所以前者正定，后者不定。

## 特征值的严格数值界

当 $a>1/2$，取待比较的特征值 $\lambda\in[1,4]$，并记 $\mu=1/\lambda$、$`\omega^2=\mu-1/4`$。方程 $-g''=\mu\rho_a g$ 在 $0<t<1-a$ 上有解
```math
G_\mu(t)=\sqrt{1-t}\,\frac{\sin\!\left(\omega\log(1/(1-t))\right)}{\omega},
```
其中 $\omega=0$ 时取连续极限。在 $1-a<t<1/2$ 上，令 $r=1-2t$，取 $g(t)$ 为 $H_\mu(r)$ 的常数倍，其中
```math
H_\mu''+\mu\left(\frac1{(1-r)^2}+\frac1{(1+r)^2}\right)H_\mu=0,\qquad H_\mu(0)=1,\quad H_\mu'(0)=0.
```
记 $H_\mu(r)=\sum_{m\ge0}c_m r^{2m}$，则系数满足递推
```math
c_0=1,\qquad
c_{m+1}=-\frac{2\mu\sum_{k=0}^m(2k+1)c_{m-k}}{(2m+2)(2m+1)}.
```
归纳可得 $|c_m|\le1$，因为递推给出的 $|c_{m+1}|$ 上界为 $(m+1)/(2m+1)$。所以级数在 $|r|<1$ 上收敛，逐项求导即验证其满足方程。

记 $\ell=-\log a$、$`r=2a-1`$。在 $t_0=1-a$ 处匹配两段解的函数值，得到连续分段解 $g$。其在 $t_0$ 处的左导数减去右导数为
```math
\Delta=\frac{M(a;\lambda)}{\sqrt a\,H_\mu(r)},\qquad
M(a;\lambda)=\left(\cos(\omega\ell)-\frac{\sin(\omega\ell)}{2\omega}\right)H_\mu(r)
      +2a\,\frac{\sin(\omega\ell)}{\omega}\,H_\mu'(r).
```
下面的计算均有 $r\le0.602$，从而对 $0\le u\le r$ 有 $H_\mu(u)\ge1-u^2/(1-u^2)>0$。又因为 $G_\mu$ 在 $(0,t_0]$ 上为正，所以 $g$ 在 $(0,1/2]$ 上为正。与正特征函数 $g_a$ 配对，在两个子区间上分部积分，得到
```math
\bigl(\Lambda(a)^{-1}-\mu\bigr)\int_0^{1/2}\rho_a g g_a
=\Delta g_a(t_0).
```
因此，$`M(a;\lambda)>0`$ 蕴含 $\Lambda(a)<\lambda$，而 $M(a;\lambda)<0$ 蕴含 $\Lambda(a)>\lambda$。

可以使用有理数区间运算判定 $M$ 的符号。对有理数 $a$，取 $v=(1-a)/(1+a)$。以 $`\ell=2\mathop{\mathrm{artanh}}\nolimits v`$ 的前 24 项给出下界，再加上余项上界 $2v^{49}/[49(1-v^2)]$ 给出上界。在 $\ell$ 区间的相应端点，使用关于 $\omega^2$ 的交错级数的前 12 项与前 13 项来夹住 $\cos(\omega\ell)$ 和 $\sin(\omega\ell)/\omega$。将 $H_\mu$ 截至 $m=32$，则 $H_\mu,H_\mu'$ 的绝对误差分别不超过
```math
\frac{r^{66}}{1-r^2},\qquad
2r^{65}\left(\frac{33}{1-r^2}+\frac{r^2}{(1-r^2)^2}\right).
```
以上界限给出
```math
\begin{aligned}
M(0.7871166810;1)&\in[3.0095,\,3.0112]\times10^{-11},
\\ M(0.7871166811;1)&\in[-2.29833,\,-2.29815]\times10^{-10},
\\ M(801/1000;21/20)&\in[0.0007382861989,\,0.0007382861994].
\end{aligned}
```
所以
```math
\boxed{0.7871166810<\alpha_*<0.7871166811,\qquad \Lambda(801/1000)<21/20.}
```
由一步网格比较可知，$`n\ge1000`$ 且 $b/n\le4/5$ 时，$`\lambda_{\max}(C_{n,b})<21/20`$。

随稿提供的 [verify_threshold.py](../code/toeplitz/verify_threshold.py) 使用精确有理数运算复现这三项核验。

## Plücker 关系与多项式平方和

若 $F=\sum_\ell q_\ell^2$ 是实多项式平方和，最高次齐次项的平方无法相消，故各 $q_\ell$ 的次数至多为 $2$。在 $x=0$ 或 $y=0$ 时 $F=0$，所以每个 $q_\ell$ 都在这两个线性子空间上消失，从而是双线性式 $x^\mathsf{T}A_\ell y$。再用 $F(x,x)=0$，得 $x^\mathsf{T}A_\ell x=0$ 对所有实 $x$ 成立，故 $A_\ell$ 反对称，各 $q_\ell$ 均为楔坐标的线性组合。反过来，任一半正定楔坐标 Gram 矩阵都可分解为实线性式的平方和。Zhu–Nie 对一般的楔坐标表示也给出了这一约化。 [Zhu–Nie，arXiv:2610.08980v3，Lemma 2.1](https://arxiv.org/pdf/2610.08980v3)

在可分解楔 $z=x\wedge y$ 上恒为零的二次型恰由下列 Plücker 二次式张成，其中 $a\prec c\prec e\prec f$：

$$
z_{ac}z_{ef}-z_{ae}z_{cf}+z_{af}z_{ce}.
$$

可按四个指标的多重集证明这一点。代入 $z_{ac}=x_a y_c-x_c y_a$ 后，每个指标的总次数保持不变，故不同多重集各自满足恒等式。若存在重复指标，每一种可能的多重集只给出一个楔坐标单项式，其代入后的多项式非零。四个指标均不同时只有上式中的三项。前两项相互独立，分别取 $(x,y)=(e_a+e_e,e_c+e_f)$ 和 $(e_a+e_c,e_e+e_f)$ 即可验证。因此三项间只有一条独立关系。

令 $P$ 遍历这些二次式的对称系数矩阵。原问题的精确平方和条件是仿射空间 $`G_{\rm nat}+\mathop{\mathrm{span}}\nolimits_{\mathbb R}\{P\}`$ 与半正定锥相交。

### 明确的分离例子

取 $(n,b)=(3,2)$。记
$u=z_{+1,-1}, v=z_{+2,-2}, r=z_{+1,-2}, s=z_{+2,-1}, p=z_{+1,+2}, q=z_{-1,-2}$。涉及 $0$ 的楔坐标仍各自以正系数平方出现。其余的自然二次型为

$$
6u^2-4uv+2(r^2+s^2)+4(p^2+q^2).
$$

自然判据中的 $`C=\begin{pmatrix}1/4&1/2\\1/2&1\end{pmatrix}`$ 有特征值 $5/4$。Plücker 关系 $uv=pq+rs$ 代入上式，得到相同多项式的平方和

$$
6u^2+2(r-s)^2+3(p-q)^2+(p+q)^2.
$$

## 放宽自然 Gram 范围的 Plücker 修正

设 $F_{n,b}$ 的对角线标签为 $`\{-b,\ldots,b\}`$，其中 $1\le b<n$。记 $w_i=n-i$（$`1\le i\le b`$）。将标签 $+i$、$`-i`$ 的坐标都乘以 $\sqrt{w_i}$ 后，记 $W_{ij}$ 为 $+i,-j$ 的楔坐标，记 $A_{ip}$、$`B_{jq}`$ 分别为 $+i,+p$ 和 $-j,-q$ 的楔坐标，符号按所列的顺序取。$`F_{n,b}/2`$ 的自然 Gram 矩阵在同号楔坐标及含零标签的楔坐标上均为单位矩阵。在固定偏移 $d=i-j$ 的混合楔坐标 $W_{ij}$ 上，自然 Gram 块为 $I-H_d$，其中

$$
(H_d)_{(i,j),(p,q)}
=\frac{\min(i,j,n-i,n-j,p,q,n-p,n-q)}{\sqrt{w_iw_jw_pw_q}},
\qquad i-j=p-q=d.
$$

可见 $H_d$ 按指标重排后即为 $C^{(|d|)}$。记 $\lambda_C=\lambda_{\max}(C)$、$`c=n-b`$。取 $0<\delta<h/2$、$`h<1`$ 及 $0\le\theta\le1$，定义

$$
L=\lceil hn\rceil-1,\qquad
R=\max_{1\le u\le b}\left(
\sum_{k=0}^{\min(L,u-1)}\frac{1}{n-u+k}
+\frac{\min(L,b-u)}{n-u}\right),\qquad
P=\frac{2\lfloor\delta n\rfloor+1}{c+hn}.
$$

**有限阶转移引理。** 若

$$
(1-\theta)\lambda_C+\theta R\le 1,\qquad
(1-\delta)\lambda_C\le 1,\qquad
1-(1-h+\delta)\lambda_C\ge \theta P,\qquad \theta P\le 1,
$$

则 $F_{n,b}$ 可表示为平方和。总有 $R\le(2L+1)/c$。若 $L\le b-1$ 且 $c\ge L+1$，还可用下式估计。

**(1)**

$$
R\le \frac{L}{c+L}+\sum_{k=0}^{L}\frac{1}{c+L+k}
\le \frac{L}{c+L}+\frac{L+1}{2}
\left(\frac{1}{c+L}+\frac{1}{c+2L}\right).
$$

**证明。** 在偏移 $d$ 固定的块中，以 $u=\max(i,j)$ 标识 $W_{ij}$，以 $v=\max(p,q)$ 标识 $W_{pq}$。分母中的四个权重为 $w_u,w_u+|d|,w_v,w_v+|d|$，分子至多为 $\min(u,v,n-u,n-v)$。所以

**(2)**

```math
0\le (H_d)_{uv}\le
\sqrt{\frac{w_u}{w_u+|d|}\frac{w_v}{w_v+|d|}}\,C_{uv}
\le(1-|d|/n)C_{uv}.
```

对向量各坐标取绝对值后比较 Rayleigh 商，得 $\lambda_{\max}(H_d)\le(1-|d|/n)\lambda_C$。又因为 $C_{uv}$ 的分子至多为 $n-\max(u,v)$，有 $C_{uv}\le 1/(n-\min(u,v))$。

在每个 $|d|\le\delta n$ 的混合块中，对每对满足 $s=p-i=q-j\ge hn$ 的坐标 $(i,j),(p,q)$，将 $F_{n,b}/2$ 中的项 $`-2(H_d)_{(i,j),(p,q)}W_{ij}W_{pq}`$ 的 $\theta$ 比例按 Plücker 恒等式替换。

$$
W_{ij}W_{pq}=W_{iq}W_{pj}+A_{ip}B_{jq}.
$$

每对坐标只处理一次。替换后，在 $W_{iq},W_{pj}$ 之间和 $A_{ip},B_{jq}$ 之间各加入一个绝对值为 $\theta(H_d)_{(i,j),(p,q)}$ 的 Gram 矩阵元。两个混合坐标的偏移是 $d-s$ 和 $d+s$，其绝对值均至少为 $(h-\delta)n>\delta n$。

记 $H_d^{<h}$ 为 $H_d$ 仅保留 $|u-v|<hn$ 的元素、其余置零所得的矩阵。在 $|d|\le\delta n$ 的块中，单位矩阵减去的矩阵变为 $(1-\theta)H_d+\theta H_d^{<h}$。利用式 (2) 后对 $C_{uv}$ 的估计可知，$`H_d^{\lt h}`$ 的绝对行和至多为 $R$。为证明式 (1) 中第一个上界，当 $u\le b-L$ 时，$`R`$ 定义中的行和上界随 $u$ 增大至 $b-L$ 而非减。当 $u\ge b-L$ 时，将求和上限放宽至 $L$，并置 $a=n-u\in[c,c+L]$。所得表达式为 $1-c/a+\sum_{k=0}^{L}1/(a+k)$，导数至少为 $(c-L-1)/a^2\ge0$。它在 $a=c+L$ 处取得最大值。对于式 (1) 中第二个上界，由函数 $k\mapsto1/(c+L+k)$ 的凸性，当 $L>0$ 时取其两端点之间的割线，再对割线的值求和即可。$`L=0`$ 时等号成立。因此 $(1-\theta)H_d+\theta H_d^{<h}$ 的最大特征值至多为 $(1-\theta)\lambda_C+\theta R$。

每个替换加入的 Gram 矩阵元绝对值至多为 $\theta/(c+hn)$。事实上，$`v=u+s\le b`$，故 $n-u\ge c+hn$，可用式 (2) 估计。对固定的接收坐标 $W_{a,t}$ 及来源偏移 $d$，唯一可能与它新配对的坐标是 $W_{t+d,a-d}$。对 $A_{ip}$，在来源偏移 $d$ 下唯一可能的新配对坐标是 $B_{i-d,p-d}$。对 $B_{jq}$，唯一可能的新配对坐标是 $A_{j+d,q+d}$。因此在接收的混合坐标及同号坐标上，新增 Gram 矩阵元的绝对行和均至多为 $\theta P$。两个对称扰动的算子范数均至多为 $\theta P$。

偏移满足 $\delta n<|d|<(h-\delta)n$ 的混合块不接收修正，由式 (2) 和 $(1-\delta)\lambda_C\le1$ 可知它们半正定。接收修正的混合坐标所对应的自然 Gram 主子矩阵最小特征值至少为 $1-(1-h+\delta)\lambda_C$，扰动范数至多为 $\theta P$。同号楔坐标的自然 Gram 块是单位矩阵，扰动范数同样至多为 $\theta P$。$`|d|\le\delta n`$ 的混合块由 $(1-\theta)\lambda_C+\theta R\le1$ 得到半正定性。含零标签的楔坐标直接贡献平方项。由此构造出 $F_{n,b}/2$ 的半正定 Gram 表示，分解该矩阵即得平方和。

### 带宽比例为五分之四的显式界

设 $b/n\le4/5$、$`\lambda_C\le21/20`$ 且 $n\ge689$。取 $h=4/25$、$`\delta=1/20`$ 和 $\theta=9/40$。若 $b\le L$，则 $b<hn$，且 $\lambda_C\le b/c\le(4/25)/(1/5)<1$，自然 Gram 证书即成立。若 $b>L$，由 $c\ge n/5$ 可得 $c\ge L+1$。记 $\ell=L/n$、$`\gamma=c/n`$，式 (1) 给出

$$
R\le \frac{\ell}{\gamma+\ell}
+\frac{\ell+1/n}{2}\left(\frac{1}{\gamma+\ell}+\frac{1}{\gamma+2\ell}\right)
\le \frac{32}{39}+\frac{5}{n}.
$$

其中与 $1/n$ 无关的部分随 $\ell$ 增大而增大、随 $\gamma$ 增大而减小，因此可用它在 $(\ell,\gamma)=(4/25,1/5)$ 处的值来估计。与 $1/n$ 成正比的部分至多为 $1/(\gamma n)\le5/n$。三类 Gram 块的估计为

$$
\begin{aligned}
(1-\theta)\lambda_C+\theta R
&\le 1-\frac{17}{10400}+\frac{9}{8n}\le1,\\
(1-\delta)\lambda_C &\le\frac{399}{400},\\
1-(1-h+\delta)\lambda_C &\ge\frac{131}{2000},\qquad
\theta P\le \frac{1}{16}+\frac{5}{8n}\le\frac{131}{2000}.
\end{aligned}
$$

### 五分之四定理在各个有限阶的证明

当 $n\ge2$ 时，只需证明 $b=\lfloor4n/5\rfloor$ 的情形。将外侧对角线的变量置零，即得到每个较小带宽的平方和。由前述一步网格比较和严格估计 $\Lambda(801/1000)<21/20$，当 $n\ge1000$ 时有 $\lambda_{\max}(C)<21/20$。上述转移引理已覆盖这些阶数。

对 $11\le n\le999$，取 $k=\lceil3n/25\rceil$、$`D=\lfloor7n/200\rfloor`$ 和 $\theta=2/5$，以同一种 Plücker 恒等式处理间距至少为 $k$、来源偏移绝对值至多为 $D$ 的坐标对。记 $L=k-1$，令 $\bar R$ 为式 (1) 最右端的上界，并置 $T=\theta(2D+1)/(c+k)$。在此阶数范围内有 $k>2D$、$`L\le b-1`$ 和 $c\ge L+1$。

固定 $u=\max(i,j)$ 和 $v=\max(p,q)$ 时，$`(H_d)_{uv}`$ 的分子为 $\min(u-|d|,v-|d|,n-u,n-v)$，分母为 $\sqrt{w_uw_v(w_u+|d|)(w_v+|d|)}$。随着 $|d|$ 增大，留下的矩阵元逐项非增，指标集也缩小，故最大特征值非增。因此，转移引理的证明可直接使用下面三个更精细的谱估计。若 $d\ge b$，将 $H_d$ 视为空块。

$$
\lambda_{\max}(H_0)<\frac{1-\theta\bar R}{1-\theta},\qquad
\lambda_{\max}(H_{D+1})<1,\qquad
\lambda_{\max}(H_{k-D})<1-T.
$$

第一个不等式控制修正后的来源块，第二个控制其余未受扰动的混合块。第三个给接收新矩阵元的混合块留下足够余量，同时保证同号块上所需的 $T<1$。

这三项均可用有理数核验。对 $d\ge0$，置 $m=\min(b-d,\lfloor(n-d)/2\rfloor)$，对 $1\le r\le m$ 定义

```math
W_r^{(d)}=\sum_{\substack{1\le j\le b-d\\ \min(j,n-d-j)=r}}
\frac{1}{(n-j)(n-d-j)} .
```

以此为权重，对 $C$ 的分解也适用于 $H_d$。对任意 $v>0$，有 $\lambda_{\max}(H_d)<v$ 当且仅当 $`K^{-1}-\mathop{\mathrm{diag}}\nolimits(W_r^{(d)}/v)`$ 正定。该三对角矩阵的首个主元等于首个对角元，其后每个主元等于相应对角元减去前一个主元的倒数。整数计算将每一项减数分别向上取整至 $10^{-16}$ 的整数倍，计算倒数时使用前一主元的下界。减去这些取整后的量即得当前主元的下界。若所得主元下界全为正，由归纳可知精确主元也全为正。989 个阶数逐一满足上述三项严格不等式。[有限阶证书核验程序](../code/toeplitz/verify_finite.py)

对 $2\le n\le10$，限制已知的全带宽平方和即可。$`n=1`$ 时该多项式恒为零。至此所有阶数均已覆盖。特别地，对五的每个正倍数 $n$，当 $b=4n/5$ 时，由一步网格下界和 $\Lambda(4/5)\ge 2(4/5)^3=128/125$ 可知自然 Gram 矩阵不定。[Zhu 与 Nie，第 4 节](https://arxiv.org/pdf/2610.08980v3)

## 适用范围与未解问题

对固定的 $n$，记 $b_{\rm SOS}(n)$ 为实际多项式有平方和表示的最大带宽。由于平方和在限制变量后仍成立，可行带宽组成从零开始的整数区间。本文证明 $b_{\rm SOS}(n)\ge\min(n-1,\lfloor4n/5\rfloor)$。Zhu 与 Nie 的结果给出对所有充分大的 $n$ 有 $b_{\rm SOS}(n)\le n-2$。他们的角部子族保留最外侧对角线，要把其障碍转移到删去这些对角线的带状子空间，还需要新的论证。[Zhu 与 Nie，定理 2.1 和命题 D.1](https://arxiv.org/pdf/2610.08980v3)

补篇将角部反例转移到某个严格小于一的固定带宽比例 $a$，由此证明对所有充分大的 $n$ 均有 $b_{\rm SOS}(n)\le\lfloor an\rfloor-1$。精确的 $b_{\rm SOS}(n)$ 与 $b_{\rm SOS}(n)/n$ 的收敛性仍待确定。[Laguerre 转移与上界证明](laguerre-band-obstruction.zh-CN.md)五分之四是实际平方和的充分界。精确到一个整数的临界带宽结论适用于自然 Gram 证书。

## 参考文献

1. Lajos László. “Sum of squares representation for the Böttcher–Wenzel biquadratic form.” *Acta Universitatis Sapientiae, Informatica* 4 (2012), 17–32。[arXiv:1207.6372](https://arxiv.org/abs/1207.6372)
2. Wenqi Zhu、Ping Nie. “Sum-of-Squares and Non-Sum-of-Squares Regimes for the Toeplitz Böttcher–Wenzel Form.” 预印本，第 3 版，2026 年 10 月 22 日。[arXiv:2610.08980v3](https://arxiv.org/abs/2610.08980v3)

## 复核两个证书

在仓库根目录用 Python 3.10 或更高版本运行以下两条命令。两者只使用标准库。

```sh
python code/toeplitz/verify_threshold.py
python code/toeplitz/verify_finite.py
```
