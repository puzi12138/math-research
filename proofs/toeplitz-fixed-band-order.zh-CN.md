# Toeplitz 矩阵 Böttcher–Wenzel 型的固定带宽跨阶比较

[English](toeplitz-fixed-band-order.md) · **简体中文**

设 $X,Y$ 为实 $n$ 阶 Toeplitz 矩阵，保留的对角线偏移为 $-b,\ldots,b$。记

```math
D_{n,b}=\|X\|_F^2\|Y\|_F^2-\langle X,Y\rangle_F^2,\qquad
\Phi_{n,b}=D_{n,b}-\tfrac12\|XY-YX\|_F^2 .
```

令 $b_{\rm SOS}(n)$ 为使 $\Phi_{n,b}$ 可写成对角系数的实多项式平方和的最大半带宽。将外层对角系数置零可知，每个较小带宽也有平方和表示。若 $P-Q$ 是多项式平方和，记为 $P\succeq_{\rm SOS}Q$。

**定理。** 取 $A_0=124/125$、$`A_1=99201/100000`$、$`N_0=500000`$、$`\kappa=3/2000`$。只要 $n\ge N_0$ 且 $b/n\le A_1$，在两阶使用同一组原始对角系数，就有

**(1)**

```math
\Phi_{n,b}-\Phi_{n-1,b}
\succeq_{\rm SOS}\kappa\sum_{-b\le i\lt j\le b}(2n-|i|-|j|)\,z_{ij}^{\,2},
\qquad z_{ij}=x_i y_j-x_jy_i .
```

因此，在这个范围内固定带宽，若 $n-1$ 阶有平方和表示，则 $n$ 阶也有。若最大可行带宽比 $b_{\rm SOS}(n)/n$ 不收敛，其下极限必然至少为 $A_1>0.992$。特别地，下极限至多为 $124/125$ 就能保证收敛。这些常数限定了仍可能发生不收敛的范围。原系数下的无条件收敛性及极限值仍待确定。

**使用的连续极限定理。** 定义 $\gamma_{n,b}$ 为使 $\Phi_{n,b}+(\lambda-1)D_{n,b}$ 成为平方和的最小非负乘子 $\lambda$。对每个满足 $n\to\infty$、$`b/n\to a<1`$ 的序列，最小乘子都趋于同一个连续非减函数 $\gamma(a)$。集合 $`\{\gamma=1\}`$ 为非空闭区间 $[a_-,a_+]\subset(4/5,1)$，包含 $b_{\rm SOS}(n)/n$ 的全部聚点。此前得到的收敛条件是下极限严格小于约 $0.93328608$。本文只在由式 (1) 推出渐近结论时使用这些结果。[先前的连续极限定理](toeplitz-sos-bandwidth-limit.zh-CN.md)

## 带宽不变时相邻阶数的比较

在 $n$ 阶与 $n-1$ 阶保留同一组未归一化 Toeplitz 系数。设 $0\le b\le n-2$、$`c=n-b`$、$`w_i=n-|i|`$。对非零偏移，使用深度集合 $`I=\{c,\ldots,n-1\}`$。以 $W_{rs}$ 表示深度 $r$ 的正偏移与深度 $s$ 的负偏移组成的混合楔，以 $U_{r,r+\ell}$、$`V_{s,s+\ell}`$ 表示按深度递增排列的正号楔与负号楔。

两个反号移位的交换子只占据同一条输出对角线的两端，符号相反。两端区间等长，长度是两偏移绝对值与两深度四者的最小值。在给定输出对角线上，同一端的各区间彼此嵌套，所以两个交换子的 Frobenius 内积之半就是两长度的较小者。同号移位可交换。原始交换子 Gram 矩阵只在满足 $s-r=S-R$ 的混合楔之间有非零项。在一个固定差类中，$`(r,s),(R,S)`$ 对应的矩阵元，是四个深度与四个偏移绝对值的最小值。阶数降为 $n-1$ 时，深度各减一，偏移的绝对值保持不变。若 $r\le R$，则 $s\le S$，原矩阵元为 $\min(\min(r,s), n-\max(R,S))$。它恰在 $\min(r,s)+\max(R,S)\le n$ 时减一。无论哪一组符号的深度较小，这个和都等于 $r+S=R+s$。交换两个楔得到相同判据。楔度量的对角项之差为 $w_iw_j-(w_i-1)(w_j-1)=w_i+w_j-1$。因此得到精确的多项式恒等式

**(F1)**

```math
\begin{aligned}
\Phi_{n,b}-\Phi_{n-1,b}
&=\sum_{i\lt j}(w_i+w_j-1)z_{ij}^2-Q,
\\ Q&=\sum_{\substack{r,s,R,S\in I\\s-r=S-R}}
\mathbf 1_{\{r+S\le n\}}W_{rs}W_{RS}.
\end{aligned}
```

第一行的带符号标签包含零。零偏移对应的交换子项在两阶都消失。

对每个整数 $\ell\ge0$ 选择 $\theta_\ell\in[0,1]$。当 $\ell>0$ 时，把 $Q$ 中每个非对角乘积的 $\theta_\ell$ 部分按下式转移

**(F2)**

$$
W_{rs}W_{r+\ell,s+\ell}
=W_{r,s+\ell}W_{r+\ell,s}
+U_{r,r+\ell}V_{s,s+\ell}.
$$

先将对角项按 $1-\theta_0$ 与 $\theta_0$ 分给下式的前两项。转移产生的混合楔乘积具有固定深度和 $\sigma=r+s+\ell\le n$。在计入因子顺序之前，给定深度和下的每个非对角乘积恰出现一次。因此，作为 Toeplitz 系数的多项式，$`Q=Q_{\rm diff}+Q_{\rm sum}+Q_{\rm same}`$，其中

**(F3)**

```math
\begin{aligned}
Q_{\rm diff}
&=\sum_{\substack{r,s,R,S\in I\\s-r=S-R}}
(1-\theta_{|r-R|})\mathbf 1_{\{r+S\le n\}}W_{rs}W_{RS},
\\ Q_{\rm sum}
&=\sum_{\substack{r,s,R,S\in I\\r+s=R+S}}
\theta_{|r-R|}\mathbf 1_{\{r+s\le n\}}W_{rs}W_{RS},
\\ Q_{\rm same}
&=2\sum_{\ell\ge1}\theta_\ell
\sum_{\substack{r,r+\ell,s,s+\ell\in I\\r+s+\ell\le n}}
U_{r,r+\ell}V_{s,s+\ell}.
\end{aligned}
```

在 (F3) 中，将混合矩阵元除以 $\sqrt{(r+s)(R+S)}$，将连接两个同号间隙楔的矩阵元除以 $\sqrt{(2r+\ell)(2s+\ell)}$。去掉指示函数，并将深度扩至 $\lceil n/125\rceil,\ldots,n-1$ 的全部整数，就得到适用于 $b/n\le A_0$ 的逐项非负比较矩阵。若一个对称矩阵的各项绝对值不超过一个非负对称矩阵的对应元素，对坐标逐项取绝对值后比较二次型，即可得前者范数不超过后者。在两种同号楔之间，固定间隙的矩形块由加权柯西–施瓦茨不等式给出范数界 $\theta_\ell L_\ell$，其中 $`L_\ell=\sum_{r:\,r,r+\ell\ {\rm retained}}(2r+\ell)^{-1}`$，求和取两端均保留的深度。以下只需控制这些系数和两个混合矩阵之和。有限计算针对上述放大后的矩阵。

## 归一化矩阵的有限网格上界

取 $H=500$、$`P=8`$、$`J=496`$、$`K=992`$、$`R=10^7`$ 和 $T=10^4$。用下列指标确定半开网格单元。

$$
j=\left\lfloor H|r-s|/n\right\rfloor,\qquad
k=\left\lfloor H(r+s)/n\right\rfloor-P .
$$

深度约束给出 $0\le j<J,\ j\le k<K-j$。这是因为归一化深度差至多为 $(r+s)/n-2/125$，且严格小于 $2-(r+s)/n$。取 $a_i=\lceil R/(P+i)\rceil$，并令

```math
L(q)=\frac{1}{2R}\sum_{i=q}^{K-1-q}a_i\qquad(0\le q\lt J).
```

对固定的非负间隙 $\ell$，取 $j=\lfloor H\ell/n\rfloor$。倒数和 $L_\ell$ 至多为 $(1+2H/n)L(j)$。允许的深度和指标为 $j,\ldots,K-1-j$。每个网格单元中，原始深度和 $2r+\ell$ 以步长二变化，因此至多有 $n/(2H)+1$ 项。指标为 $i$ 的单元中，每项的倒数至多为 $H/[n(P+i)]\le H a_i/(nR)$。

定义归一化间隙上的非递减阶梯函数 $\Theta$。首个断点由 $q=0$ 给出，后续断点按 $q\mapsto q+\lceil(q+P)/8\rceil$ 产生。每个断点 $q/H$ 右侧的区间取值

$$
\min\left(T,\left\lfloor\frac{T(199/200)}{L(q)}\right\rfloor\right)/T
$$

达到取值一，或下一项 $q\ge J$ 时停止。取 $\theta_\ell=\Theta(\ell/n)$，记 $\Delta_q$ 为正断点处的取值增量。由于 $L(q)$ 非递增，每个同号系数 $\theta_\ell L_\ell$ 均至多为 $(1+2H/n)(199/200)$。

设数组 $w$ 在有效单元上为正，其余位置为零。取 $v_{rs}=w_{j,k}/\sqrt{r+s}$，记 $\Theta_{\max}$ 为最后一级取值。固定深度差的混合矩阵作用于 $v$ 所得的对应分量，除以 $(r+s)^{-1/2}$ 后，至多为 $(1+2H/n)(Aw)_{j,k}$，其中

```math
(Aw)_{j,k}=
\frac{1}{2R}\sum_{i=0}^{K-1}
a_iw_{j,i}
\left(1-\Theta_{\max}
+\sum_q\Delta_q\mathbf1_{\{|i-k|\le 2q\}}\right).
```

原始深度和仍以步长二变化。归一化间隙等于两个归一化深度和之差的绝对值的一半。如果两者所在单元的指标满足 $|i-k|\ge2q+1$，对应间隙就严格大于 $q/H$。给剩余系数 $1-\Theta$ 取上界时，可以省去对应的增量。

固定深度和的混合矩阵作用于 $v$ 所得的对应分量，除以 $(r+s)^{-1/2}$ 后，至多为 $(1+2H/n)(Bw)_{j,k}$，其中

```math
(Bw)_{j,k}=
\frac{1}{2(P+k)}\sum_{i=0}^{J-1}w_{i,k}
\left(
2\Theta_{\max}
-\sum_q\Delta_q\left[
\mathbf1_{\{|i-j|\le2q-1\}}+\mathbf1_{\{i+j\le2q-2\}}
\right]
\right).
```

按目标深度差与原深度差的符号关系分成两支。为取上界，可以把零差同时计入两支。每一支的绝对深度差均以步长二变化。在同号支，归一化间隙等于两个归一化绝对深度差之差的绝对值的一半。在异号支，归一化间隙等于两者之和的一半。两个指示条件分别保证其对应支的间隙严格小于 $q/H$。每一支的每个单元最多计入 $n/(2H)+1$ 项，固定的原始深度和至少为 $n(P+k)/H$，从而得到公因子 $1+2H/n$。

## 精确核验与严格余量

配套程序生成 $\Theta$，把每个有效单元的初值设为整数 $2\cdot10^6$。每一步将有效单元上的数组更新为 $\lceil Aw\rceil+\lceil Bw\rceil$。程序用前缀和计算上述两式，相应分母为 $2RT$ 和 $2T(P+k)$。倒数向上取整，转移比例向下取整以保证同号矩阵的上界。所有乘法均使用取整后的精确阶梯值及其增量。

执行六步后，程序得到正数组 $w$。第七步核验全部 246512 个有效单元均满足 $\lceil Aw\rceil+\lceil Bw\rceil\le(497/500)w$。取正值的阶梯增量共有 21 个。程序 `verify_gap_schur.py` 仅使用 Python 标准库。

对每个 $n\ge500000$，两个归一化矩阵块的上界均小于 $499/500$，因为

```math
(1+2H/n)\max\{199/200,497/500\}<499/500.
```

对称的逐项非负混合矩阵 $M$ 满足 $Mv\le(499/500)v$，其中 $v>0$。在其二次型上应用 $2|x_i x_j|\le(v_j/v_i)x_i^2+(v_i/v_j)x_j^2$，即得所需的 Schur 上界。同号矩阵的估计本身是平方和序下的不等式。

## 端点处的严格余量

这个有限数组也能处理比 $A_0$ 稍大的带宽比例，从而能在下极限条件中包含等号。取

$$
p=1/125,\qquad q=799/100000,\qquad
\rho=(1-p)/(1-q)=99200/99201 .
$$

设 $b/n\le A_1=1-q$。将每个非零偏移的归一化深度 $x=r/n$ 换成 $x'=\rho x+1-\rho$，使所有深度落在 $[p,1)$。用变换后的深度确定网格单元，取 $\theta_\ell=\Theta(\rho\ell/n)$。这个仿射变换保持等差与等和关系。将间隙表示为两个带符号深度差之差或两个深度和之差的绝对值的一半，所得公式也保持成立。变换后的深度和或带符号差在每一支上以 $2\rho/n$ 为步长，因此每个单元至多含 $n/(2\rho H)+1$ 项。

对 $x\ge q$ 有 $x'/x\le p/q$。因此，任意真实深度和的倒数至多为变换后相应深度和倒数的 $p/q$ 倍。在 Schur 向量中保留 $1/\sqrt{r+s}$，用变换后的单元选取 $w$。前面两项网格估计中的 $1+2H/n$ 就可换成 $(p/q)(1/\rho+2H/n)$。由此 (F3) 中混合块与同号块的范数均至多为

$$
\frac{199}{200}\frac pq\left(\frac1\rho+\frac{1000}{500000}\right)
=\frac{98902403}{99076000}.
$$

由 $w_i+w_j$ 归一化后，(F1) 楔度量差中的 $-1$ 至多损失 $1/(2qn)\le1/7990$。所以剩余系数至少为

$$
1-\frac{98902403}{99076000}-\frac1{7990}
=\frac{161197}{99076000}>\frac3{2000}.
$$

中央标签只贡献对角度量项。应用 (F2) 后再减去式 (1) 的右侧，所得 Gram 矩阵半正定，式 (1) 得证。

## 从相邻阶数到极限

固定 $b$，将 $\Phi_{j,b},D_{j,b}$ 简记为 $\Phi_j,D_j$。原始对角线移位矩阵彼此正交，故 $D_j=\sum_{i<l}(j-|i|)(j-|l|)z_{il}^2$。设 $n>m\ge N_0$ 且 $b/m\le A_1$。在 $j$ 阶，式 (1) 右侧求和中每项的系数比 $D_j-D_{j-1}$ 的对应系数大一。因此逐阶相加得到

**(2)**

$$
\Phi_n-\Phi_m\succeq_{\rm SOS}\kappa(D_n-D_m)
\succeq_{\rm SOS}\delta D_n,\qquad
\delta=\kappa[1-(m/n)^2].
$$

第二个不等式来自对每个偏移都成立的 $(m-|i|)/(n-|i|)\le m/n$。取 $`t=\max\{1,\gamma_{m,b}\}`$。恒等式

$$
\begin{aligned}
\Phi_n+(t-\delta-1)D_n
={}&[\Phi_m+(t-1)D_m]+[\Phi_n-\Phi_m-\delta D_n]\\
 &+(t-1)(D_n-D_m)
\end{aligned}
$$

将左侧写成三个平方和多项式之和。故 $`\gamma_{n,b}\le\max\{1,\gamma_{m,b}\}-\delta`$。

取 $0<a<s\le A_1$、$`b=\lfloor an\rfloor`$、$`m=\lceil an/s\rceil`$，于是 $b/m\le s$。对两组阶数分别取乘子极限，只要 $\gamma(a)\ge1$ 就有

**(3)**

$$
\gamma(s)\ge\gamma(a)+\kappa[1-(a/s)^2].
$$

右边严格大于一，迫使极限不等式中较小阶数一侧的最大值取为 $\gamma(s)$。若某个 $a<A_1$ 满足 $\gamma(a)=1$，式 (3) 与单调性即给出对每个 $a<s<1$ 都有 $\gamma(s)>1$。所以，正长度单位水平区间的左端点必有 $a_-\ge A_1$。再用 $a_-\le\liminf_n b_{\rm SOS}(n)/n$，可知只要下极限严格低于 $A_1$，就有 $a_-=a_+$，带宽比收敛。这包含下极限恰等于 $124/125$ 的情形。

无条件收敛仍待证明。配套两篇笔记推导了极限乘子等于一的区间具有正长度时必须满足的条件。[对偶秩与变分](toeplitz-unit-level-duals.zh-CN.md) · [迹范数紧性](toeplitz-dual-compactness.zh-CN.md)

从仓库根目录用启用断言的 Python 运行以下命令。第一份证书程序依赖 Python 标准库。第二份通过 NumPy 整数直接计算核矩阵乘积，独立核验全部网格单元，并检查中间结果不会超出整数范围。[标准库证书](../code/toeplitz/verify_gap_schur.py) · [独立矩阵复算](../code/toeplitz/recheck_gap_schur_matrix.py)

```sh
python code/toeplitz/verify_gap_schur.py
python code/toeplitz/recheck_gap_schur_matrix.py
```
