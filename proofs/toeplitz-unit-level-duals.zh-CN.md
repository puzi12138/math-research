# Toeplitz 平方和乘子在单位水平处的对偶检验

[English](toeplitz-unit-level-duals.md) · **简体中文**

设 $X,Y$ 为实 $n$ 阶 Toeplitz 矩阵，半带宽均不超过 $b$。记 $\gamma_{n,b}$ 为使

```math
\lambda\bigl(\|X\|_F^2\|Y\|_F^2-\langle X,Y\rangle_F^2\bigr)-\tfrac12\|[X,Y]\|_F^2
```

成为对角线系数的实多项式平方和的最小 $\lambda\ge0$。原题问 $b_{\rm SOS}(n)/n$ 是否收敛，其中 $`b_{\rm SOS}(n)=\max\{b:\gamma_{n,b}\le1\}`$。前稿已证明，对每个满足 $n\to\infty$、$`b/n\to a<1`$ 的序列，都有 $\gamma_{n,b}\to\gamma(a)$。连续非减函数 $\gamma$ 是实截断卷积问题在每个有限维系数空间上均可作平方和表示所需的最小乘子。单位水平集是区间 $[a_-,a_+]$，满足 $4/5<a_-\le a_+<1$，且包含精确带宽比的全部聚点。[连续乘子与条件收敛的证明](toeplitz-sos-bandwidth-limit.zh-CN.md)

本文考察达到或逼近单位水平的对偶检验，给出正长度水平区间必须满足的条件。下列结论都通过一般性证明，覆盖各自假设中的全部参数。

- 秩为 $r$ 的半正定 Plücker 对偶至多需要 $2r$ 个系数方向，该代数界可以取到。结合带状 Toeplitz 核与低秩算子的统一间隔可知，对任意 $A<1$，存在 $\eta_A>0$，使秩一、秩二对偶在所有 $a\le A$ 的连续问题中目标值均不超过 $1-\eta_A$。
- 将位移按正负拆分后，混合对偶块的最小补全代价有精确刻画。在任一有限维空间上添加一个系数方向时，对全部可行补全取最小值也给出了严格的符号判据。若存在单位水平区间，则外加方向的耦合强度必须受原检验与一的差额控制。
- 设 $a>1/2$，且存在 $h_0>0$ 满足 $a+h_0<1$ 和 $\gamma=1$ 在 $[a,a+h_0]$ 上成立。对 $b/n\to a$ 的每个渐近最优有限阶对偶序列，两个一阶变分都必须趋于零。删去中央位移的三阶误差估计还给出一个二阶检验，约束交换子在零偏移附近的质量。

本文所用的有限维对偶公式如下。在标准正交系数坐标中，记 $C$ 为交换子范数平方的一半对应的 Gram 算子。对满足半正定、迹为一、且消去 $x\wedge y$ 坐标间全部消失二次式的矩阵 $B$，目标值为 $`\mathop{\mathrm{tr}}\nolimits(BC)`$。三项 Plücker 关系张成这些消失二次式。使用原始对角线坐标时，应把迹归一化换为 $B$ 与楔范数度量的配对归一化。前稿通过有限维闭锥分离证明了这两个公式。

## 有限秩 Plücker 对偶的系数支撑

设 $V$ 为有限维实内积空间。称 $\bigwedge^2 V$ 上的半正定算子 $B$ 为 Plücker 对偶，若对任意对称算子 $D$，只要其二次式在所有可分解双向量 $x\wedge y$ 上消失，就有 $`\mathop{\mathrm{tr}}\nolimits(BD)=0`$。

**命题。** 写 $B=\sum_{j=1}^r z_jz_j^*$，其中 $`r=\mathop{\mathrm{rank}}\nolimits B`$，并以 $`\beta(x,y)_j=\langle z_j,x\wedge y\rangle`$ 定义 $`\beta:V\times V\to\mathbb R^r`$。若 $`m=\max_{x\in V}\mathop{\mathrm{rank}}\nolimits\beta(x,\cdot)`$，则存在子空间 $U\subset V$，使得 $\dim U\le 2m\le 2r$ 且 $`\mathop{\mathrm{im}}\nolimits B\subset\bigwedge^2 U`$。

**证明。** 固定 $x,y,u,v\in V$。由 $z$ 与这些向量的六个楔积配对所构成的三项 Plücker 二次式，在 $z$ 为可分解双向量时消失。这可将 $z$ 的两个因子分别与 $x,y,u,v$ 配对，并展开所得二行四列矩阵的二阶子式验证。将此二次式与 $B$ 作迹配对，得到

$$
\langle\beta(x,y),\beta(u,v)\rangle
-\langle\beta(x,u),\beta(y,v)\rangle
+\langle\beta(x,v),\beta(y,u)\rangle=0 .
$$

若 $m=0$，取 $`U=\{0\}`$ 即可。否则取达到 $m$ 的 $x$，记 $K=\ker\beta(x,\cdot)$、$`W=K^\perp`$、$`I=\mathop{\mathrm{im}}\nolimits\beta(x,\cdot)`$。映射 $A=\beta(x,\cdot)|_W:W\to I$ 可逆。由交替性有 $x\in K$。

任取 $y\in V$。在分解 $V=W\oplus K$ 与 $\mathbb R^r=I\oplus I^\perp$ 下，可将 $\beta(x+ty,\cdot)$ 写成

```math
\begin{pmatrix}A+tP&tQ\\ tR&tS\end{pmatrix}.
```

当 $|t|$ 足够小时，左上块可逆。整个矩阵的秩至多为 $m$，故其 Schur 补 $tS-t^2R(A+tP)^{-1}Q$ 为零。除以 $t$ 并令 $t\to0$ 得 $S=0$，因而 $\beta(y,K)\subset I$。对 $u,v\in K$，由上面的 Plücker 恒等式，有 $\langle\beta(x,y),\beta(u,v)\rangle=0$ 对所有 $y\in V$ 成立。又因 $\beta(u,v)\in I$，得到 $\beta(K,K)=0$。

对 $u\in K$ 置 $S_u=A^{-1}\beta(u,\cdot)|_W$，并在 $W$ 上采用内积 $\langle w,w'\rangle_A=\langle Aw,Aw'\rangle$。对 $u,v\in K$ 及 $w,w'\in W$，Plücker 恒等式与 $\beta(K,K)=0$ 给出

$$
\langle S_u w,S_v w'\rangle_A=\langle S_u w',S_v w\rangle_A .
$$

取 $v=x$，此时 $S_x=I_W$，可知各 $S_u$ 关于此内积自伴。一般的恒等式又说明 $S_uS_v$ 自伴，因而 $S_uS_v=S_vS_u$。这些两两交换的实自伴算子可以同时对角化，其张成空间的维数至多为 $m=\dim W$。线性映射 $u\mapsto S_u$ 在 $K$ 上的核 $K_0$ 因而有余维至多 $m$。对 $u\in K_0$，有 $\beta(u,W)=0$ 且 $\beta(u,K)=0$。所以每个 $z_j$ 都属于 $\bigwedge^2(K_0^\perp)$，而 $\dim K_0^\perp\le 2m$。

**用于乘子的对偶检验。** 任意有限 Toeplitz 阶数上的迹一检验，以及连续问题中任意有限维系数子空间上的迹一检验，只要秩至多为 $r$，都可视作不超过 $2r$ 维的系数子空间 $U$ 上的检验。将 $B$ 视作 $\bigwedge^2 U$ 上的算子 $B_U$，其秩和迹保持。$`U`$ 上的消失二次式经正交投影的二次外幂拉回后，在 $V$ 的可分解双向量上仍消失，故 $B_U$ 仍满足全部 Plücker 对偶条件。记 $C$ 为交换子 Gram，$`C_U`$ 为它在 $\bigwedge^2 U$ 上的压缩，则 $`\mathop{\mathrm{tr}}\nolimits(B_U C_U)=\mathop{\mathrm{tr}}\nolimits(BC)`$。反过来，$`U`$ 上的可行检验补零后仍是 $V$ 上的可行检验，因为 $V$ 上的消失二次式限制到 $U$ 后仍消失。因此，在离散和连续两种问题中，对秩至多 $r$ 的检验取上确界时，都只需考虑维数至多 $2r$ 的系数子空间。

对于抽象对偶锥，该维数界不可改进。对 $r\ge1$，在 $\mathbb R^{2r}$ 中取 $z_j=e_{2j-1}\wedge e_{2j}$，其中 $1\le j\le r$。算子 $r^{-1}\sum_j z_jz_j^*$ 可行且秩为 $r$。若每个 $z_j$ 均属于 $\bigwedge^2 U$，用坐标向量缩并各双向量可知，全部 $2r$ 个坐标向量均属于 $U$。

### 等号情形与秩三检验

若秩为 $r$ 的迹一对偶的最小系数支撑维数为 $2r$，它是由单位可分解双向量生成的投影的凸组合。在最小支撑上作上述证明，此时共同根空间 $`\{u:\beta(u,V)=0\}`$ 为零，$`m=r`$，且 $u\mapsto S_u$ 将 $K$ 同构到共同特征基 $e_1,\ldots,e_r$ 的全部对角算子空间。取该基关于 $\langle\cdot,\cdot\rangle_A$ 标准正交。置 $f_i=Ae_i$，得到 $\mathbb R^r$ 的标准正交基。令 $\beta(u,e_i)=\ell_i(u)f_i$，则 $\ell_i$ 是 $K$ 上线性独立的线性泛函。对互异的 $i,j,k$，将 Plücker 恒等式用于 $u,e_i,e_j,e_k$，取 $\ell_i(u)=1$ 且 $\ell_j(u)=\ell_k(u)=0$，得到 $\langle f_i,\beta(e_j,e_k)\rangle=0$。因此二形式 $\omega_i=\langle f_i,\beta\rangle$ 在超平面 $`K+\mathop{\mathrm{span}}\nolimits\{e_j:j\ne i\}`$ 内的向量对上消失。取在该超平面上消失且满足 $\alpha_i(e_i)=1$ 的线性泛函 $\alpha_i$，则 $\omega_i=\alpha_i\wedge\omega_i(e_i,\cdot)$，故对应双向量可分解。到 $f_i$ 分量的正交变换保持 $B$，各因子范数的平方和为迹，故给出所称的凸组合。

系数支撑至多四维的迹一对偶也都是可分解投影的凸组合。至多三维时每个双向量均可分解。四维时，记 $q(z)$ 为 $z\wedge z$ 相对于单位体积形式的标量系数。对 $B$ 的因子分解，因子空间上的实对称二次式 $t\mapsto q(\sum_j t_j z_j)$ 由 Plücker 可行性有迹零。任意实对称迹零形式都有一组标准正交基使其对角元全为零。若形式非零，在异号特征方向之间由连续性选一个取值为零的单位向量，再在其正交补上迭代，因为压缩后仍迹零。将因子正交变换到这组基，$`B`$ 保持，各因子的外平方均为零。由实反对称矩阵的二阶分块标准形，每个所得双向量可分解。因此秩至多二的检验总可化为可分解投影。脱离这些投影凸包的秩三检验，其最小系数支撑恰为五维。

抽象对偶锥中确有这种秩三检验。令 $V$ 为无迹实对称 $3\times3$ 矩阵的五维空间，赋予 Frobenius 内积。对 $w\in\mathbb R^3$，记 $J_wv=w\times v$、$`A_wQ=J_wQ-QJ_w`$。由迹的循环性，$`A_w`$ 在 $V$ 上反自伴。用 $\langle z_w,Q\wedge P\rangle=\langle A_wQ,P\rangle$ 确定双向量 $z_w$。旋转通过共轭作用于 $V$，而 $w\mapsto z_w$ 关于旋转等变。每个非零 $w$ 都能旋转成 $e_3$ 的倍数。与 $J_{e_3}$ 可交换的无迹对称矩阵，在旋转平面与旋转轴之间的块均为零，并且在平面上的限制为标量。因此 $A_{e_3}$ 的核维数为一，而任何 $w\ne0$ 均有 $`\mathop{\mathrm{rank}}\nolimits A_w=4`$。所以三个 $z_{e_i}$ 线性独立，且其张成空间不含非零可分解双向量。

由等变性和 $e_i$ 的正交混合，四向量 $\sum_{i=1}^3 z_{e_i}\wedge z_{e_i}$ 在旋转作用下不变。旋转作用可连续地接到恒等变换，故保持 $V$ 的定向，Hodge 对偶将不变四向量对应到不变向量。不变的对称矩阵在 $\mathbb R^3$ 每个单位向量上的二次式取值都相同，所以是标量矩阵，无迹性迫使它为零。于是 $\sum_i z_{e_i}\wedge z_{e_i}=0$。

外平方之和为零给出全部对偶关系。将两个楔坐标的乘积按四个坐标标签的多重集分组。代入 $z_{ij}=x_i y_j-x_j y_i$ 后，不同组的多重次数不同。有重复标签的组至多有一个非零乘积，故没有关系。四个标签互异时，三个配对满足通常的三项 Plücker 关系。令 $(x,y)$ 的对应四列在 $\mathbb R^2$ 中分别取 $(e_1,e_1,e_2,e_2)$ 和 $(e_1,e_2,e_1,e_2)$，可见其中两个配对线性独立。故所有三项恒等式张成这个核，而 $\sum_i z_{e_i}\wedge z_{e_i}=0$ 消去每一个恒等式。对 $\sum_i z_{e_i}z_{e_i}^*$ 作迹归一化，便得到可行的秩三对偶。若它能表示成可分解投影的正组合，每个因子都必须属于其值域，但该值域不含非零可分解双向量。

## 低秩对偶检验的统一间隔

固定 $0<A<1$。将实系数函数 $f\in L^2([-A,A])$ 在区间外延零，令 $T(f)$ 为 $(0,1)^2$ 上核为 $f(s-t)/\sqrt{1-|s-t|}$ 的积分算子。由于差值固定为 $d$ 时，变量 $t$ 的取值区间长为 $1-|d|$，有 $`\|T(f)\|_{\rm HS}=\|f\|_2`$。沿用连续乘子问题的记号，$`C_a`$ 是 $`\tfrac12\|[T(x),T(y)]\|_{\rm HS}^2`$ 在楔空间上的 Gram 算子。$`\gamma(a)`$ 是 $C_a$ 在 $L^2([-a,a])$ 的所有有限维子空间上与迹为一的半正定 Plücker 对偶的配对上确界。

### 与任意固定秩的统一分离

Andersson 与 Carlsson 刻画了截断卷积算子恰为有限秩的情形。下述距离下界还控制轮廓随序列变化的情形。[Andersson 与 Carlsson](https://doi.org/10.1007/s00020-015-2217-6)

**引理。** 对每个整数 $r\ge0$，存在 $d(A,r)>0$，使得对所有单位系数函数 $f\in L^2([-A,A])$ 和所有秩至多为 $r$ 的有界算子 $R$，均有

```math
\|T(f)-R\|_{\rm HS}\ge d(A,r).
```

**证明。** $r=0$ 的情形由等距性得到。设 $r\ge1$。若结论不成立，则有一列单位系数函数 $f_j$ 和一列秩至多为 $r$ 的算子 $R_j$，使得 $`\|T(f_j)-R_j\|_{\rm HS}\to0`$。在紧区间 $`[-A,A]`$ 上取子列，使概率测度 $`|f_j(d)|^2\,dd`$ 弱收敛到概率测度 $`\mu`$。令 $`d_*=\max\mathop{\mathrm{supp}}\nolimits\mu`$。

区间 $`(\max(0,-d_*),\min(1,1-d_*))`$ 的长度至少为 $1-A$。选取充分小的固定 $h>0$，可在其中取 $r+1$ 个长度为 $2h$ 的区间 $J_1,\ldots,J_{r+1}$，其中心按递增顺序排列且相邻中心相距至少 $4h$。令 $I_k=J_k+d_*$，于是两组区间均在 $(0,1)$ 内。记 $P_k$ 和 $Q_k$ 分别为输出端乘以 $\mathbf 1_{I_k}$ 和输入端乘以 $\mathbf 1_{J_k}$ 的正交投影。对每个 $k$，对角块满足

```math
\|P_k T(f_j)Q_k\|_{\rm HS}^{\,2}
=\int_{-A}^{A}\frac{(2h-|d-d_*|)_+}{1-|d|}\,|f_j(d)|^2\,dd
\longrightarrow m>0 .
```

这里的权重在 $[-A,A]$ 上连续，并在支撑点 $`d_*`$ 的某个邻域内为正。若 $`k>\ell`$，则 $`I_k\times J_\ell`$ 上的每个差值 $`s-t`$ 都至少为 $`d_*+2h`$。因为 $\mu$ 的支撑完全位于 $d\le d_*$，弱收敛的闭集上界保证这些差值的总能量趋于零。从而 $`\|P_k T(f_j)Q_\ell\|_{\rm HS}\to0`$。

对每个 $k$，$`P_kR_jQ_k`$ 的秩至多为 $r$。当 $j$ 充分大时，其 Hilbert–Schmidt 范数至少为 $\sqrt m/2$，算子范数因而至少为 $\sqrt m/(2\sqrt r)$。在输入区间 $J_k$ 和输出区间 $I_k$ 上分别选取使该非负矩阵元达到算子范数的单位奇异向量。由假设中的逼近性质，当 $j$ 充分大时，$`T(f_j)`$ 对应的对角矩阵元至少为 $\sqrt m/(3\sqrt r)$。由于两组区间分别两两互不相交，相应的两组奇异向量分别标准正交。用这两组向量将 $T(f_j)$ 压缩成 $(r+1)\times(r+1)$ 的矩阵。各矩阵元的绝对值至多为一，对角元有一致正下界，对角线下方的矩阵元均趋于零。取子列即得可逆的上三角极限矩阵。另一方面，在同样的坐标中，$`R_j`$ 的压缩矩阵的秩至多为 $r$，且与 $T(f_j)$ 的压缩矩阵之差趋于零。这与秩至多为 $r$ 的矩阵集合的闭性矛盾。$`\square`$

### 可分解楔上的严格 Böttcher–Wenzel 界

设 $X,Y$ 为实 Hilbert–Schmidt 算子，记 $\sigma_1(X),\sigma_2(X)$ 为 $X$ 的两个最大奇异值，不足两个时补零。则有

```math
\|[X,Y]\|_{\rm HS}^2
\le 2\bigl(\sigma_1(X)^2+\sigma_2(X)^2\bigr)\|Y\|_{\rm HS}^2 .
```

矩阵情形是 Wenzel 的强化交换子不等式。[Lu，式 (8)](https://lu.math.uci.edu/pdfs/publications/2011-2015/32.pdf)

先证有限维情形。记 $\mathcal J(Y)=Y^{\mathsf T}$、$`D=\mathcal J\,\mathop{\mathrm{ad}}\nolimits_X`$，其中 $`\mathop{\mathrm{ad}}\nolimits_X(Y)=[X,Y]`$。恒等式 $`\mathop{\mathrm{ad}}\nolimits_X^*=\mathop{\mathrm{ad}}\nolimits_{X^{\mathsf T}}`$ 及 $`\mathop{\mathrm{ad}}\nolimits_{X^{\mathsf T}}\mathcal J=-\mathcal J\mathop{\mathrm{ad}}\nolimits_X`$ 给出 $D^*=-D$ 和 $`D^*D=\mathop{\mathrm{ad}}\nolimits_X^*\mathop{\mathrm{ad}}\nolimits_X`$。若 $D^*D$ 的最大特征值为正，由 $D^*D=-D^2$ 可知其对应特征空间在 $D$ 下不变。在这个空间上，$`D^2`$ 是恒等算子的负倍数，因此该实特征空间的维数至少为二。对 $X$ 作奇异值分解 $X=U\Sigma V^{\mathsf T}$，在上述空间中选取 Frobenius 范数为一的矩阵 $Y$，使它满足一个齐次线性约束

$$
(V^{\mathsf T}YV)_{11}=(U^{\mathsf T}YU)_{11}.
$$

置 $L=V^{\mathsf T}YV$、$`M=U^{\mathsf T}YU`$。$`U^{\mathsf T}[X,Y]V=\Sigma L-M\Sigma`$ 的 $(1,1)$ 元为零。对其余每个 $(i,j)$，用 Cauchy–Schwarz 不等式可得

$$
|\sigma_i L_{ij}-\sigma_j M_{ij}|^2
\le(\sigma_i^2+\sigma_j^2)(|L_{ij}|^2+|M_{ij}|^2)
\le(\sigma_1^2+\sigma_2^2)(|L_{ij}|^2+|M_{ij}|^2).
$$

由于 $L,M$ 的 Frobenius 范数均为一，且这个 $Y$ 达到给定 $X$ 所对应的交换子算子范数，有限维界成立。若最大特征值为零，则交换子映射恒为零。对于 Hilbert–Schmidt 算子，将两因子同时压缩到一列递增且并集稠密的有限维子空间。所得压缩按 Hilbert–Schmidt 范数收敛。由 $`\|UV\|_{\rm HS}\le\|U\|_{\rm HS}\|V\|_{\rm HS}`$，交换子也按该范数收敛。前两个奇异值的收敛由它们对算子范数的连续性得到。

记 $\eta_A=d(A,2)^2>0$。将分离引理应用于单位 $T(f)$ 的前两个奇异项之和，得 $\sigma_1(T(f))^2+\sigma_2(T(f))^2\le1-\eta_A$。对任意系数函数 $x,y$，从 $T(y)$ 中减去它在 $T(x)$ 方向的 Hilbert–Schmidt 投影，交换子不发生变化。奇异值界关于 $T(x)$ 二次齐次。楔空间采用欧氏归一化 $`\|x\wedge y\|^2=\|x\|^2\|y\|^2-\langle x,y\rangle^2`$，由系数函数到算子的等距性得到

```math
\tfrac12\|[T(x),T(y)]\|_{\rm HS}^2\le(1-\eta_A)\|x\wedge y\|^2 .
```

$T(x)=0$ 时该式也成立。因此，对所有带宽 $a\le A$，单位可分解楔上的交换子目标值统一由 $1-\eta_A$ 控制。

### 单位水平集上的必要条件

设 $a\le A$ 且 $\gamma(a)=1$。对任一有限维 $U\subset L^2([-a,a])$，记 $C_U$ 为 $C_a$ 到 $\bigwedge^2 U$ 的压缩。设 $B$ 是该空间上一个迹为一的可行 Plücker 对偶。再设 $0\preceq D\preceq B$，且 $D$ 是若干未作迹归一化、秩至多为二的可行 Plücker 对偶之和。由上面的分解引理和可分解楔上的界，

```math
\mathop{\mathrm{tr}}\nolimits(DC_U)\le(1-\eta_A)\mathop{\mathrm{tr}}\nolimits D .
```

$B-D$ 仍半正定并消去全部 Plücker 关系，因此在归一化前仍为可行对偶。由 $\gamma(a)=1$ 的变分刻画，$`\mathop{\mathrm{tr}}\nolimits((B-D)C_U)\le1-\mathop{\mathrm{tr}}\nolimits D`$。合并得

```math
1-\mathop{\mathrm{tr}}\nolimits(BC_U)\ge\eta_A\mathop{\mathrm{tr}}\nolimits D .
```

该估计对 $U$ 一致。对任意目标值趋于一的迹一检验序列，每个这样的对偶分量 $D$ 的迹都趋于零。特别地，当目标值充分接近一时，对偶秩至少为三。该估计控制由可分解楔生成的对偶分量。要证明扩大带宽后的单位水平严格比较，还需控制其余可行对偶。

## Plücker 对偶的混合块

设 $U=U_+\oplus U_-$ 是 $L^2([-a,a])$ 中有限维正、负偏移系数空间的正交直和，两侧均非零。在定义 $\gamma(a)$ 的上确界中，只需考虑这类空间，因为任意有限维空间都包含于其正、负偏移限制各自生成的空间的直和中。采用外幂分解

$$
\bigwedge^2 U=\bigwedge^2 U_+\oplus(U_+\otimes U_-)\oplus\bigwedge^2 U_- .
$$

交换子 Gram 在两个同号空间上为零。记 $C$ 为它在 $U_+\otimes U_-$ 上的压缩。将 $U_-$ 变号的系数变换保持交换子 Gram 与对偶锥，因此可以将对偶矩阵与其变号后的像取平均。该平均消去混合块和同号块之间的耦合，并保持迹与对偶目标值。记归一化之前的混合块为 $X\succeq0$。在标准正交基下，使混合楔的正号标签在前。各含两个正、负标签的 Plücker 方程要求 $\bigwedge^2 U_+$ 与 $\bigwedge^2 U_-$ 间的交叉块为

$$
(\Gamma X)_{ij,k\ell}=X_{ik,j\ell}-X_{i\ell,jk},
\qquad i<j,\quad k<\ell .
$$

这来自对偶与 $z_{ij}z_{k\ell}-z_{ik}z_{j\ell}+z_{i\ell}z_{jk}$ 的配对，其中 $i,j$ 为正号标签，$`k,\ell`$ 为负号标签。一侧恰有三个标签的方程在平均后自动成立。四个标签都同号的方程只约束对应的同号对角块。二次 Plücker 关系张成楔积 Gram 映射的核，所以这些条件已经充分。

对交叉块 $Y$，在

```math
\begin{pmatrix}P&Y\\Y^{\mathsf T}&Q\end{pmatrix}\succeq0
```

且 $P,Q$ 分别消去各自同号 Plücker 关系的条件下，记 $`\mathop{\mathrm{tr}}\nolimits P+\mathop{\mathrm{tr}}\nolimits Q`$ 的最小值为 $\mu(Y)$。最小值存在。Plücker 关系的 Gram 对角元全为零，因此对角块取足够大的单位矩阵倍数即可得到可行解。约束闭合，迹有界的半正定可行集有界。于是 $U$ 上的最小平方和乘数恰为

```math
\max_{X\succeq0,\ X\ne0}
\frac{\mathop{\mathrm{tr}}\nolimits(CX)}{\mathop{\mathrm{tr}}\nolimits X+\mu(\Gamma X)} .
```

确实，平均后的对偶若有非零混合块，其迹至少为上式分母。反过来，采用同号块的最小代价补全就得到迹恰为该分母的对偶。混合块为零的对偶目标值为零，而 $C\succeq0$ 保证上式的最大值非负。

### 秩一情形与近最优对偶的必要条件

设 $X=ww^{\mathsf T}$，并把 $w\in U_+\otimes U_-$ 识别为矩阵 $W:U_-\to U_+$。此时 $\Gamma X=\bigwedge^2 W$。对交叉块 $Y$ 的任意可行补全，取 $Y$ 的极分解因子 $J$，使 $`\|J\|\le1`$ 且 $`\mathop{\mathrm{tr}}\nolimits(J^{\mathsf T}Y)=\|Y\|_*`$。将补全矩阵与对角块为单位矩阵、交叉块为 $`-J`$ 的半正定矩阵配对，得到 $`\mathop{\mathrm{tr}}\nolimits P+\mathop{\mathrm{tr}}\nolimits Q\ge2\|Y\|_*`$。

若 $Y=\bigwedge^2 W$，则 $W$ 的奇异值分解给出两侧均为可分解楔的奇异向量。设 $W$ 的奇异值为 $s_i$，则对应的奇异值为 $s_i s_j$，其中 $i<j$。将两侧对应的楔记为 $u_{ij}$ 和 $v_{ij}$。对以下半正定矩阵按 $i<j$ 求和，

```math
s_i s_j
\begin{pmatrix}u_{ij}\\v_{ij}\end{pmatrix}
\begin{pmatrix}u_{ij}\\v_{ij}\end{pmatrix}^{\mathsf T}
```

便给出 $Y$ 的补全，迹为 $2\sum_{i<j}s_i s_j$。对角块由可分解楔的外积矩阵构成，因此消去全部同号 Plücker 关系。于是

```math
\mathop{\mathrm{tr}}\nolimits X+\mu(\Gamma X)
=\sum_i s_i^2+2\sum_{i\lt j}s_i s_j
=\|W\|_*^2 .
```

记 $`\rho`$ 为单位向量 $`u\in U_+`$ 和 $`v\in U_-`$ 所给出的 $`\langle C(u\otimes v),u\otimes v\rangle`$ 的上确界。将 $`w`$ 写为 $`\sum_i s_i u_i\otimes v_i`$，对 $`C^{1/2}w`$ 应用三角不等式，得到秩一混合块满足 $`\mathop{\mathrm{tr}}\nolimits(CX)\le\rho\|W\|_*^2`$。因此秩一混合块的比值至多为 $`\rho`$，由 Böttcher–Wenzel 不等式，$`\rho`$ 至多为一。

对一般 $X\succeq0$，记 $\nu(X)$ 为所有有限分解 $X=\sum_j w_j w_j^{\mathsf T}$ 中 $`\sum_j\|W_j\|_*^2`$ 的下确界，其中 $W_j$ 为与 $w_j$ 对应的矩阵。相加可行补全即得 $\mu$ 的次可加性，再结合秩一估计得到

```math
\mathop{\mathrm{tr}}\nolimits(CX)\le\rho\,\nu(X),
\qquad
\mathop{\mathrm{tr}}\nolimits X+\mu(\Gamma X)\le\nu(X).
```

若有一致的 $0<\rho_0<1$ 使 $\rho\le\rho_0$，则任意一列精确比值趋于一的混合块必须满足

```math
\liminf\frac{\nu(X)}{\mathop{\mathrm{tr}}\nolimits X+\mu(\Gamma X)}
\ge \frac1{\rho_0}.
```

因此，与各秩一项分别补全相比，合并之后的同号块补全代价必须有一致的降低。这给出了单位水平近最优对偶必须满足的条件。

固定 $A<1$ 时，前面的可分解楔间隔在所有 $a\le A$ 上给出共同上界 $\rho_0<1$。必要时可将 $1-\eta_A$ 略微增大，使所取上界严格为正。

## 一维扩张的精确判据

设 $U$ 为有限维系数空间，$`e`$ 是与 $U$ 正交的单位系数向量。以 $C$ 记 $\bigwedge^2(U\oplus\mathbb Re)$ 上的交换子 Gram 算子，对应交换子范数平方的一半。通过 $u\mapsto u\wedge e$ 识别第二个分量，将该楔空间写成 $\bigwedge^2 U\oplus U$，并用 $00,0e,e0,ee$ 表示相应分块。假定 $H=I_U-C_{ee}\succ0$。

称半正定且消去全部 Plücker 关系的矩阵为对偶可行。对 $\bigwedge^2 U$ 上的任意对偶可行矩阵 $B$，置 $`\delta(B)=\mathop{\mathrm{tr}}\nolimits((I-C_{00})B)`$。对映射 $R:U\to\bigwedge^2 U$，定义

```math
(\mathop{\mathrm{Alt}}\nolimits R)(u,v,w)
=\langle u\wedge v,Rw\rangle-\langle u\wedge w,Rv\rangle
+\langle v\wedge w,Ru\rangle .
```

令 $\mathcal K_B$ 为满足 $`\mathop{\mathrm{Alt}}\nolimits(B^{1/2}YH^{-1/2})=0`$ 的线性映射 $`Y:U\to\mathop{\mathrm{ran}}\nolimits B`$ 所成的空间，记 $\Pi_{\mathcal K_B}$ 为 Hilbert–Schmidt 内积下到该空间的正交投影。保持首块为 $B$ 的所有对偶可行扩张中，与扩张后形式 $I-C$ 的最小配对值恰为

```math
\delta(B)-\left\|\Pi_{\mathcal K_B}\bigl(B^{1/2}C_{0e}H^{-1/2}\bigr)\right\|_{\rm HS}^{\,2}.
```

事实上，半正定扩张的非对角块恰可写成 $B^{1/2}T$，末个对角块写成 $T^*T+D$，其中 $`T:U\to\mathop{\mathrm{ran}}\nolimits B`$ 且 $D\succeq0$。半正定性首先迫使非对角块的像落在 $`\mathop{\mathrm{ran}}\nolimits B`$，再在该像空间上配方即可得到末个对角块的表示。新增的 Plücker 关系含三个 $U$ 中的标签和一个 $e$ 标签，故对这种扩张的唯一约束是 $`\mathop{\mathrm{Alt}}\nolimits(B^{1/2}T)=0`$。与 $I-C$ 配对后，置 $Y=TH^{1/2}$，可得

```math
\delta(B)+\|Y\|_{\rm HS}^2
-2\langle B^{1/2}C_{0e}H^{-1/2},Y\rangle_{\rm HS}
+\mathop{\mathrm{tr}}\nolimits(HD),\qquad Y\in\mathcal K_B .
```

最小值在 $D=0$、$`Y=\Pi_{\mathcal K_B}(B^{1/2}C_{0e}H^{-1/2})`$ 时取到。由有限维平方和锥的对偶性，扩张后的 $U\oplus\mathbb Re$ 上的形式为非平方和，当且仅当存在原空间的对偶可行 $B$ 使上述残差严格为负。可限定 $`\mathop{\mathrm{tr}}\nolimits B=1`$，因为 $B=0$ 的残差为零，且残差正齐次。

因此，若 $a<b$ 且 $\gamma(a)=\gamma(b)=1$，则对每个有限维 $U\subset V_a$、每个满足 $H\succ0$ 的单位向量 $e\in V_b\ominus U$ 以及每个原空间的迹一检验 $B$，都有

```math
\left\|\Pi_{\mathcal K_B}\bigl(B^{1/2}C_{0e}H^{-1/2}\bigr)\right\|_{\rm HS}^{\,2}\le\delta(B).
```

对任何满足 $\delta(B)\to0$ 的原空间检验序列，即使 $U$ 和 $e$ 随序列变化，投影后的耦合仍趋于零。若能证明该耦合的平方下界超过原空间的余量，就能排除水平区间。此判据精确覆盖单个扩张方向。若同时增加多个方向，会出现含两个或更多新标签的关系，本判据并不保证只增加一个方向就能检出所有障碍。

若 $U$ 和 $e$ 均取自 $V_A$ 且 $A<1$，则 $H\succeq\eta_A I$，因为第二个直和分量中的每个向量都是形如 $u\wedge e$ 的可分解楔。

## 单位水平区间的一阶变分必要条件

设 $1/2<a<1$，且对某个 $\eta>0$，$`a+\eta<1`$ 并且 $\gamma$ 在 $[a,a+\eta]$ 上恒等于一。这个假设包含任何正长度单位水平区间的左端点。取任意整数阶数与半带宽序列 $n\to\infty$、$`b/n\to a`$。下面的两个矩极限适用于任意归一化的 Plücker 对偶序列，只需其交换子目标值趋于一。

使用原始对角线系数，将 $`F_{n,b}/2`$ 的两个自然 Gram 矩阵均除以 $`n^2`$。在楔坐标上记 $`c_i=1-|i|/n`$，$`N=\mathop{\mathrm{diag}}\nolimits(c_i c_j)`$，并记 $`H_n`$ 为同样缩放后的原始交换子 Gram 矩阵。$`H_n`$ 仅在混合楔坐标 $`W_{ij}=z_{+i,-j}`$（$`i,j>0`$）上非零。当 $`i-j=p-q`$ 时，矩阵元为

$$
(H_n)_{(i,j),(p,q)}
=\frac{\min(i,j,p,q,n-i,n-j,n-p,n-q)}{n^2}.
$$

令 $v_d$ 在 $i-j=d$ 的混合楔坐标上为一，在其余坐标上为零。置

```math
R=\frac1n\sum_d v_dv_d^{\mathsf T},\qquad
D_n=\mathop{\mathrm{diag}}\nolimits(c_i+c_j)-R .
```

定义 $R_{\rm lo}$ 为仅保留 $R$ 中满足 $\min(i,j,p,q)\le\min(n-i,n-j,n-p,n-q)$ 的矩阵元。固定差值时，四个幅度的最大值与最小值之和为 $i+q=p+j$，故这个条件等价于 $i+q\le n$。矩阵配对记为 $`\langle A,B\rangle=\mathop{\mathrm{tr}}\nolimits(AB)`$。若半正定 Plücker 对偶序列 $B_n$ 满足 $\langle B_n,N\rangle=1$ 且 $\langle B_n,H_n\rangle\to1$，则

$$
\langle B_n,D_n\rangle\longrightarrow0,
\qquad
\langle B_n,R_{\rm lo}\rangle\longrightarrow0 .
$$

### 近最优对偶的小位移截断损失为三次量级

固定 $a<A<1$。当 $n$ 充分大时，$`b/n\le A`$。置 $K=N^{-1/2}H_nN^{-1/2}$、$`\widehat B=N^{1/2}B_nN^{1/2}`$，则 $`\mathop{\mathrm{tr}}\nolimits\widehat B=1`$。由于 $N^{1/2}$ 是系数线性映射 $`\mathop{\mathrm{diag}}\nolimits(\sqrt{c_i})`$ 的二次外幂，此合同变换保持 Plücker 对偶可行性。记 $g_n=\gamma_{n,b}$、$`e_n=g_n-\langle\widehat B,K\rangle\ge0`$。乘数收敛给出 $g_n\to1$ 和 $e_n\to0$。

固定充分小的 $h>0$，置 $k=\lfloor hn\rfloor$、$`s=k/n`$。令 $P$ 为仅保留 $|i|>k$ 的系数标签所诱导的楔空间投影，置 $Q=I-P$。每个混合差值块至多有 $b$ 行，其中至多 $k$ 行被删去，因为在固定差值块中较小的幅度取连续正整数。凡涉及被删行的矩阵元，其绝对值至多为 $k/(n^2(1-A)^2)$。逐块估计 Frobenius 范数，再对所有块取最大值，得到

```math
\|QKP\|\le C_A h^{3/2},\qquad \|QKQ\|\le C_A h^2 ,
```

其中 $C_A$ 仅依赖 $A$。记 $`\tau=\mathop{\mathrm{tr}}\nolimits(Q\widehat BQ)`$。由系数空间的限制以及对偶可行性，$`P\widehat BP`$ 与 $K$ 的配对至多为 $g_n(1-\tau)$。被删去的对角块贡献至多为 $C_A h^2\tau$。由半正定性，

```math
\|P\widehat BQ\|_1
\le \|P\widehat B^{1/2}\|_{\rm HS}\|\widehat B^{1/2}Q\|_{\rm HS}
=\sqrt{(1-\tau)\tau},
```

其中 $`\|\cdot\|_1`$ 为迹范数。因此

$$
(g_n-C_Ah^2)\tau
\le e_n+2C_Ah^{3/2}\sqrt{\tau}.
$$

固定充分小的 $h$ 后，对所有充分大的 $n$，左侧系数至少为 $1/2$。配方可得 $\tau\le 4e_n+16C_A^2 h^3$。投影所损失的交换子配对绝对值至多为 $C_Ah^2\tau+2C_Ah^{3/2}\sqrt{\tau}$。置 $B_P=PB_nP$，它是保留标签上的原始坐标对偶。对每个固定的 $h$，于是有

$$
\big|\langle B_P,N-H_n\rangle\big|\le O_A(h^3)+o_{n\to\infty}(1).
$$

同样的分解给出 $`\|\widehat B-P\widehat BP\|_1\le\tau+2\sqrt{\tau}`$。算子 $`N^{-1/2}D_nN^{-1/2}`$ 与 $`N^{-1/2}R_{\rm lo}N^{-1/2}`$ 的算子范数均一致有界。事实上，前者的对角项至多为 $2/(1-A)$，而两个归一化 $R$ 矩阵的绝对行和均至多为 $A/(1-A)^2$。补回被删标签对所求两个矩的改变量至多为 $O_A(h^{3/2})+o_{n\to\infty}(1)$。

### 两种变分的双向比较

固定充分小的 $h>0$，使下文出现的各带宽比例极限均在 $(0,a+\eta]$ 内。由单调性，相应的极限乘数至多为一。以下各比较均取 $`\varepsilon\in\{-1,1\}`$，有 $s\to h$，且最终 $k<\min(b,n-b)$。在保留标签上作重标号 $\pm i\mapsto\pm(i+\varepsilon k)$，其中 $i>k$。重标号与补零保持半正定 Plücker 对偶可行性，因为在可分解楔上消失的二次式经拉回后仍有此性质。原始 Gram 矩阵仍统一除以旧阶数的平方 $n^2$。由于 $`\mathop{\mathrm{tr}}\nolimits(B_P)\le (1-A)^{-2}`$，且新对角线权重除以 $n$ 后均有界，任一新范数 Gram 矩阵 $N'$ 与变换后的 $B_P$ 的配对一致有界。因此与新最优乘数比较，得到

$$
\langle B_P,N'-H'\rangle
\ge (1-\gamma_{n',b'})\langle B_P,N'\rangle
\ge -o_{n\to\infty}(1)
$$

对每个固定的 $h$ 及每个符号均成立。这里 $N',H'$ 均已拉回到旧的保留标签上。

先取 $n'=n+2\varepsilon k$、$`b'=b+\varepsilon k`$。新半带宽比的极限为 $(a+\varepsilon h)/(1+2\varepsilon h)$，随 $h\downarrow0$ 趋于 $a$。每个保留混合矩阵元涉及的四个深度及四个幅度均改变 $\varepsilon k$，固定差值保持不变。除以 $n$ 后，各范数因子改变 $\varepsilon s$。因此在保留楔坐标上有

$$
N'-H'=N-H_n+\varepsilon sD_n+s^2 I .
$$

分别应用两个符号的比较，再用截断配对的三次估计及 $`\mathop{\mathrm{tr}}\nolimits(B_P)\le (1-A)^{-2}`$，得

$$
\limsup_{n\to\infty}|\langle B_P,D_n\rangle|\le O_A(h) .
$$

补回被删标签，再令 $h\downarrow0$，即得 $\langle B_n,D_n\rangle\to0$。

再取 $n'=n$、$`b'=b+\varepsilon k`$，新半带宽比的极限为 $a+\varepsilon h$。记 $R_{\rm hi}=R-R_{\rm lo}$。四个幅度的最小值改变 $\varepsilon k$，四个深度的最小值改变 $-\varepsilon k$。若保留原先取到最小值的分支，得到 $H'=H_n+\varepsilon s(R_{\rm lo}-R_{\rm hi})+E$，其中 $E$ 的矩阵元仅可能在 $|i+q-n|\le2k$ 时非零。单项的分支误差至多为 $2k/n^2$。给定 $(i,j)$ 及固定差值，$`i+q`$ 随配对指标 $(p,q)$ 取连续整数。故由绝对行和界，有 $`\|E\|\le 2k(4k+1)/n^2`$。各范数因子改变 $-\varepsilon s$，从而有精确比较

$$
N'-H'=N-H_n-\varepsilon s(D_n+2R_{\rm lo})+s^2 I-E .
$$

这里 $|\langle B_P,E\rangle|\le O_A(h^2)+o_{n\to\infty}(1)$。使用两个符号可得 $\limsup_{n\to\infty}|\langle B_P,D_n+2R_{\rm lo}\rangle|\le O_A(h)$。补回被删标签并令 $h\downarrow0$，再用已证的第一个矩极限，便得第二个矩极限。

## 单位水平区间的二阶必要条件

设 $0<a<q<1$ 且 $\gamma(a)=\gamma(q)=1$。取 $b_n/n\to a$，其中 $n\to\infty$。原始对角线系数的无量纲权重为 $c_i=1-|i|/n$，楔坐标度量为 $`N_n=\mathop{\mathrm{diag}}\nolimits(c_ic_j)`$。平方交换子项的一半在这个尺度上的 Gram 矩阵记为 $G_n$。它在每个混合块 $i-j=p-q$ 的元素为 $n^{-1}\min(\ell_{ij},\ell_{pq})$，其中 $i,j,p,q$ 均为正数，$`\ell_{ij}=\min(i,j,n-i,n-j)/n`$。其余块为零。因此，$`N_n-G_n`$ 是 $F_{n,b_n}/(2n^2)$ 在原始对角线系数上的 Gram 矩阵。

选取最优对偶矩阵 $B_n\succeq0$，使其消去 Plücker 关系并满足 $\langle B_n,N_n\rangle=1$。系数标签反射保持目标和度量，因此可将矩阵对反射平均。还可取只支撑在非零标签上的矩阵。因为 $n$ 充分大时最优值为正，去掉零标签的投影保持交换子目标值。若此操作减少了度量配对，重新归一化便会提高目标值。

记 $T_{m,n}$ 和 $T_{p,n}$ 分别为 $B_n$ 在混合和同号楔坐标上的普通迹，并置 $T_n=T_{m,n}+T_{p,n}$。对正号同号楔坐标定义

$$
S_n=\sum_{0<i<j}(B_n)_{ij,ij},\qquad
P_n=\sum_{0<i<j}c_ic_j(B_n)_{ij,ij},\qquad
L_n=\sum_{0<i<j}(c_i+c_j)(B_n)_{ij,ij}.
$$

由反射不变性，负号同号楔坐标上的相应量也为 $S_n,P_n,L_n$。特别地，$`2S_n=T_{p,n}`$。对整数 $d$，记 $j_{n,d}$ 为 $B_n$ 在混合块 $i-j=d$ 中所有行列元素之和，并定义有限测度

```math
\mu_n=\frac1n\sum_d j_{n,d}\,\delta_{d/n}.
```

任意子列都有进一步的子列，使上述标量收敛、测度 $\mu_n$ 弱收敛。记相应的极限为 $T_m,T_p,T,P,L$ 和 $\mu$，其中 $T=T_m+T_p$。测度 $\mu$ 为偶测度，支撑在 $[-a,a]$，且密度几乎处处满足 $0\le d\mu/dd\le T$。每个这样的极限都满足

**(1)**

```math
\liminf_{h\downarrow0}\frac{1}{2h^2}
\int_{\mathbb R}(2h-|d|)_+\,d\mu(d)
\ \ge\ T_m-T_p+\frac{L^2}{P}.
```

当 $P=0$ 时将该商定义为零。特别地，$`L^2/P\le T_m+3T_p`$。若省略证明中的正负号缩放，仍可得到右边为 $T_m-T_p$ 的不等式。

**固定偏移块的估计。** 对支撑在非零标签上的任一可行半正定矩阵 $B$，令二次型泛函满足 $\mathcal L(z_\alpha z_\beta)=B_{\alpha,\beta}$。按所写的方向记 $W_{ij}=z_{+i,-j}$、$`U_{ip}=z_{+i,+p}`$、$`V_{jq}=z_{-j,-q}`$。由 Plücker 正交性，

$$
\mathcal L(W_{ij}W_{pq})
=\mathcal L(W_{iq}W_{pj})+\mathcal L(U_{ip}V_{jq}).
$$

对 $i-j=p-q=d$ 求和。在该集合上，$`(i,p)\mapsto(i,p-d)`$ 与 $(i,p)\mapsto(p,i-d)$ 都单射到混合坐标对。对这两列坐标使用由半正定性得到的 Cauchy–Schwarz 不等式，第一项之和的绝对值至多为 $T_m(B)$。对同号项，$`(i,p)`$ 到 $(i-d,p-d)$ 同样单射，每个无序对计数两次。因此第二项之和的绝对值至多为 $2\sqrt{T_+(B)T_-(B)}\le T_p(B)$，其中 $T_\pm(B)$ 分别是两侧的同号迹。偏移块的和是平方在半正定矩阵下的取值，故非负。于是 $0\le j_{n,d}\le T_n$。固定 $a<A<1$。由归一化，对充分大的 $n$ 有 $T_n\le(1-A)^{-2}$，故这些测度的总质量有界，且支撑在共同的紧区间上。反射保证测度为偶测度。对任一非负且紧支撑的连续函数 $\psi$，

```math
\int\psi\,d\mu_n\le T_n\frac1n\sum_{d\in\mathbb Z}\psi(d/n).
```

取极限即得 $\mu$ 受 $T$ 倍 Lebesgue 测度控制。支撑区间趋近 $[-a,a]$，所以极限测度满足所述各项性质。

**固定平移半径后的裁剪。** 固定充分小的 $h>0$ 使 $a+h<q$，取 $k=\lfloor hn\rfloor$、$`h_n=k/n`$，只保留 $|i|>k$ 的标签。记诱导的楔空间投影为 $\Pi$。归一化坐标下，$`\widehat B_n=N_n^{1/2}B_n N_n^{1/2}`$ 的迹为一。三次裁剪估计给出最优解的迹损失 $`x=\mathop{\mathrm{tr}}\nolimits((I-\Pi)\widehat B_n)=O_A(h_n^3)`$。令 $\widetilde B_n=\Pi B_n\Pi/(1-x)$，它仍可行，度量配对为一，且保持反射不变性。其目标值与原最优值之差为 $O_A(h_n^3)$，从而

$$
\limsup_{n\to\infty}\langle\widetilde B_n,N_n-G_n\rangle\le O_A(h^3).
$$

这里及下文中的常数可对充分小的所有 $h$ 统一选取。普通迹和各加权对角和的变化量为 $O_A(h_n^3)$，因为 $\Pi$ 与 $N_n$ 可交换，丢失的原始迹至多为 $(1-A)^{-2}x$，而归一化将保留迹乘以 $1/(1-x)$。$`L_n^2/P_n`$ 的变化也有相同的界。令 $m=1-A$。在锥 $S\ge0$、$`P\ge m^2S`$、$`0\le L\le 2S`$ 上，$`L^2/P`$ 对 $L,P$ 的偏导数有界，且由 $L^2/P\le4S/m^2$ 可在 $P=0$ 处连续延拓。因此这一函数在该锥上满足 Lipschitz 条件。

对有界的偏移检验函数 $f$，$`\int f\,d\mu_n`$ 的原始矩阵在每个混合块 $d$ 上取值 $f(d/n)/n$，其余元素为零。经 $N_n^{-1/2}$ 合同变换后，每个元素的绝对值至多为 $`\|f\|_\infty/[n(1-A)^2]`$。每个混合块至多有 $`b_n`$ 行，其中删去的至多 $`k`$ 行。按行和估计保留和删去两个对角块，算子范数分别为 $`O_A(\|f\|_\infty)`$ 和 $`O_A(\|f\|_\infty h_n)`$。两部分之间的非对角块由 Frobenius 范数得算子范数 $`O_A(\|f\|_\infty\sqrt{h_n})`$。$`\widehat B_n`$ 相应的非对角块的迹范数至多为 $\sqrt{x(1-x)}$，可分解 $\widehat B_n$ 再使用 Hilbert–Schmidt Cauchy–Schwarz 不等式。投影从对角块删去的迹为 $x$，重新归一化在保留块补回相等的迹。故裁剪后的测度 $\widetilde\mu_n$ 满足

```math
\left|\int f\,d(\widetilde\mu_n-\mu_n)\right|
\le O_A(\|f\|_\infty h_n^2).
```

特别地，对 $f(d)=(2h_n-|d|)_+$，误差为 $O_A(h_n^3)$。

**对称平移。** 在同一阶数 $n$，将保留的正号幅度 $i$ 移到 $i+k$，将负号幅度 $j$ 移到 $j-k$。同时考虑将 $k$ 换为 $-k$ 的反向平移。沿这两个线性代换推前，均得到半带宽不超过 $b_n+k$ 的可行原始对偶。第一个平移将混合块 $d$ 送到 $d+2k$。混合对的长度等于 $\min(m_{ij},1-m_{ij})-|d|/(2n)$，其中 $m_{ij}=(i+j)/(2n)$。平移保持平均幅度，因此该块内每个长度和每对长度的最小值都变化 $(|d|-|d+2k|)/(2n)$。反向平移将这里的 $d+2k$ 换成 $d-2k$。对两个平移后的度量取平均，每个混合对角权重减少 $h_n^2$，每个同号对角权重增加 $h_n^2$。故在不作缩放时，这两个推前对偶在乘数一处的平均取值等于

```math
\langle\widetilde B_n,N_n-G_n\rangle
+h_n^2(\widetilde T_{p,n}-\widetilde T_{m,n})
+\frac12\int(2h_n-|d|)_+\,d\widetilde\mu_n(d).
```

每次平移后，还可把正号系数乘以 $r>0$，负号系数乘以 $r^{-1}$。混合楔坐标及其交换子目标不变。对第一个平移，两侧同号项分别变为
$r^4(\widetilde P_n-h_n\widetilde L_n+h_n^2\widetilde S_n)$
和 $r^{-4}(\widetilde P_n+h_n\widetilde L_n+h_n^2\widetilde S_n)$。对 $r$ 取最小，其和为

$$
2\sqrt{(\widetilde P_n+h_n^2\widetilde S_n)^2-h_n^2\widetilde L_n^2}
=2\widetilde P_n+h_n^2
\left(2\widetilde S_n-\frac{\widetilde L_n^2}{\widetilde P_n}\right)
+O_A(h_n^4\widetilde S_n).
$$

对反向平移也得到相同的最小值。若 $\widetilde P_n=0$，则两侧的贡献均为零。否则，提出因子 $\widetilde P_n$，再利用 $\widetilde P_n\ge (1-A)^2\widetilde S_n$ 和 $\widetilde L_n\le2\widetilde S_n$，对平方根在一的固定邻域内作 Taylor 展开，即得此式。由于每个平移后的权重都在原权重的固定正倍数之间，$`h`$ 充分小时最优缩放因子及其倒数一致有界。

由乘数收敛，$`\gamma_{n,b_n+k}\to\gamma(a+h)=1`$。平移并缩放后的对偶与相应目标度量的配对一致有界。对每个这样的对偶，它在乘数一处的取值至少为 $1-\gamma_{n,b_n+k}$ 乘以该度量配对，故两取值的平均数的下极限非负。固定 $h$，沿原来选定的子列取极限，并按上述误差界将裁剪后的量换成未裁剪量，得到

```math
0\le h^2\left(T_p-T_m-\frac{L^2}{P}\right)
+\frac12\int(2h-|d|)_+\,d\mu(d)+O_A(h^3).
```

对每个固定的 $h$ 均可使用同一组子列极限，因为在取 $n\to\infty$ 前，所有估计均与未裁剪序列作比较。两边除以 $h^2$，再令 $h\downarrow0$，即得 (1)。最后，(1) 中的三角函数对 Lebesgue 测度的积分为 $4h^2$，故左端至多为 $2T$，从而得到所述标量不等式。

## 原系数下仍需证明的步骤

可分解楔上的统一间隔保证，只要带宽比例与一保持固定距离，单方向扩张判据中的矩阵 $H$ 就一致正定。若对每个可能的左端点 $a$ 以及任意小的一列 $h>0$，均能在某个有限维 $U\subset V_a$ 上选出一个对偶检验和一个 $V_{a+h}\ominus U$ 中的单位方向，使投影耦合强度的平方严格超过原检验与一的差额，扩张公式就给出 $\gamma(a+h)>1$ 沿 $h\downarrow0$ 成立，进而推出 $a_-=a_+$。支撑维数和混合块估计缩小了需要考虑的检验范围。变分恒等式还给出了水平区间对所有有限阶渐近最优序列施加的必要条件。

对于剩余的高秩对偶，尚未证明所需的耦合下界，也未从驻定条件中导出矛盾。若水平集确有正长度，有限阶乘子在其内部怎样选定阈值亦未解决。因此 $b_{\rm SOS}(n)/n$ 的无条件收敛仍属开放问题。本文全部结论均由所列估计、有限维代数或 Hilbert 空间论证得出，无须有限阶数值实验。
