# Toeplitz 矩阵平方和带宽的连续变分问题

[English](toeplitz-sos-bandwidth-limit.md) · **简体中文**

> 后续固定带宽比较加强了本文的收敛条件。只要带宽比的下极限严格小于 $0.99201$，该比值就收敛。[固定带宽定理与证书](toeplitz-fixed-band-order.zh-CN.md) · [单位乘数的对偶检验](toeplitz-unit-level-duals.zh-CN.md) · [迹范数紧性](toeplitz-dual-compactness.zh-CN.md)

设 $X,Y$ 为实 $n$ 阶 Toeplitz 矩阵，偏移 $|i|>b$ 的对角线系数均为零。记其 Böttcher–Wenzel 多项式为

```math
F_{n,b}=2\bigl(\|X\|_F^2\|Y\|_F^2-\langle X,Y\rangle_F^2\bigr)-\|XY-YX\|_F^2 .
```

记 $b_{\rm SOS}(n)$ 为上式可表示为实多项式平方和的最大半带宽。将外侧对角线系数置零可知，可行带宽构成从零开始的整数区间。

**主要结论。** 将系数 $2$ 换成 $2\lambda$，在全部多项式平方和表示中求最小的非负乘数 $\lambda$。对每个比例 $b/n\to a<1$，这个最小值都收敛到同一个连续非减函数 $\gamma(a)$ 的值。该函数可由实截断卷积算子上的变分问题刻画，其中允许全部 Gram 表示及其 Plücker 修正。

**对原系数的推论。** $b_{\rm SOS}(n)/n$ 的每个聚点均属于 $\gamma=1$ 的闭区间。若该区间长度为正，则其左端点至少为下文定义的 $`A_*\approx0.93328608`$。特别地，只要带宽比例的下极限严格小于 $A_*$，原题所问的极限就存在。目前仍未确定在 $`A_*`$ 及其右侧是否有非平凡的水平区间，以及区间内的有限阶判据会取哪一边。

乘数上界用到两个实 Fourier 窗口，其四次幂之和恒为一。另一条有限阶比较将非中心对角线向中心移动，同时缩小矩阵阶数，从而放大对偶证书中的严格违例。最后构造一个非平方和增量。它出现在同一种阶数变化下，带宽比例也严格小于一，因此不能依靠对所有带宽一律证明增量为平方和来延伸该比较。

## 最小平方和乘数的收敛

记 $`V_{n,b}=\mathbb R^{\{-b,\ldots,b\}}`$，赋予它欧氏范数。本节将 Toeplitz 基逐个归一化。令 $S_i$ 为仅在第 $i$ 条对角线上取值 $1$ 的 $n$ 阶矩阵，置 $A_i=S_i/\sqrt{n-|i|}$。对 $x\in V_{n,b}$，记 $A(x)=\sum_i x_iA_i$。设 $\gamma_{n,b}$ 为使

```math
\gamma\|x\wedge y\|^2-\tfrac12\|[A(x),A(y)]\|_F^2
```

可表示为实多项式平方和的最小 $\gamma\ge0$。因此，带宽问题中的平方和条件恰为 $\gamma_{n,b}\le1$。当 $b=0$ 时取 $\gamma_{n,0}=0$。

对 $0<a<1$，取 $V_a=L^2([-a,a];\mathbb R)$，令 $\omega(s)=1-|s|$，并将系数函数在 $[-a,a]$ 外延零。对 $x\in V_a$，记 $T(x)$ 为 $L^2(0,1)$ 上核为 $x(r-t)/\sqrt{\omega(r-t)}$ 的 Hilbert–Schmidt 算子。由于各差值 $s$ 对应的线段长度为 $\omega(s)$，映射 $x\mapsto T(x)$ 保持内积。设 $\gamma(a)$ 为使

```math
\gamma\|x\wedge y\|^2-\tfrac12\|[T(x),T(y)]\|_{\rm HS}^2
```

在 $V_a$ 的每个有限维线性子空间上都可表示为平方和的最小 $\gamma\ge0$，子空间可采用任意线性坐标。置 $\gamma(0)=0$。

**命题。** 函数 $\gamma(a)$ 非减，在每个 $A<1$ 的区间 $[0,A]$ 上都是 Lipschitz 函数。对任意整数阶数序列 $n\to\infty$ 和半带宽 $0\le b\le n-1$，只要 $b/n\to a<1$，就有

$$
\gamma_{n,b}\longrightarrow\gamma(a).
$$

因此，若 $\gamma(a)<1$，则 $b=\lfloor an\rfloor$ 的形式在充分大阶为平方和。若 $\gamma(a)>1$，则该形式在充分大阶为非平方和。从本命题进一步推出精确带宽阈值的收敛，还需处理可能存在的区间 $\gamma(a)=1$。

### 交换子项的 Gram 核

通过 $e_i\wedge e_j\mapsto(e_i\otimes e_j-e_j\otimes e_i)/\sqrt2$ 将楔坐标等距嵌入反对称张量，并在连续情形采用到 $L^2([-a,a]^2)$ 的相应嵌入。在这些张量坐标下，记交换子项 $`\frac12\|[\cdot,\cdot]\|^2`$ 的算子为 $C_n$ 和 $C_\infty$，并让它们在对称张量上为零。对带符号的标签 $s,t$，当 $s>0>t$ 时置 $\sigma(s,t)=1$，当 $t>0>s$ 时置 $\sigma(s,t)=-1$，其余情形置零。对 $|s|,|t|,|u|,|v|<1$ 定义

$$
K(s,t,u,v)=
\frac{\sigma(s,t)\sigma(u,v)
\min(|s|,|t|,|u|,|v|,1-|s|,1-|t|,1-|u|,1-|v|)}
{2\sqrt{\omega(s)\omega(t)\omega(u)\omega(v)}} .
$$

当 $A<1$ 时，此核在 $[-A,A]^4$ 上满足 Lipschitz 条件。分子的绝对值受 $\min(|s|,|t|,|u|,|v|)$ 控制，因此跨越符号分界时仍满足该条件，且分母有远离零的一致下界。在有序张量坐标中，$`C_n`$ 的矩阵元为

```math
(C_n)_{ij,kl}=\frac1n K(i/n,j/n,k/n,l/n)\,\mathbf 1_{\{i+j=k+l\}}.
```

事实上，该矩阵元是 $\langle[A_i,A_j],[A_k,A_l]\rangle_F/4$。两交换子所在对角线的偏移分别为各自的两个标签之和，偏移不同时内积为零。标签异号时，交换子对角线两端有两个符号相反、长度同为 $\min(|i|,|j|,n-|i|,n-|j|)$ 的区间。Frobenius 内积的绝对值按两长度的较小者取两倍，再乘四个归一化因子，符号由两对标签的次序决定。

连续配对使用同一个核，在约束 $s+t=u+v$ 下积分。具体而言，将张量延零后，其双线性形式为

```math
\int_{\mathbb R^3} K(s,t,u,s+t-u)\,z(s,t)\,z'(u,s+t-u)\,ds\,dt\,du .
```

为验证该式，对交换子核输出点 $(r,v)$ 置 $d=r-v$。用张量 $z$ 表示 $[T(x),T(y)]/\sqrt2$ 得到

```math
\tfrac12\int \frac{z(s,d-s)}{\sqrt{\omega(s)\omega(d-s)}}
\bigl(\mathbf1_{\{0\le r-s\le1\}}-\mathbf1_{\{0\le r-(d-s)\le1\}}\bigr)\,ds .
```

此处 $r$ 与 $r-d$ 均在 $[0,1]$ 内。标签同号时，两个示性函数相等。若 $s>0>t=d-s$，在允许的 $r$ 区间内，示性函数之差在最前的一段为 $-1$、在最后的一段为 $1$、其余处为零。这两段的长度均为 $\min(|s|,|t|,1-|s|,1-|t|)$。交换 $s,t$ 得到相反的值。将两个这样的区间函数的乘积对 $r$ 积分，即得上述配对。对固定坐标和的区间使用 Schur 界也证明该算子有界，因为标签限制在 $[-A,A]$ 时每个区间长度至多为 $2A$。

### 连续乘数与下界

在任意固定的有限维系数空间上，平方和条件是闭的。实多项式平方的最高次部分不能相消，因此四次式的每个平方项在平方前至多二次。原式在 $x=0$ 和 $y=0$ 时消失，故每个这样的多项式都是双线性式，又因在 $x=y$ 时消失而成为交替双线性式。故平方和有楔坐标上的半正定 Gram 表示。其在 $i<j$ 处的对角元就是 $x_i^2y_j^2$ 的系数。系数逐项收敛使这些对角元有界，而半正定性使每个非对角元的绝对值至多为对应对角元的几何平均数。对 Gram 矩阵取收敛子列便得闭性。有界的交换子 Gram 在全部有限子空间上给出乘数的共同上界。逐个子空间应用闭性，可知定义各乘数的下确界都能达到，定义 $\gamma(a)$ 的下确界亦然。

当 $a>0$ 时，从 $L^2([-1,1])$ 到 $V_a$ 的酉映射为 $x(s)\mapsto a^{-1/2}x(s/a)$。在固定的参照空间中，连续交换子 Gram 的核为 $a K(as,at,au,av)$，仍带同一个坐标和约束。当 $a=0$ 时，在参照空间上取零 Gram 算子。正参数时的因子 $a$ 来自三个积分变量的换元和四个逆平方根因子。当 $a$ 变到 $a'$ 时，该核一致变化 $O_A(|a-a'|)$。按坐标和逐区间应用 Schur 界，算子范数也有相同量级的误差。若两个交换子 Gram 在同一空间上相差的算子范数至多为 $\epsilon$，则任意一者的乘数证书加上 $\epsilon$ 倍的楔空间恒等算子，即得另一者的证书。在每个有限子空间上应用此结论，就得到 Lipschitz 连续性。限制变量则给出单调性。

设 $n\to\infty$ 且 $b/n\to a>0$。将每个 $f\in V_a$ 在区间外延零，并使用同一个线性采样映射

```math
(J_n f)_i=\sqrt n\int_{(i-1/2)/n}^{(i+1/2)/n}f(s)\,ds,\qquad |i|\le b .
```

各单元互不重叠，故由 Cauchy–Schwarz 不等式有 $`\|J_n\|\le1`$。若 $f$ 光滑且紧支撑在 $(-a,a)$ 中，与支撑集相交的单元最终都被保留。在下标为 $r,t$ 的物理网格单元上，$`A(J_n f)`$ 的阶梯核等于 $f$ 在以 $(r-t)/n$ 为中心的系数单元上的平均值除以 $\sqrt{\omega((r-t)/n)}$。由 $(-1,1)$ 内紧区间上的一致连续性以及区间外的零延拓，此核按 Hilbert–Schmidt 范数收敛到 $T(f)$。矩阵与连续核的表示均保范数，由收缩估计和稠密性，上述收敛对每个 $f\in V_a$ 成立。对固定的有限组函数，各内积收敛，由 $`\|UV\|_{\rm HS}\le\|U\|_{\rm HS}\|V\|_{\rm HS}`$，相应的交换子也按 Hilbert–Schmidt 范数收敛。若离散乘数的下极限有限，沿趋于它的子列，用 $`J_n`$ 将离散平方和四次式拉回到这组函数的张成空间。逐系数收敛和闭性给出该空间上的连续证书。故 $`\gamma(a)\le\liminf\gamma_{n,b}`$。下极限为无穷或 $a=0$ 时该不等式直接成立。

### 用两个实 Fourier 窗口证明上界

固定 $a'>a$ 且 $a'<1$。取实 Lipschitz 函数 $0\le\zeta\le1$，其支撑集紧含于 $(-a',a')$，且在 $[-a,a]$ 的邻域上等于 $1$。取实偶、光滑的 $2\pi$ 周期函数 $\eta_0,\eta_1$，使 $\eta_0$ 在 $\pi$ 的邻域上为零，$`\eta_1`$ 在 $0$ 的邻域上为零，且 $\eta_0^4+\eta_1^4=1$。例如，取满足消失条件且每点至少有一个严格为正的两个非负光滑函数，再各自除以它们四次幂之和的四次方根。令 $\phi_0,\phi_1$ 分别是 $\eta_0(\theta)$ 和 $\eta_1(\theta+\pi)$ 在 $(-\pi,\pi)$ 外延零后的 Fourier 逆变换，逆变换系数取 $1/(2\pi)$。它们都是实偶的 Schwartz 函数。定义到 $V_{a'}$ 中的实线性映射

```math
E_0 u(s)=\sqrt n\,\zeta(s)\sum_i u_i\phi_0(ns-i),\qquad
E_1 u(s)=\sqrt n\,\zeta(s)\sum_i (-1)^i u_i\phi_1(ns-i).
```

略去 $\zeta$ 时，Plancherel 恒等式给出离散频率圆周上的范数平方乘子 $\eta_0^2,\eta_1^2$，其中第二个来自 $(-1)^i$ 产生的 $\pi$ 平移。乘以 $\zeta$ 只能减小范数。因而在有序张量上有

$$
\sum_{\nu=0}^1 (E_\nu\otimes E_\nu)^*(E_\nu\otimes E_\nu)\preceq I .
$$

证明此式时，先将输入延零至 $\ell^2(\mathbb Z)$，再使用正算子张量积的单调性。由 Cauchy–Schwarz，不同频率 $(\theta,\psi)$ 处的两个乘子之和满足 $\sum_\nu\eta_\nu(\theta)^2\eta_\nu(\psi)^2\le1$。此不等式也适用于反对称张量。

计算交换子 Gram 的拉回时，先略去交错符号，记 $\phi$ 为任一个逆变换。置 $K_\zeta(s,t,u,v)=K(s,t,u,v)\zeta(s)\zeta(t)\zeta(u)\zeta(v)$ 并在外部延零，所得核在全空间上满足 Lipschitz 条件。记 $r=i+j-k-l$。拉回的矩阵元是

```math
\frac1n\int_{\mathbb R^3}
K_\zeta\!\left(\frac{i+x}{n},\frac{j+y}{n},\frac{k+z}{n},
\frac{l+x+y-z+r}{n}\right)
\phi(x)\phi(y)\phi(z)\phi(x+y-z+r)\,dx\,dy\,dz .
```

若以 $K_\zeta$ 在 $(i,j,k,l)/n$ 的值代替积分中的核，则单个矩阵元的误差至多为 $`\mathop{\mathrm{Lip}}\nolimits(K_\zeta)e_r/n^2`$，其中

```math
e_r=\int_{\mathbb R^3} (|x|+|y|+|z|+|x+y-z+r|)
|\phi(x)\phi(y)\phi(z)\phi(x+y-z+r)|\,dx\,dy\,dz .
```

有 $\sum_{r\in\mathbb Z}e_r<\infty$。这是因为 Schwartz 函数的衰减使 $|\phi(t)|$ 和 $|t\phi(t)|$ 的周期化一致有界，而其余因子可积。对固定的一行，每个 $r$ 对应至多 $2b+1$ 个列指标对。由对称矩阵的绝对行和界，误差的算子范数为 $O_{a',\zeta}(n^{-1})$。

由于 $\phi$ 为偶函数，主项中的四因子积分等于 $(\phi^{*4})(r)$，也就是相应 Fourier 窗口四次幂的第 $r$ 个系数。$`E_1`$ 的交错符号产生 $(-1)^{i+j+k+l}=(-1)^r$，还原了该窗口的 $\pi$ 平移。因此两个主项系数相加，由四次幂单位分解得到 $`\mathbf1_{\{r=0\}}`$。对充分大的 $n$，$`\zeta`$ 在每个输入网格点上都等于 $1$，于是

```math
\left\|C_n-\sum_{\nu=0}^1(E_\nu\otimes E_\nu)^*C_\infty(E_\nu\otimes E_\nu)\right\|
=O_{a',\zeta}(n^{-1}).
```

在楔空间上记 $R_\nu=\bigwedge^2 E_\nu$、$`G=\sum_\nu R_\nu^*R_\nu`$ 以及 $`\Delta=C_n-\sum_\nu R_\nu^* C_\infty R_\nu`$。取 $\lambda=\gamma(a')$，在两个有限维像空间 $E_\nu V_{n,b}$ 上分别选取平方和表示，拉回后相加。再加上以下矩阵给出的楔坐标二次式，即得乘数为 $`\lambda+\|\Delta\|`$ 的离散平方和。

```math
\lambda(I-G)+\|\Delta\|I-\Delta\succeq0 .
```

半正定性来自 $G\preceq I$ 和 $\Delta$ 自伴。此构造只需要两个有限维像空间上的证书。于是对每个固定的 $a'>a$，都有 $\limsup\gamma_{n,b}\le\gamma(a')$。最后令 $a'\downarrow a$ 并使用连续性，命题得证。

## 控制实际带宽的水平集

对任意 $A<1$，上文的收敛在 $0\le b/n\le A$ 上一致。否则可找到误差始终有正下界的序列，再取 $b/n$ 收敛的子列，与命题及 $\gamma$ 的连续性矛盾。对单边上界还可取过渡宽度为 $\delta$ 的截断函数，使它在格点带宽范围内恒为一，且 Lipschitz 常数为 $O(1/\delta)$。上文的 Schur 估计于是给出 $O_A(1/(n\delta))$ 的误差。由局部 Lipschitz 性质，扩大连续带宽所需的代价为 $O_A(\delta)$。取 $\delta=n^{-1/2}$，可得阶为 $n^{-1/2}$ 的一致单边误差上界。

对 $a>0$，函数 $\gamma(a)$ 也有对偶变分刻画。给 $V_a$ 的每个有限维子空间 $U$ 取一组标准正交基，记 $K_U$ 为连续交换子 Gram 在 $\bigwedge^2 U$ 上的压缩。定义 $\mathcal A_U(D)$ 为多项式 $\langle D(x\wedge y),x\wedge y\rangle$。则

```math
\gamma(a)=\sup_{\substack{U\subset V_a\\2\le\dim U<\infty}}
\ \max_{\substack{B\succeq0,\ \mathop{\mathrm{tr}}\nolimits B=1\\ B\perp\ker\mathcal A_U}}
\mathop{\mathrm{tr}}\nolimits(BK_U).
```

由上文对角元有界的论证，锥 $\mathbb S_++\ker\mathcal A_U$ 是闭的。核由全部二次 Plücker 关系张成。将两个子式的乘积按四个标签构成的多重集分组。若有标签重复，每组至多有一个非零乘积。若四个标签互异，三个配对满足标准三项关系，其中两个配对线性独立，因为四列分别取 $(e_1,e_1,e_2,e_2)$ 和 $(e_1,e_2,e_1,e_2)$ 时，会分别令这两个乘积中的一项为零而另一项非零。这里 $e_1,e_2$ 为 $\mathbb R^2$ 的标准基。因此每个四元组恰有一个独立关系。在迹内积下，上述闭锥的对偶是半正定锥与 $\ker\mathcal A_U$ 的正交补的交。若 $\lambda I-K_U$ 不在该锥内，取分离泛函并把非零半正定分离矩阵的迹归一化为一，即得固定 $U$ 上的公式。再对 $U$ 取上确界。

两个方向的比较也可以逐个对偶检验验证。对任意系数线性映射 $`E`$ 和对偶检验 $`B`$，置 $`R=\bigwedge^2 E`$。推前 $`RBR^*`$ 半正定，并消去目标空间上的全部关系，因为消失二次式经 $`R`$ 拉回后在源空间的可分解楔上仍然消失。在窗口比较中，任取迹为一的离散检验 $`B`$，在 $`U_\nu=E_\nu V_{n,b}`$ 上置 $`B_\nu=R_\nu B R_\nu^*`$。于是 $`\sum_\nu\mathop{\mathrm{tr}}\nolimits B_\nu=\mathop{\mathrm{tr}}\nolimits(BG)\le1`$，且

```math
\mathop{\mathrm{tr}}\nolimits(BC_n)\le\sum_\nu\mathop{\mathrm{tr}}\nolimits(B_\nu K_{U_\nu})+\|\Delta\|
\le\gamma(a')+\|\Delta\|.
```

反过来，固定有限维空间 $U\subset V_a$，取 $\bigwedge^2 U$ 上任一迹为一的检验 $B$。置 $R_n=\bigwedge^2(J_n|_U)$。基函数内积的收敛给出 $R_n^*R_n\to I$，基函数交换子及其内积的收敛给出 $`R_n^*C_n R_n\to K_U`$。在固定的有限维空间上，两式均按算子范数收敛。因此 $`R_n B R_n^*`$ 的迹趋于一，经迹归一化后，其离散目标值趋于 $`\mathop{\mathrm{tr}}\nolimits(BK_U)`$。对 $U$ 取上确界无需各子空间有共同的最优解。

此前五分之四定理的证明给出 $\gamma(4/5)<1$。其显式 Plücker 证书中，来源混合块、中间混合块、接收修正的混合块的渐近余量分别至少为 $17/10400$、$`1/400`$ 和 $131/2000-1/16=3/1000$。同号块及含零标签的块余量更大。取 $b=\lfloor4n/5\rfloor$ 时，有限阶证书的最小特征值至少为 $17/10400-9/(8n)$。在每个充分大的阶数都可从证书中减去该下界乘以单位矩阵，再用乘数收敛定理得到 $\gamma(4/5)\le1-17/10400$。另一方面，固定比例非平方和定理给出某个 $a_{\rm hi}<1$，满足 $\gamma(a_{\rm hi})>1$。该证明中的截断 Hankel 核在两个角块上已经给出有限维的连续非平方和限制。记 $g_x^\pm$ 为支撑在 $[1/q,q]$ 上的两个截断 Hankel 轮廓。在长度 $2q$ 的区间中反转第二个角块的坐标，然后酉伸缩至 $(0,1)$。在本文的归一化下，系数函数在 $s\ne0$ 处为 $`2q\sqrt{\omega(s)}\,g_x^{\mathop{\mathrm{sgn}}\nolimits(s)}(2q(1-|s|))`$，在 $s=0$ 处取零。其支撑位于 $1/2\le |s|\le a_{\rm hi}=1-1/(2q^2)$。对这个固定子空间应用闭性，就得到严格的乘数间隔。[五分之四证书](banded-toeplitz-bw.zh-CN.md) · [固定带宽比例的非平方和定理](laguerre-band-obstruction.zh-CN.md)

定义

```math
a_-=\sup\{a<1:\gamma(a)<1\},\qquad
a_+=\inf\{a<1:\gamma(a)>1\}.
```

由连续性和单调性，$`\gamma^{-1}(\{1\})=[a_-,a_+]`$，且 $4/5<a_-\le a_+<a_{\rm hi}<1$。当比例小于 $a_-$ 时，严格小于一的乘数给出所有充分大阶数上的平方和。当比例大于 $a_+$ 时，乘数严格大于一，得到所有充分大阶数上的非平方和。再用带宽的限制关系可得

$$
a_- \le \liminf_n\frac{b_{\rm SOS}(n)}{n}
\le \limsup_n\frac{b_{\rm SOS}(n)}{n}\le a_+ .
$$

若两端点相等，则实际带宽比例收敛。若区间长度为正，即使乘数一致收敛，也不能仅由此判定区间内部 $\gamma_{n,b}-1$ 的符号。同样的论证适用于 $\gamma$ 值域内部的任意目标系数 $\lambda$。除了水平区间具有正长度的那些系数以外，相应的临界带宽比例都有极限。这样的例外系数至多可数，因为各个水平区间的内部两两不交。

端点本身还可由有限阶带宽精确刻画。记 $`b_\lambda(n)=\max\{b:\gamma_{n,b}\le\lambda\}`$。取 $0<\varepsilon<1$，先在目标系数 $1\pm\varepsilon$ 固定的条件下对阶数取极限。无论下式中 $\mathop{\rm Lim}$ 取下极限还是上极限，都有

$$
\lim_{\varepsilon\downarrow0}\mathop{\rm Lim}_{n\to\infty}\frac{b_{1-\varepsilon}(n)}n=a_-,
\qquad
\lim_{\varepsilon\downarrow0}\mathop{\rm Lim}_{n\to\infty}\frac{b_{1+\varepsilon}(n)}n=a_+ .
$$

对第一个等式，每个 $a<a_-$ 在 $\varepsilon>0$ 充分小时都有 $\gamma(a)<1-\varepsilon$，而每个 $a>a_-$ 对任意 $\varepsilon>0$ 均有 $\gamma(a)>1-\varepsilon$。两侧分别应用有限阶的严格比较，再趋近端点即可。第二个等式用到 $a_+$ 左侧的 $\gamma(a)\le1$ 和右侧的 $\gamma(a)>1$。这两个迭代极限精确描述允许乘数发生任意小偏移时的临界带宽。

## 改变阶数可放大很小的平方和障碍

将上文的对偶公式用于归一化移位生成的有限维欧氏系数空间。忽略迹归一化时，对偶可行矩阵是与楔坐标多项式映射之核正交的半正定矩阵。在系数线性映射的二次外幂下作推前，这两项性质均保持，因为一个关系式的拉回依旧在可分解楔上消失。下文分别使用归一化移位及原始 Toeplitz 系数。前者对应交换子 Gram 矩阵 $K$，后者的楔范数矩阵是 $`\mathop{\mathrm{diag}}\nolimits(w_iw_j)`$，其中 $w_i=n-|i|$。

记 $L_A=\tfrac12\log(1/(1-A))$、$`M_A=A/(2-A)=\tanh L_A`$。令 $`L_*>1`$ 为方程 $`(L_*-1)^2=1-\tanh L_*`$ 的唯一解，并令 $`A_*=1-e^{-2L_*}`$。在 $L=1$ 时左端小于右端，而在充分大的 $L$ 处左端大于右端。两端在 $(1,\infty)$ 分别严格递增和严格递减，故有唯一交点。该阈值约为 $0.93328608$，且严格大于 $0.93$。后一结论可用 $e^{8/3}>\sum_{k=0}^7(8/3)^k/k!>100/7$ 核验，由此得 $L_{0.93}<4/3$。如果 $L_{0.93}>1$，它超出一的部分的平方小于 $1/9<14/107=1-M_{0.93}$。

**有限阶比较。** 固定 $1/2<A<A_*$，并记

$$
\theta=\frac{L_A}{2L_A-M_A},\qquad
\kappa=\tfrac12(1-\theta L_A),
\qquad
C_A=\frac{\sqrt2}{(1-A)^2}.
$$

由 $L_A>\tanh L_A$ 得 $0<\theta<1$。又有 $L_A^2<2L_A-M_A$，故 $\theta L_A<1$。当 $L_A>1$ 时，该不等式等价于 $(L_A-1)^2<1-M_A$，当 $L_A\le1$ 时则由 $M_A<L_A$ 直接得到。

存在只依赖 $A$ 的 $n_0(A)$，使以下比较对每个 $n\ge n_0(A)$ 成立。设 $b/n\le A$，整数 $k$ 满足 $1\le k<b$ 和 $k\le\kappa(n-b)$。令

$$
E=\gamma_{n,b}-1+\kappa\frac{k}{n}-C_A\left(\frac{k}{n}\right)^{3/2}.
$$

如果 $E>0$，则 $\gamma_{n-2k,b-k}\ge1+E$。

**证明。** 在混合楔坐标 $z_{+i,-j}$ 中，交换子矩阵按偏移 $i-j$ 分块。各指标为正，块内的归一化元素为

$$
K_{(i,j),(p,q)}
=\frac{\min(i,j,n-i,n-j,p,q,n-p,n-q)}
{\sqrt{(n-i)(n-j)(n-p)(n-q)}}\quad
(i-j=p-q).
$$

其余元素为零。令 $P$ 为只保留 $|i|>k$ 的系数标签所诱导的楔坐标投影。每个混合块删除至多 $k$ 行，被删行的元素至多为 $k/(n-b)^2$，每块至多有 $b$ 行。于是逐块估计 Frobenius 范数，得到

```math
\|K-PKP\|\le \frac{k\sqrt{2bk}}{(n-b)^2}
\le C_A(k/n)^{3/2}.
```

将归一化的对偶最优解投影为 $PBP$，所得矩阵仍正交于 Plücker 关系，且迹至多为一。如果 $\gamma_{n,b}-C_A(k/n)^{3/2}>0$，其迹为正，可以重新归一化。因此保留变量上的临界系数至少为 $\gamma_{n,b}-C_A(k/n)^{3/2}$。由 $E>0$ 及 $\kappa k/n<1$，这里的下界确实为正。

在保留的标签上改用未缩放的楔坐标 $z_{ij}=x_i y_j-x_jy_i$。令 $c=n-b$，将阶数改为 $n-2k$，并把 $\pm i$ 映为 $\pm(i-k)$。对角线权重 $w_{\pm i}=n-i$ 以及混合交换子的长度 $t_{ij}=\min(i,j,n-i,n-j)$ 均减去 $k$，因为 $i,j>k$ 且 $c>k$。偏移 $i-j$ 保持不变。每块中，任意一对对应的未归一化元素也减去 $k$，因为 $\min(t_{ij}-k,t_{pq}-k)=\min(t_{ij},t_{pq})-k$。记新阶数的多项式在重标号后为 $F'$，则有恒等式

$$
\tfrac12(F_{n,b}|_P-F')=k\left[D(z)-k\sum_{i<j}z_{ij}^2\right],
\quad
D(z)=\sum_{i<j}(w_i+w_j)z_{ij}^2-\sum_d\left(\sum_{i-j=d}z_{+i,-j}\right)^2 .
$$

下面证明 $D(z)-\kappa\sum_{i<j}(w_i+w_j)z_{ij}^2$ 为平方和。分别把两侧标签改按深度 $r=n-i$ 编号，深度在 $[c,h]\cap\mathbb Z$ 中，其中 $h=n-k-1$。记 $W_{rs}$ 为混合楔坐标，$`U_{r,r+\ell}`$ 和 $V_{s,s+\ell}$ 为两侧按深度递增取向的同号楔坐标。Plücker 恒等式给出

$$
W_{rs}W_{r+\ell,s+\ell}
=W_{r,s+\ell}W_{r+\ell,s}+U_{r,r+\ell}V_{s,s+\ell}.
$$

固定差 $s-r$ 的每个不同楔坐标乘积都在左边以某个 $\ell>0$ 出现一次。右边第一个乘积恰遍历固定和的每个不同楔坐标乘积。加上保持原值的平方项，得到

```math
\sum_d\left(\sum_{s-r=d}W_{rs}\right)^2
=
\sum_\sigma\left(\sum_{r+s=\sigma}W_{rs}\right)^2
+2\sum_{\ell\ge1}\left(\sum_rU_{r,r+\ell}\right)
                 \left(\sum_sV_{s,s+\ell}\right).
```

将上述恒等式应用于原平方和的 $\theta$ 比例。对剩下的比例，按固定差分组，用带权 Cauchy–Schwarz 得到混合楔坐标上的上界

$$
L_n\sum_{r,s}(r+s)W_{rs}^2,\qquad
L_n=\frac{1}{2c}+\frac12\log\frac{n}{c}.
$$

确实，必要时交换两侧符号，每组有 $s=r+|d|$，而 $\sum_r(2r+|d|)^{-1}\le L_n$。给定 $\sigma$，满足 $r+s=\sigma$ 的有序深度对数除以 $\sigma$，其最大值为 $(h-c+1)/(h+c)$。分别在 $\sigma=h+c$ 两侧计数即可得到该界。因此转移后的混合平方和至多为 $M_n\sum_{rs}(r+s)W_{rs}^2$，其中 $M_n=(n-c)/(n+c-1)$。同号部分先用 $u^2+v^2-2uv=(u-v)^2$，再对每个固定间距 $\ell$ 用带权 Cauchy–Schwarz。所得系数上界为

$$
\sum_{r=c}^{h-\ell}\frac{1}{2r+\ell}
\le L_n.
$$

每次用 Cauchy–Schwarz 都对应正对角矩阵减去秩一矩阵的半正定性，因而给出多项式平方和。合并后，混合楔坐标所需系数为 $(1-\theta)L_n+\theta M_n$，同号楔坐标为 $\theta L_n$。对全部允许的 $b,k$，一致有 $L_n\le L_A+1/[2(1-A)n]$ 和 $M_n\le A/(2-A-1/n)$。因此二者的上极限均至多为 $(1-\theta)L_A+\theta M_A=\theta L_A$。故当 $n$ 充分大时，两类系数均至多为 $1-\kappa$。

最后，由 $k\le\kappa c$ 和 $w_i+w_j\ge2c$，在平方和序下 $`\tfrac12(F_{n,b}|_P-F')`$ 至少为 $`\tfrac12\kappa k\sum_{i\lt j}(w_i+w_j)z_{ij}^2`$。又有 $w_i+w_j\ge(2/n)w_iw_j$。取保留变量上迹为一的归一化坐标对偶最优解 $B_{\rm norm}$。置 $`T=\mathop{\mathrm{diag}}\nolimits\sqrt{w_iw_j}`$，则原始坐标中的对偶为 $B_{\rm raw}=T^{-1}B_{\rm norm}T^{-1}$，它与 $T^2$ 的配对为一。由于 $T$ 是 $`\mathop{\mathrm{diag}}\nolimits\sqrt{w_i}`$ 的二次外幂，坐标变换保持 Plücker 正交性。原始坐标对偶对 $\tfrac12F'$ 的取值至多为

$$
1-\gamma_{n,b}+C_A(k/n)^{3/2}-\kappa k/n=-E.
$$

记该对偶与新对角度量 $`\mathop{\mathrm{diag}}\nolimits((w_i-k)(w_j-k))`$ 的配对为 $\tau$。由于新度量正定且不超过 $T^2$，有 $0<\tau\le1$。以 $\tau$ 除原始坐标对偶，使它对新度量归一化，再对缺失的新标签补零。所得对偶对 $F'/2$ 的取值至多为 $-E/\tau$，故 $\gamma_{n-2k,b-k}\ge1+E/\tau\ge1+E$。


### 原系数下的条件收敛

设 $`1/2\lt a\lt A_*`$ 且 $`\gamma(a)=1`$，在 $`a`$ 和 $`A_*`$ 之间取 $A$。置 $b=\lfloor an\rfloor$、$`k=\lfloor\varepsilon n\rfloor`$，其中 $\varepsilon>0$ 固定且充分小。由前述乘数收敛定理，$`\gamma_{n,b}=1+o(1)`$。取 $`\varepsilon<\min\{a/2,\kappa(1-A),(\kappa/(2C_A))^2\}`$ 并将它固定。对一切充分大的 $n$，整数参数均满足假设，新阶数趋于无穷，且 $E\to\kappa\varepsilon-C_A\varepsilon^{3/2}>0$。因此可用有限阶比较，再用新阶数的乘数收敛性得到

```math
\gamma\!\left(\frac{a-\varepsilon}{1-2\varepsilon}\right)
\ge 1+\kappa\varepsilon-C_A\varepsilon^{3/2}>1.
```

新比例的极限比 $a$ 大 $(2a-1)\varepsilon/(1-2\varepsilon)$。对任意 $a<c<1$，先固定一个充分小的 $\varepsilon$，使新比例的极限小于 $c$。由上式和单调性便有 $\gamma(c)>1$。特别地，若 $`a_-\lt A_*`$，在 $`a_-`$ 处应用此结论就有 $`a_-=a_+`$。由于 $`a_-\le\liminf_n b_{\rm SOS}(n)/n`$，只要下极限严格小于 $`A_*`$，临界带宽比例就收敛。等价地，若上下极限不同，它们必定都至少为 $A_*$，且属于 $\gamma$ 同一个长度为正的水平区间。

## 固定比例深度窗口上的非平方和增量

将每次深度缩减所产生的差多项式都证明为平方和，以此建立不同阶数间的单调性，这一途径存在明确的障碍。即使只考虑保留深度远离零点、且深度上下界之比固定的角部矩阵，障碍仍然存在。

使用连续 Hankel 角块表示。在固定的有限组实变量 $x,y$ 中，取系数函数 $x^\sigma(u)$ 与 $y^\sigma(u)$，其中 $`\sigma\in\{+,-\}`$，两组函数分别由同一线性映射作用于相应的变量得到。先取截断 Laguerre 构造给出的有界分段光滑函数，共同支撑在固定的紧区间 $[c_0,C]$（$`0\lt c_0\lt C`$）。对应的角块算子为

```math
A_x=\begin{pmatrix}0&H_{x^-}\\H_{x^+}&0\end{pmatrix},
\qquad (H_fh)(s)=\int_0^\infty f(s+t)h(t)\,dt .
```

选择这些系数函数，使得多项式 $\Phi(x,y)=F(A_x,A_y)/2$ 为非平方和。这由前一轮固定比例定理中的 Zhu–Nie 角部反例、有限秩 Laguerre 提升及平方和锥闭性直接得到。整个论证只使用固定的有限组变量。

记 $Z_{\sigma,\tau}(p,q)=x^\sigma(p)y^\tau(q)-y^\sigma(p)x^\tau(q)$，并记 $W=Z_{+,-}$。对支撑在 $[0,C]$ 内的系数函数，定义连续深度增量

```math
\begin{aligned}
\mathcal D(x,y)={}&\frac12\sum_{\sigma,\tau\in\{+,-\}}
\int_0^\infty\int_0^\infty
(p+q)\,Z_{\sigma,\tau}(p,q)^2\,dp\,dq
\\ &-\int_{\mathbb R}
\left(\int_0^\infty W(u+d_+,u+d_-)\,du\right)^2\,dd ,
\end{aligned}
```

其中 $d_+=\max(d,0)$、$`d_-=\max(-d,0)`$。第一项的系数 $1/2$ 使每个楔积坐标对恰计数一次。

对 $t\ge0$，定义 $x_t^\sigma(p)=x^\sigma(p+t)$、$`y_t^\sigma(p)=y^\sigma(p+t)`$（$`p>0`$）。在固定变量的四次多项式意义下，以下恒等式逐系数成立。

**(D1)**

```math
\Phi(x,y)=\int_0^\infty \mathcal D(x_t,y_t)\,dt .
```

先看带权楔积项。Hankel 算子的 Hilbert–Schmidt 内积为 $`\langle H_f,H_g\rangle_{\rm HS}=\int_0^\infty p f(p)g(p)\,dp`$，故

```math
\|A_x\|_{\rm HS}^2\|A_y\|_{\rm HS}^2-\langle A_x,A_y\rangle_{\rm HS}^2
=\frac12\sum_{\sigma,\tau}\int\!\!\int pq Z_{\sigma,\tau}(p,q)^2\,dp\,dq .
```

使用恒等式 $`pq=\int_0^{\min(p,q)}(p+q-2t)\,dt`$，再将积分中的深度变量作平移 $p\mapsto p+t$、$`q\mapsto q+t`$。而交换子的两个对角块，其积分核除转置及符号外均为

```math
(s,v)\longmapsto\int_0^\infty W(s+r,v+r)\,dr.
```

两个块的 Hilbert–Schmidt 范数平方相同。令 $s=t+d_+$、$`v=t+d_-`$，便有

```math
\frac12\|[A_x,A_y]\|_{\rm HS}^2
=\int_0^\infty\int_{\mathbb R}
\left(\int_0^\infty W(u+t+d_+,u+t+d_-)\,du\right)^2\,dd\,dt .
```

即得 (D1)。

在固定的有限维四次多项式系数空间中，$`\mathcal D`$ 对每个系数函数在 $L^2(0,C)$ 中的变化连续。事实上，两个 $L^2$ 函数的张量积在 $L^2((0,C)^2)$ 中连续依赖于两因子，而乘上有界权重 $p+q$ 也保持连续性。对第二项中的算子 $`(KW)(d)=\int_0^\infty W(u+d_+,u+d_-)\,du`$，沿每条对角线用 Cauchy–Schwarz 不等式可得

```math
\|KW\|_{L^2(\mathbb R)}^2\le C\|W\|_{L^2((0,C)^2)}^2.
```

因此，借助函数补零后平移在 $L^2$ 中的连续性，$`\mathcal D(x_t,y_t)`$ 也逐系数连续依赖于 $t$，且当 $t>C$ 时恒为零。

这里的四次多项式均在 $x=0$、$`y=0`$ 和 $x=y$ 时消失。任何平方和表示都必须使用交替双线性式，等价于半正定楔坐标 Gram 表示。在固定的有限组变量中，这些平方和组成闭凸锥。闭性可由每个 Gram 对角元分别对应一个确定的多项式系数、以及半正定不等式将任一非对角元绝对值控制在两个对角元的几何平均值之下得到。若全部 $\mathcal D(x_t,y_t)$ 都是平方和，则 (D1) 的逐系数 Riemann 和及其极限亦为平方和，矛盾。因此存在一个 $`t_*`$，使 $`\mathcal D(x_{t_*},y_{t_*})`$ 为非平方和。其系数函数的支撑可能达到零点，将所有函数截去 $[0,\varepsilon)$ 时，它们在 $\varepsilon\downarrow0$ 下均在 $L^2$ 中收敛。由上述连续性与闭性，可取一个固定 $\varepsilon>0$ 使截断后的多项式仍为非平方和。这证明了存在支撑在固定窗口 $[c,C]$（$`c>0`$）内的连续非平方和深度增量，并且系数函数仍可选为有界分段光滑函数。

### 离散矩阵的推论

对每侧整数深度 $1,\ldots,M$，定义离散深度增量

**(D2)**

```math
D_M=\sum_{\{(\sigma,p),(\tau,q)\}}(p+q-1)z_{\sigma p,\tau q}^{\,2}
-\sum_{d\in\mathbb Z}
\left(\sum_{u\ge1} W_{u+d_+,u+d_-}\right)^2 ,
```

第一项对所有互异的带符号标签的无序对求和，范围外的系数置为零，且 $W_{pq}=z_{+p,-q}$。角部型 $\Phi_M=F_M/2$ 有如下精确分解。

**(D3)**

$$
\Phi_M(x,y)=\sum_{t=0}^{M-1}D_{M-t}(x_{>t},y_{>t}).
$$

其中 $x_{>t}$ 表示在两侧删去不超过 $t$ 的深度变量，并将 $p$ 改记为 $p-t$。证明只需观察，Hankel 角块的交换子核为 $\min(p,q,p',q')$，等于四个深度都超过阈值 $t$ 的整数阈值个数。而带权楔积项的系数 $pq$ 等于 $\sum_{t=0}^{\min(p,q)-1}(p+q-2t-1)$。

将上面固定的连续非平方和深度增量在网格 $p h$ 上采样，其中 $h=C/M$、$`1\le p\le M`$。在原来固定的有限组变量中，将 $h^3 D_M$ 限制到这些采样系数函数，所得多项式逐系数收敛到 $\mathcal D$。第一项是带权重 $ph+qh-h$ 的二重 Riemann 和。第二项则为

$$
h\sum_d\left(h\sum_{u\ge1}
W((u+d_+)h,(u+d_-)h)\right)^2 .
$$

给定实偏移量 $s$，令 $d=\lfloor s/h\rfloor$，并将该式的被积函数视为关于 $s$ 的阶梯函数。由系数函数分段光滑且跳跃点有限，内层和对每个固定 $s$ 收敛于相应积分。也可在每个 $u$ 的网格单元应用控制收敛定理，因为自变量与极限值之差至多为 $2h$。外层阶梯函数有一致上界且支撑在某个共同的紧区间，故对 $s$ 应用控制收敛定理即得所述结论。

因此，当 $M$ 充分大时，采样限制后的多项式均为非平方和。它只使用深度 $p\ge\lceil c/h\rceil>1$ 且 $p\le M$ 的变量。取 Toeplitz 矩阵阶数 $n=2M$，此时两角块互不相交。令 $b=n-\lceil c/h\rceil$。将矩阵阶数减少为 $n-2$，同时把保留的对角线幅度 $i=n-p$ 改为 $i-1$，深度改为 $p-1$，所得半带宽为 $b-1$。由 (D3) 及保留的深度均超过 $1$，这一代换下两个角部型之差恰为 $D_M$。故上述无界阶数序列中，

$$
F_{n,b}/2-F_{n-2,b-1}/2
$$

在这些具体角部变量的限制上已经是非平方和。这里 $b/n\to1-c/(2C)<1$。因此，试图为这一阶数比较的每次差多项式构造平方和证书，并不能适用于全部固定比例带宽。这并不判定原平方和可行性集合的单调性或临界带宽比例的收敛性。

## 收敛结论的范围

两个实 Fourier 窗口的转移定理给出了每个固定带宽比例、每种趋于无穷的阶数序列所共有的极限乘数。对水平集只有一个点的目标系数，它还给出了精确临界带宽的极限。对原系数，若单位水平集具有正长度，它的左端点至少为 $`A_*`$。当 $`A=A_*`$ 时，线性余量 $\kappa$ 等于零。要证明无条件收敛，仍需排除这种水平集，或控制其内部有限阶判据的符号。非平方和增量反例排除了对本文所用的那种深度平移一律构造平方和增量的论证。

随稿的[有限阶精确核验](../code/toeplitz/verify_bandwidth_order_change.py)复现小阶数的系数比较、Plücker 改写及离散角部多项式分解。渐近结论由上文证明给出。全带宽背景及已有的有限阶比较见原始文献。[László，第 5 节](https://arxiv.org/abs/1207.6372) · [Zhu 与 Nie，第 2、4 节](https://arxiv.org/pdf/2610.08980v3)

~~~sh
python code/toeplitz/verify_bandwidth_order_change.py
~~~
