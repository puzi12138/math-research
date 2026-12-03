# Toeplitz 平方和近最优对偶的迹范数紧性

[English](toeplitz-dual-compactness.md) · **简体中文**

记 $b_{\rm SOS}(n)$ 为实 Toeplitz 矩阵的 Böttcher–Wenzel 多项式具有实平方和表示的最大半带宽。当 $n\to\infty$ 且 $b/n\to a<1$ 时，最小平方和乘子收敛到连续非减函数 $\gamma(a)$。原题所用系数对应乘子一。若 $`\{a:\gamma(a)=1\}`$ 只有一点，便可推出 $b_{\rm SOS}(n)/n$ 收敛。[连续变分定理](toeplitz-sos-bandwidth-limit.zh-CN.md)

**主要结果。** 在每个满足 $a<1$ 和 $\gamma(a)\ge1$ 的比例处，连续问题中每个迹一半正定 Plücker 对偶的极大化序列都在迹范数下相对紧，因而其上确界能够达到。若存在单位水平区间，这给出对精确最优解的必要条件：它与新增带宽中每个单独方向的投影耦合都必须为零。通过连续变分定理的两个插值映射，有限阶近最优对偶也有相应的紧性结论。

下文的紧性和严格间隔都通过解析证明得到。扩张公式所需的可分解楔统一间隔见姊妹稿。[对偶检验的支撑、秩和变分](toeplitz-unit-level-duals.zh-CN.md)

## 连续平方和乘子的迹类达到性

当 $0<a<1$ 且 $\gamma(a)\ge1$ 时，每个渐近最优的实 Plücker 对偶序列都在迹范数下相对紧，故存在达到 $\gamma(a)$ 的迹类对偶。证明先给出复系数实化后的乘子上界，再分解实系数问题的低频和高频贡献。

### 复系数实化后的统一乘数上界

设 $0<a<1$，记 $V_a=L^2([-a,a];\mathbb R)$。令 $V_a^{\mathbb C}$ 为同区间上的复 $L^2$ 空间，将它视为实 Hilbert 空间时采用复内积的实部。对复系数轮廓 $x$，以

```math
T(x)(r,t)=\frac{x(r-t)}{\sqrt{1-|r-t|}},\qquad 0\lt r,t<1
```

表示其在复 $L^2(0,1)$ 上的积分算子核，轮廓在带外延零。记 $\gamma_{\mathbb C}(a)$ 为使

```math
\lambda\|x\wedge_{\mathbb R}y\|^2-\tfrac12\|[T(x),T(y)]\|_{\rm HS}^2
```

在每个有限维实系数子空间上都是实多项式平方和的最小 $\lambda\ge0$。式中使用实外平方和复 Hilbert–Schmidt 范数。限制在实系数上所得的最小乘子记为 $\gamma(a)$。

**命题。** 对每个 $0<a<1$，有

```math
\frac{\gamma_{\mathbb C}(a)}2\le u(a),\qquad
u(a)=\max\bigl\{4(1-\sqrt{3/5}),\ \log(5/2),\ 1-(1-a)^2\bigr\}<1.
```

**证明。** 设 $c=1-a$，以深度 $p=1-|s|\in[c,1]$ 参数化两种位移符号。对每种符号再用 $0,1$ 表示系数的实部和虚部。记 $W_{\alpha\beta}(p,q)$ 为正位移深度 $p$、分量 $\alpha$ 与负位移深度 $q$、分量 $\beta$ 构成的混合楔，正位移在前。记 $U_{\alpha\gamma}(p,p')$、$`V_{\beta\delta}(q,q')`$ 为各符号内部按深度递增排列的楔。交换子平方范数的一半在混合块各固定差 $q-p=q'-p'$ 的纤维上给出标量核

$$
h(p,q,p',q')=
\frac{\min(p,q,p',q',1-p,1-q,1-p',1-q')}{\sqrt{pqp'q'}}.
$$

每对异号位移的交换子沿同一输出对角线，在两个等长的端部区间上取相反符号。配对两个交换子时，各端的公共长度是分子中的最小值。两端给出的因子二与平方范数前的 $1/2$ 抵消。两种同号位移的交换子为零。复混合楔为 $\sum_{\alpha,\beta}i^{\alpha+\beta}W_{\alpha\beta}$，故实化后的混合块还带有分量矩阵

```math
A_{\alpha\beta,\gamma\delta}=\mathop{\mathrm{Re}}\nolimits\bigl(i^{\alpha+\beta-\gamma-\delta}\bigr).
```

在 $(00,01,10,11)$ 的顺序下，$`A`$ 是到 $(1,0,0,-1)$ 和 $(0,1,1,0)$ 张成空间的正交投影的两倍。

固定 $R>1$。把远距项定向为 $p'=p+\ell$、$`q'=q+\ell`$、$`\ell\ge(R-1)\max(p,q)`$，并对每项应用实 Plücker 恒等式

$$
W_{\alpha\beta}(p,q)W_{\gamma\delta}(p',q')
=W_{\alpha\delta}(p,q')W_{\gamma\beta}(p',q)
+U_{\alpha\gamma}(p,p')V_{\beta\delta}(q,q').
$$

先在有界轮廓上应用恒等式。下面的有界算子估计使所得等式延伸到所有 $L^2$ 轮廓。纤维上的集合 $\ell=0$ 不影响积分。

**保留的混合项。** 在固定差纤维上以 $v=\max(p,q)$ 标记行，以 $v'=\max(p',q')$ 标记列。标量核至多为 $1/\max(v,v')$。例如 $q\ge p$ 且 $q'\ge q$ 时，分子至多为 $p$，而 $p/p'\le q/q'$，故核至多为 $1/q'$。保留项满足 $v/R<v'<Rv$。Schur 权重取 $v^{-1/2}$，在 $v$ 两侧的加权行积分分别至多为 $2(1-R^{-1/2})$。乘上 $A$ 的范数，得到算子范数上界 $8(1-R^{-1/2})$。

**移入的混合项。** 改用固定和 $\sigma=p+q'=p'+q$。若行和列的正位移深度为 $s,t$，则相应负位移深度为 $\sigma-s,\sigma-t$。从 $(p,q,\ell)$ 换到 $(\sigma,s,t)$ 的 Jacobian 绝对值为一。标量核至多为

$$
\frac{\min(s,t,\sigma-s,\sigma-t)}{\sqrt{s(\sigma-s)t(\sigma-t)}}.
$$

用 Schur 权重 $\sqrt{s(\sigma-s)}$，可在估计时去掉远距条件。分子在 $0<t<\sigma$ 上的积分为 $s(\sigma-s)$。实际深度要求 $t,\sigma-t\ge c$，两端各删去长为 $c$ 的区间，共去掉 $c^2$ 的积分，因为 $s,\sigma-s\ge c$。又 $s,\sigma-s\le1$，加权行积分至多为 $1-c^2$。

此时按行分量 $(\alpha,\delta)$、列分量 $(\gamma,\beta)$ 排列，分量矩阵为 $`\mathop{\mathrm{Re}}\nolimits(i^{(\alpha-\delta)-(\gamma-\beta)})`$。它是到 $(1,0,0,1)$ 和 $(0,-1,1,0)$ 张成空间的正交投影的两倍。该子空间与 $A$ 的像正交，因此保留和移入的混合块合计取两个算子界的最大值。

**两种同号楔的交叉项。** 在固定深度差 $\ell$ 的纤维上，以较浅深度 $p,q$ 标记两种符号的楔。换元 $(p,p')\mapsto(p,\ell)$、$`(q,q')\mapsto(q,\ell)`$ 的 Jacobian 绝对值均为一。交叉算子的核至多为

$$
\frac{\min(p,q)}{\sqrt{p(p+\ell)q(q+\ell)}},\qquad p,q\le\frac{\ell}{R-1}.
$$

对称 Gram 有两块互为转置的交叉项，正好对应原混合项取 $\ell>0$ 后的因子二。取 Schur 权重 $\sqrt{p/(p+\ell)}$，记 $t=p/\ell$、$`D=1/(R-1)`$。在 $q\le p$ 和 $q\ge p$ 两段积分，加权行积分至多为

$$
1-\frac{\log(1+t)}{t}+\log(1+D)-\log(1+t)\le\log(1+D).
$$

末式使用 $\log(1+t)\ge t/(1+t)$。行列估计相同。分量因子为 $`\mathop{\mathrm{Re}}\nolimits(i^{(\alpha-\gamma)+(\beta-\delta)})`$，可写为实部分量向量的外积减去虚部分量向量的外积。两向量正交，范数平方均为二。交叉算子的范数因而至多为 $2\log(R/(R-1))$，由它与其转置构成的对称块也有同一范数界。

这样得到一个有界对称楔空间算子，在每个可分解实楔上的值等于交换子平方范数的一半。上述混合块与同号块互不耦合，故其谱上界为三个界的最大值。取 $R=5/3$，在每个有限维实系数子空间上，从 $2u(a)$ 倍的楔单位矩阵减去所得 Gram 压缩，得到半正定矩阵并给出平方和。由 $3/5>9/16$、$`5/2\lt e`$ 及 $a<1$ 可知 $u(a)<1$。$`\square`$

进一步，即使 $a$ 趋近一，间隔也可一致选取。在固定和的接收块中置 $x=s/\sigma$、$`y=t/\sigma`$。当 $x<y$ 时，转移条件给出 $y-x\ge(R-1)\max(x,1-y)\ge(R-1)(1-y+x)/2$。故 $R=5/3$ 时，只转移 $|x-y|\ge1/4$ 的项。缩放后未作裁剪的行积分分子为 $x(1-x)$。由反射对称性可设 $x\le1/2$。若 $x\le3/8$，被删区间 $[x,x+1/4]$ 的积分为 $x/4$；若 $3/8\le x\le1/2$，被删区间 $[x-1/4,x]$ 的积分为 $x/4-1/32$。两者均不小于 $x(1-x)/4$，第二种情形用到 $x^2\ge1/8$。所以接收块的标量界至多为 $3/4$，从而

```math
\sup_{0\lt a<1}\frac{\gamma_{\mathbb C}(a)}2
\le u_*=\max\{4(1-\sqrt{3/5}),\log(5/2),3/4\}<1.
```

### 实乘子达到或超过一时的迹范数紧性

记 $C_a$ 为实楔空间上交换子平方范数一半的自然 Gram 算子。对有限维实系数子空间 $U\subset V_a$，将正交于全部消失楔二次型的迹一半正定矩阵称为 Plücker 对偶检验。矩阵沿 $\bigwedge^2 U$ 向 $\bigwedge^2 V_a$ 延零。$`\gamma(a)`$ 等于 $`\mathop{\mathrm{tr}}\nolimits(BC_a)`$ 在这些检验上的上确界。有限维公式来自半正定 Gram 矩阵加消失二次型空间的闭锥分离。闭性源于每个半正定 Gram 对角元都等于多项式的一个 $x_i^2y_j^2$ 系数，而对角元界控制全部其余矩阵元。平方和中的每个平方因子只能是交替双线性式，因为次数至多为二，并且原式在 $x=0$、$`y=0`$、$`x=y`$ 上均消失。复系数实化后的有限维空间适用相同的对偶公式。

**定理。** 若 $0<a<1$ 且 $\gamma(a)\ge1$，则所有满足 $`\mathop{\mathrm{tr}}\nolimits(B_j C_a)\to\gamma(a)`$ 的 Plücker 对偶检验序列均在迹范数下相对紧。任一迹范数极限都是迹为一的正迹类算子，正交于在所有可分解实楔上消失的每个有界对称二次型，并且达到目标值 $\gamma(a)$。结论也适用于直接在 $\bigwedge^2 V_a$ 上满足这些可行条件的迹类检验序列。

#### 圆周上的 Fourier 分解

固定 $a<A<1$，暂取 $a<a'\le A$。选择实光滑截断 $0\le\zeta\le1$，支撑在 $(-a',a')$ 内，在 $[-a,a]$ 上等于一。在长度 $L>4a'$ 的圆周上延零表示系数空间。按

$$
x\wedge y\longmapsto (x\otimes y-y\otimes x)/\sqrt2
$$

将实楔和复楔分别嵌入实和复的有序张量空间。自然 Gram 在有序张量上的四变量核记为 $K$，其配对沿 $s+t=u+v$ 积分。若 $\omega(s)=1-|s|$，并以 $\epsilon(s,t)$ 表示异号位移的方向符号（$`s>0>t`$ 时为一，$`t>0>s`$ 时为负一，其余为零），则

$$
K(s,t,u,v)=
\frac{\epsilon(s,t)\epsilon(u,v)\min(|s|,|t|,|u|,|v|,\omega(s),\omega(t),\omega(u),\omega(v))}
{2\sqrt{\omega(s)\omega(t)\omega(u)\omega(v)}}.
$$

同一输出对角线两端区间的交换子配对给出此式。这里分母中的二来自有序张量表示。核在任一 $[-A,A]^4$ 上有界且 Lipschitz，方向符号发生变化时由分子中趋于零的位移绝对值控制。以此公式还能直接得到 $\gamma$ 的连续性。用幺正缩放把 $V_b$ 识别为固定的参考空间 $L^2([-1,1];\mathbb R)$，核变为 $bK(bs,bt,bu,bv)$。它在 $0<b\le A$ 上按 $b$ 局部 Lipschitz 连续，再由固定和纤维上的 Schur 界得到算子范数连续性。算子误差至多为 $\varepsilon$ 时，在任意已有 Gram 证书的乘子上增加 $\varepsilon$ 即可补足差额。故当 $a'\downarrow a$ 时，$`\gamma(a')\to\gamma(a)`$。

将 $K$ 乘以四个变量各自的 $\zeta$，延零后在圆周上周期化，记为 $K_\zeta$。用

$$
H(s,t,u)=K_\zeta(s,t,u,s+t-u\bmod L)
$$

表示复有序张量上的算子 $\widehat C_\zeta$。非零时四个变量都在 $[-a',a']$，所以圆周和约束与通常的和约束一致。$`H`$ 在三维环面上连续。对其作一致三角多项式逼近，误差 $\varepsilon$ 由各固定和纤维上的 Schur 界给出算子误差至多 $L\varepsilon$。以频率 $(i,j)$ 标记行、$`(k,\ell)`$ 标记列。三角项 $\exp(2\pi i(\alpha s+\beta t+\chi u)/L)$ 的矩阵元非零只可能在 $i-\ell=\alpha$、$`j-\ell=\beta`$、$`\ell-k=\chi`$ 时发生。故对一个固定逼近，四个频率两两之差有一致界，且每行每列非零项数有一致界。通过对称化和压缩到反对称张量，可令这些逼近自伴、保持实结构，并保留上述频率性质。

取偶的非负 Lipschitz 窗口 $\eta_0,\eta_1$，满足 $\eta_0^4+\eta_1^4=1$，$`\eta_0`$ 的支撑在 $[-2,2]$，且 $\eta_1$ 在 $[-1,1]$ 上为零。这样的窗口可把两个互补的偶光滑截断按四次和的四次根归一化得到。令 $L_{\nu,N}$ 为 Fourier 乘子 $\eta_\nu(k/N)$，令 $P_+$ 为严格正频率投影。对 $f\in V_a$ 定义实线性映射

```math
E_{0,N}f=\zeta L_{0,N}f\in V_{a'},\qquad
E_{1,N}f=\sqrt2\,\zeta P_+L_{1,N}f\in (V_{a'}^{\mathbb C})_{\mathbb R}.
```

记 $R_{\nu,N}=\bigwedge^2_{\mathbb R} E_{\nu,N}$。实轮廓的正、负频率部分等能，且 $L_{1,N}$ 删去零频率。因此乘上截断之前，高频映射的范数与 $L_{1,N}$ 相同。截断只减小范数。正算子的张量单调性与

$$
\sum_{\nu=0}^1\eta_\nu(i/N)^2\eta_\nu(j/N)^2\le1
$$

给出 $G_{0,N}+G_{1,N}\preceq I$，其中 $G_{\nu,N}=R_{\nu,N}^*R_{\nu,N}$。右侧标量不等式是 Cauchy–Schwarz 不等式与四次分割恒等式的直接结果。低频映射 $E_{0,N}$ 有限秩。

对于每个固定三角多项式逼近，非零矩阵元所对应的四个频率都在有界距离内。由窗口的 Lipschitz 性，将各个频率都换成其中一个只造成 $O(N^{-1})$ 的误差，因而

$$
\sum_{\nu=0}^1\eta_\nu(i/N)\eta_\nu(j/N)\eta_\nu(k/N)\eta_\nu(\ell/N)=1+O(N^{-1})
$$

在这些矩阵元上一致成立。有限行列宽度将其转化为算子范数误差。对高频项，四个频率的绝对值均大于 $N$，所以当 $N$ 足够大时，非零矩阵元只可能把四个同号频率连在一起。对实反对称张量，正正部分与负负部分由复共轭互换，二次型值相等。

为核对高频复拉回的常数，令 $\rho$ 为从实化空间的实外平方到复外平方的实线性映射，满足 $\rho(x\wedge_{\mathbb R}y)=x\wedge_{\mathbb C}y$。在由复标准正交基 $e_j$ 和 $ie_j$ 组成的实标准正交基上，每对不同指标的四个实楔映入同一个复楔方向，系数分别为 $1,-1,i,i$，按同指标构成的楔映为零。故 $`\|\rho\|\le\sqrt2`$。在实外平方上，复交换子线性化经过 $\rho$。对任意实楔张量 $z$，先在可分解楔上验证，再由线性和有界性得到

$$
\rho R_{1,N}z=2(\zeta P_+L_{1,N}\otimes_{\mathbb C}\zeta P_+L_{1,N})z,
$$

右侧用反对称复张量表示。两次 $\sqrt2$ 在 Gram 二次型中产生因子四。正频率的 Gram 值与负频率的 Gram 值相等，高频复拉回的一半因而恢复两部分之和。

记 $C_{a',\mathbb C}$ 为复系数实化之后、在实外平方上的自然交换子 Gram。以上分解先对固定三角多项式逼近成立。由一致逼近、Schur 界和 Fourier 投影的压缩性转回实际核，可得

```math
\left\|C_a-R_{0,N}^*C_{a'}R_{0,N}-\tfrac12R_{1,N}^*C_{a',\mathbb C}R_{1,N}\right\|\le e_N,
\qquad e_N\longrightarrow0 .
```

这里在 $\bigwedge^2 V_a$ 上取算子范数，$`a'`$ 与截断在取 $N\to\infty$ 时固定。由于 $\zeta$ 在旧带宽上恒等于一，未经分解的截断 Gram 压缩恰为 $C_a$。

#### 迹尾量与极限

置 $\lambda=\gamma(a)$、$`\lambda'=\gamma(a')`$、$`\mu=\gamma_{\mathbb C}(a')/2`$。有 $\lambda'\ge\lambda\ge1$ 且 $\mu\le u(A)<1$。实外平方映射将每个 Plücker 对偶推前为同类检验，可能改变其迹。这是因为半正定性受推前保持，而任一在全部可分解楔上消失的二次型沿外平方拉回后仍有此性质。对 $`t_{j,N}=\mathop{\mathrm{tr}}\nolimits(B_jG_{0,N})`$，范数和 Gram 估计给出

```math
\mathop{\mathrm{tr}}\nolimits(B_jC_a)\le\lambda't_{j,N}+\mu(1-t_{j,N})+e_N.
```

若检验已是迹类，对其沿递增有限维系数空间的外平方作压缩，再归一化迹，即可逼近原检验。压缩仍消去相应有限维关系，因为关系延零后在全部可分解楔上消失。压缩按迹范数收敛，故同一不等式也适用于迹类检验。

令 $P_N$ 为一个包含 $`R_{0,N}^*`$ 的像的有限秩正交投影，则 $`G_{0,N}\preceq P_N`$。例如可先投影到 $`E_{0,N}^*`$ 的像，再取其外平方。对目标趋于 $\lambda$ 的序列，得到

```math
\limsup_{j\to\infty}\mathop{\mathrm{tr}}\nolimits(B_j(I-P_N))
\le\frac{\lambda'-\lambda+e_N}{\lambda'-\mu},
\qquad \lambda'-\mu\ge\lambda-u(A)>0.
```

先用连续性取 $a'$ 接近 $a$，使 $\lambda'-\lambda$ 任意小，再增加 $N$ 使 $e_N$ 任意小。对任意迹一正算子 $B$，令 $`\tau=\mathop{\mathrm{tr}}\nolimits(B(I-P_N))`$。通过 $B^{1/2}$ 分解并使用 Hilbert–Schmidt Cauchy–Schwarz 不等式，得到

```math
\|B-P_NBP_N\|_1\le \sqrt\tau+\sqrt{(1-\tau)\tau}\le 2\sqrt\tau .
```

有限秩压缩在迹范数下相对紧，上式使序列后段到某一有限维有界集的距离任意小。有限个初始项不影响全有界性，因此原序列在完备的迹类空间中相对紧。正性、迹和与每个有界消失二次型或 $C_a$ 的配对在迹范数极限下保持。有限维对偶公式提供渐近最优序列，故存在达到 $\lambda$ 的迹类对偶。此结论提供了单位水平处的达到性，仍需证明这种最优检验在任意小的带宽扩大后不能继续保持单位水平，或以其他方法判断平台内的精确有限阶符号。

## 迹类最优对偶的一维扩张

设 $0<a<b<1$，置 $U=V_a$，取单位向量 $e\in V_b\ominus U$。记 $X=\bigwedge^2 U$。利用 $u\mapsto u\wedge e$ 识别第二个分量，将 $\bigwedge^2(U\oplus\mathbb Re)$ 写成 $X\oplus U$。记 $C$ 为带宽比例 $b$ 的有界交换子 Gram 算子到此楔空间的压缩，相应分块以 $0,e$ 编号。置 $H=I_U-C_{ee}$。每个 $u\wedge e$ 都可分解，由比例 $b$ 处的可分解楔统一间隔可知，对某个 $\eta_b>0$ 有 $H\succeq\eta_b I_U$。

若楔空间上的正迹类算子在每个有限维系数子空间上的压缩都消去 Plücker 关系，称它为对偶可行。这等价于它在迹配对下消去所有有界自伴消失二次型。取并集稠密的一列递增有限维系数空间，记诱导的楔投影为 $P_n$。由有限秩逼近和 $P_n$ 强收敛到恒等算子，对迹类 $M$ 有 $P_n M P_n\to M$，收敛取迹范数。有界消失二次型压缩后是有限维消失二次型。反之，把有限维系数空间上的消失二次型在整个楔空间上补零。它在 $x\wedge y$ 上的取值等于在两个系数投影的外积上的取值，故仍为零。

固定 $X$ 上对偶可行的迹类算子 $B$，置 $`\delta(B)=\mathop{\mathrm{tr}}\nolimits((I_X-C_{00})B)`$。对 $R:U\to X$ 定义

```math
(\mathop{\mathrm{Alt}}\nolimits R)(u,v,w)
=\langle u\wedge v,Rw\rangle-\langle u\wedge w,Rv\rangle
+\langle v\wedge w,Ru\rangle .
```

令 $\mathcal K_B$ 为满足 $`\mathop{\mathrm{Alt}}\nolimits(B^{1/2}YH^{-1/2})=0`$ 的 Hilbert–Schmidt 映射 $Y:U\to(\ker B)^\perp$ 所成的闭子空间，记其正交投影为 $\Pi_{\mathcal K_B}$。Hilbert–Schmidt 范数收敛蕴含算子范数收敛，故该空间闭。在 $X\oplus U$ 上首块为 $B$ 的所有对偶可行迹类扩张 $M$ 中，$`\mathop{\mathrm{tr}}\nolimits((I-C)M)`$ 的最小值为

```math
\delta(B)-
\left\|\Pi_{\mathcal K_B}\bigl(B^{1/2}C_{0e}H^{-1/2}\bigr)\right\|_{\rm HS}^{\,2}.
```

为证明此式，将扩张写成分块矩阵 $`M=\bigl(\begin{smallmatrix}B&R\\R^*&E\end{smallmatrix}\bigr)`$。若 $M\succeq0$，则 $`|\langle v,Ru\rangle|^2\le\|B^{1/2}v\|^2\langle u,Eu\rangle`$。对每个 $u$，由此在 $`\mathop{\mathrm{ran}}\nolimits B^{1/2}`$ 上得到关于 $B^{1/2}v$ 的有界线性泛函。将它延拓到 $(\ker B)^\perp$，由唯一的向量 $Tu$ 表示。这些向量定义了线性映射，使 $R=B^{1/2}T$ 且 $T^*T\preceq E$。由于 $E$ 为正迹类算子，$`T`$ 为 Hilbert–Schmidt 算子，且 $D=E-T^*T$ 为正迹类算子。反之，任意 Hilbert–Schmidt 映射 $T:U\to(\ker B)^\perp$ 和正迹类 $D$ 给出一个正迹类扩张，其中 $R=B^{1/2}T$ 且 $E=T^*T+D$。这是因为 $D=0$ 时的扩张是行算子 $(B^{1/2},T)$ 的 Gram 算子。

在 $U\oplus\mathbb Re$ 中含 $e$ 的有限维系数空间上，新增的 Plücker 关系恰有一个指标来自 $e$，对这些分块的唯一条件是 $`\mathop{\mathrm{Alt}}\nolimits R=0`$。每个有限维系数空间都包含在某个由 $U$ 的有限维子空间加上 $e$ 得到的空间中。故由有限维检验与有界检验的等价性，该条件恰好保证对偶可行。令 $Y=TH^{1/2}$，$`A=B^{1/2}C_{0e}H^{-1/2}`$，迹配对为

```math
\delta(B)+\|Y\|_{\rm HS}^2-2\langle A,Y\rangle_{\rm HS}
+\mathop{\mathrm{tr}}\nolimits(HD),\qquad Y\in\mathcal K_B,\quad D\succeq0 .
```

当 $Y=\Pi_{\mathcal K_B}A$、$`D=0`$ 时取得最小值。

严格负的最小值给出有限维见证。将达到最小值的 $M$ 压缩到 $U\oplus\mathbb Re$ 内含 $e$ 的一列递增有限维系数空间的楔空间上。压缩保持对偶可行性，且按迹范数收敛，故某次压缩同 $I-C$ 的配对严格为负。反之，该扩张空间上的有限维见证可补零为迹类检验，其首块是原空间上的可行 $B$，且对应的最小值严格为负。因此，系数为一的形式在此一维扩张的某个有限维子空间上为非平方和，当且仅当存在原空间的 $B$ 使上述最小值严格为负。

现在设 $\gamma(a)=1$，取由迹类可达性给出的迹一最优解 $B$，于是 $\delta(B)=0$。对任意加入的方向 $e$，只要 $\Pi_{\mathcal K_B}(B^{1/2}C_{0e}H^{-1/2})$ 非零，就有系数一处严格为负的有限维见证，因而 $\gamma(b)>1$。所以，若 $\gamma(a)=\gamma(b)=1$，每个原空间最优解与每个此类 $e$ 的该投影耦合都必须为零。是否总能找到使耦合非零的方向仍待证明。

### 单位水平区间上的有限阶对偶极限

设 $0<a<a'<1$、$`\gamma(a)=\gamma(a')=1`$ 且 $b_n/n\to a$。令 $B_n$ 为迹为一的归一化离散 Plücker 对偶，满足 $`\mathop{\mathrm{tr}}\nolimits(B_n C_n)\to1`$，其中 $C_n$ 是楔空间上的离散交换子 Gram。选取实截断函数 $0\le\zeta\le1$，其支撑含于 $(-a',a')$，并在 $[-a,a]$ 的邻域上等于一。采用连续乘数证明中的两个实窗口及其 Schwartz 核 $\phi_0,\phi_1$。对应的系数映射和外幂映射为

```math
E_{\nu,n}u(s)=\sqrt n\,\zeta(s)
\sum_{|i|\le b_n}(-1)^{\nu i}u_i\phi_\nu(ns-i),
\qquad
R_{\nu,n}=\bigwedge^2 E_{\nu,n},\qquad \nu=0,1.
```

由已证双窗口比较，$`\sum_\nu R_{\nu,n}^* R_{\nu,n}\preceq I`$ 且 $`\|C_n-\sum_\nu R_{\nu,n}^* C_{a'}R_{\nu,n}\|\to0`$。置 $B_{\nu,n}=R_{\nu,n}B_nR_{\nu,n}^*$，它们是较大连续楔空间上未归一化的有限秩可行对偶。其迹 $t_{\nu,n}$ 和目标值 $`m_{\nu,n}=\mathop{\mathrm{tr}}\nolimits(B_{\nu,n}C_{a'})`$ 满足

$$
0\le m_{\nu,n}\le t_{\nu,n},\qquad
\sum_\nu m_{\nu,n}\longrightarrow1,\qquad
\sum_\nu t_{\nu,n}\le1 .
$$

故总迹趋于一，且各差 $t_{\nu,n}-m_{\nu,n}$ 趋于零。取子列使每个 $t_{\nu,n}\to t_\nu$。若 $t_\nu>0$，则 $B_{\nu,n}/t_{\nu,n}$ 在 $\gamma(a')=1$ 处趋于最优，由迹类紧性可取迹范数收敛的子列。若 $t_\nu=0$，由半正定性，$`B_{\nu,n}`$ 在迹范数下趋于零。取共同子列即得到两个迹类极限 $B_\nu$，各自的迹及目标值均为 $t_\nu$，且 $\sum_\nu t_\nu=1$。

两个极限均支撑在 $\bigwedge^2 V_a$ 上。确实，对任意 $0<\epsilon<a'-a$，令 $Q_\epsilon$ 为系数空间 $V_{a'}$ 到 $a+\epsilon<|s|\le a'$ 的投影。对该范围内的 $s$，当 $n$ 足够大时，$`|i|\le b_n`$ 给出 $|ns-i|\ge n\epsilon/2$。由 Schwartz 衰减和 $b_n=O(n)$，Hilbert–Schmidt 界给出

```math
\|Q_\epsilon E_{\nu,n}\|^2
\le n\sum_{|i|\le b_n}\int_{a+\epsilon<|s|\le a'}
|\phi_\nu(ns-i)|^2\,ds
\longrightarrow0 .
```

令 $P_\epsilon=I-Q_\epsilon$。展开张量积，并用 $`\|E_{\nu,n}\|\le1`$，可知 $R_{\nu,n}-(\bigwedge^2P_\epsilon)R_{\nu,n}$ 按算子范数趋于零。由迹范数收敛得到 $B_\nu=(\bigwedge^2P_\epsilon)B_\nu(\bigwedge^2P_\epsilon)$，再令投影参数 $\epsilon\downarrow0$ 即得所称支撑。每个有界 Plücker 关系与极限的配对由迹范数连续性等于零。因此，每个非零极限经迹归一化后均在 $V_a$ 上达到 $\gamma(a)=1$。

## 剩余问题

若单位水平集包含 $[a,b]$ 且 $a<b$，则存在一个支撑在旧带宽 $[-a,a]$ 上的迹类最优对偶，在较大带宽处仍达到同一目标值。精确扩张公式要求它与每个可加入的方向之间的投影耦合均为零。若能在任意小的一列扩带上违反这一条件，即足以推出 $a$ 右侧立即严格增长。目前尚不能排除某个最优对偶满足全部消失条件。两窗口给出的极限也仍然无法决定有限阶乘子与一之差的符号。因此，精确带宽比的无条件收敛仍待证明。
