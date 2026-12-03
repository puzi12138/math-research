# 外臂长度重复时的双分叉树加权染色

[English](weighted-tree-colorings-equal-arms.md) · **简体中文**

设有 $q\ge3$ 种颜色，颜色 $i$ 的权重为 $w_i>0$。对树 $T$，定义

$$
Z_T(w)=\sum_{\sigma\ \mathrm{proper}}\prod_{v\in V(T)}w_{\sigma(v)},
$$

其中求和遍历所有合法染色，即每条边两端颜色不同的染色。

**定理。** 设树 $T$ 恰有两个度数至少为三的分叉点，两点距离为奇数 $d$。从分叉点到叶子且不经过两点之间任何一条连接边的路径称为外臂。设所有外臂的长度均为正整数 $a$，两个分叉点的外臂条数分别为 $m\ge2$ 和 $k\ge2$。若 $a(m+k)$ 为偶数，则

$$
Z_T(w)\ge Z_{P_n}(w),\qquad n=d+1+a(m+k).
$$

当且仅当所有颜色权重相等时取等。特别地，当外臂具有相同的正偶数长度时，两分叉点的距离可以是任意正奇数，两端的外臂条数可以取任意 $m,k\ge2$。

当两个分叉点相邻时，结论也允许外臂长短不一，只需每种长度至少出现两次，且外臂总长度为偶数。

当颜色权重为正整数时，$`Z_T(w)`$ 等于从 $T$ 到部大小为 $w_1,\ldots,w_q$ 的完全多部图的同态数。每个合法染色指定了每个顶点映入哪个部，染色权重给出了各顶点在指定部内选择像的总方式数。完全多部目标图的路径极小问题见 Galvin、Marmorino、McMillon、Nir 和 Redlich 提出的问题 6.4。[Hoffman–London graphs，第 6 节](https://arxiv.org/html/2512.23828v1#S6)

## 1. 奇数边路径的对数凹性

记 $w=(w_1,\ldots,w_q)^{\mathsf T}$，令 $\mathbf 1$ 为全一向量，取转移矩阵 $`A_{ij}=w_j\mathbf 1_{\{i\ne j\}}`$。由细致平衡 $w_i A_{ij}=w_j A_{ji}$，矩阵 $A$ 在以下加权内积中自伴。

$$
\langle f,g\rangle_w=\sum_{i=1}^q w_i f_i g_i,\qquad
L_j=\langle\mathbf 1,A^j\mathbf 1\rangle_w=Z_{P_{j+1}}(w)\quad(j\ge0).
$$

最后一个等式可从路径的一端开始计数得到。内积计入起点的颜色权重，每次转移计入下一个顶点的颜色权重。

令 $`D=\mathop{\mathrm{diag}}\nolimits(\sqrt{w_1},\ldots,\sqrt{w_q})`$。由 Sylvester 惯性定律，对称矩阵

$$
DAD^{-1}=D(\mathbf 1\mathbf 1^{\mathsf T}-I)D
$$

恰有一个正特征值 $\lambda$ 和 $q-1$ 个负特征值 $\lambda_2,\ldots,\lambda_q$。这是因为 $\mathbf 1\mathbf 1^{\mathsf T}-I$ 在 $\mathbf 1$ 方向的特征值为 $q-1$，在其正交补上的特征值为 $-1$。矩阵 $A^2$ 的每个元素均为正。两端颜色不同时，可经第三种颜色完成两步转移。两端颜色相同时，可经任意一种其他颜色返回。由 Perron–Frobenius 定理，非负矩阵 $A$ 的平方为正，故 $|\lambda_j|<\lambda$ 对 $j=2,\ldots,q$ 成立。

取一组在 $\langle\cdot,\cdot\rangle_w$ 下正交归一的特征向量，令 $b_j$ 为 $\mathbf 1$ 在第 $j$ 个特征向量上的坐标，其中 $j=1$ 对应 $\lambda$。对实数 $x\ge0$ 定义

$$
F(x)=\lambda b_1^2-\sum_{j=2}^q (-\lambda_j)b_j^2
       \left(\frac{\lambda_j^2}{\lambda^2}\right)^x,\qquad
L_{2p+1}=\lambda^{2p}F(p)\quad(p=0,1,2,\ldots).
$$

各底数 $\lambda_j^2/\lambda^2$ 均严格介于零和一之间，其 $x$ 次幂关于 $x$ 递减且严格凸。因此 $F$ 非减且为凹函数，并有 $F(x)\ge F(0)=L_1>0$。由于对数函数单调递增且为凹函数，可知

$$
G(x)=2x\log\lambda+\log F(x)
$$

在 $[0,\infty)$ 上为凹函数，并在整数点满足 $G(p)=\log L_{2p+1}$。若颜色权重不全相等，则 $A\mathbf 1=(\sum_i w_i)\mathbf 1-w$ 与 $\mathbf 1$ 不成比例。因此至少有一个 $j\ge2$ 使得 $b_j$ 非零。此时 $F$ 和 $G$ 都严格凹。

## 2. 将外臂等长的树与同阶路径比较

令 $z=A^a\mathbf 1$。若某分叉点的颜色为 $i$，则一条外臂贡献的权重和为 $z_i$，其中分叉点自身的权重已略去。令 $t=(m+k)/2$。两分叉点之间的连接路径在其有序端点颜色对上定义概率分布

$$
\pi(i,j)=\frac{w_i(A^d)_{ij}}{L_d}.
$$

$A^d$ 的细致平衡使 $\pi(i,j)=\pi(j,i)$。记 $\mathbb E_\pi$ 为对此分布取期望，对连接路径和各外臂求和可得

```math
\begin{aligned}
\frac{Z_T(w)}{L_d}
 &=\mathbb E_\pi\!\left[\frac{z_i^m z_j^k+z_j^m z_i^k}{2}\right]
 \\ &\ge \mathbb E_\pi[(z_i z_j)^t]
 \ge \bigl(\mathbb E_\pi[z_i z_j]\bigr)^t.
\end{aligned}
```

第一个不等式是算术平均与几何平均不等式。两个分叉点各有至少两条外臂，故 $t\ge2$。第二个不等式来自 $s^t$ 在 $s>0$ 上的凸性。由 $A$ 的自伴性，

$$
\mathbb E_\pi[z_i z_j]
=\frac{\langle A^a\mathbf 1,A^d A^a\mathbf 1\rangle_w}{L_d}
=\frac{L_{d+2a}}{L_d}.
$$

令 $p_0=(d-1)/2$。由 $d$ 为奇数且 $a(m+k)$ 为偶数，$`p_0`$、$`p_0+a`$ 和 $p_0+at$ 都是整数。又有 $p_0+a=(1-1/t)p_0+(1/t)(p_0+at)$。将 $G$ 的凹性用于这三点，得到

$$
\log L_{d+2a}\ge
\left(1-\frac1t\right)\log L_d+\frac1t\log L_{d+a(m+k)}.
$$

因此

$$
Z_T(w)\ge L_d\left(\frac{L_{d+2a}}{L_d}\right)^t
       \ge L_{d+a(m+k)}=Z_{P_n}(w).
$$

若颜色权重不全相等，严格凹性使第二个不等式严格成立。若各颜色权重均为 $c$，每种合法染色的权重都是 $c^n$，而任意 $n$ 顶点树都有 $q(q-1)^{n-1}$ 种合法染色，故取等。

## 3. 相邻分叉点与多种外臂长度

**推论。** 设两个分叉点相邻。对每种出现过的外臂长度 $a$，记 $h_a$ 为它在两个分叉点处出现的总次数。若每个 $h_a\ge2$，且 $\sum_a a h_a$ 为偶数，则对 $n=2+\sum_a a h_a$ 有 $Z_T(w)\ge Z_{P_n}(w)$，当且仅当所有颜色权重相等时取等。

对每个非负整数 $\ell$，记 $M_\ell=A^\ell\mathbf 1$。当 $w_i\ge w_j$ 时，有 $M_\ell(i)\le M_\ell(j)$ 且 $w_iM_\ell(i)\ge w_jM_\ell(j)$。在 $\ell=0$ 时两式均成立。对相异颜色 $i,j$，可用以下恒等式完成归纳。

$$
\begin{aligned}
M_{\ell+1}(i)-M_{\ell+1}(j)
 &=w_jM_\ell(j)-w_iM_\ell(i),\\
w_iM_{\ell+1}(i)-w_jM_{\ell+1}(j)
 &=(w_i-w_j)\sum_{b\ne i,j}w_bM_\ell(b)
   +w_iw_j\bigl(M_\ell(j)-M_\ell(i)\bigr).
\end{aligned}
$$

将颜色按 $w_1\le\cdots\le w_q$ 排列。当 $d=1$ 时，在分布 $\pi$ 下，两个不同颜色的两种排列具有相同的概率。令 $(I,J)$ 为按升序排列的端点颜色对，则 $I<J$，且对 $i<j$ 有 $\mathbb P(I=i,J=j)=2w_iw_j/L_1$。记 $Y_a=M_a(I)M_a(J)$、$`t_a=h_a/2`$。对端点颜色的两种排列求平均，再用算术平均与几何平均不等式，可得

```math
\frac{Z_T(w)}{L_1}\ge \mathbb E\!\left[\prod_a Y_a^{t_a}\right].
```

具体而言，每条长为 $a$ 的外臂贡献所在分叉点的一个 $M_a$ 因子。两种排列的权重相乘后，$`M_a(I)`$ 和 $M_a(J)$ 各出现 $h_a$ 次，取平方根后指数即为 $t_a$。

若 $f,g$ 都是 $(I,J)$ 的函数，且关于两个坐标分别非增，则 $`\mathop{\mathrm{Cov}}\nolimits(f,g)\ge0`$。给定 $I=i$ 时，$`J`$ 在 $j>i$ 上以正比于 $w_j$ 的权重分布。增大 $i$ 只会移除分布中较小的 $j$，故 $J$ 的条件分布按随机序非减。于是 $f$ 和 $g$ 的条件均值都随 $i$ 非增。在每个固定的 $i$ 下，由同向单调函数的一维协方差不等式，条件协方差非负。两条件均值的协方差也由同一不等式得出非负，再用全协方差公式即得结论。一维不等式可由下式看出，其中 $X'$ 是 $X$ 的独立副本。$`2\mathop{\mathrm{Cov}}\nolimits(u(X),v(X))=\mathbb E[(u(X)-u(X'))(v(X)-v(X'))]`$。

由前面的归纳，每个 $Y_a$ 都为正，且关于两个坐标分别非增。它们的正次幂及乘积也具有相同的单调性。反复应用协方差不等式，再由 $t_a\ge1$ 应用 Jensen 不等式，得到

```math
\mathbb E\!\left[\prod_a Y_a^{t_a}\right]
\ge \prod_a \mathbb E[Y_a^{t_a}]
\ge \prod_a \bigl(\mathbb E[Y_a]\bigr)^{t_a}
=\prod_a \left(\frac{L_{1+2a}}{L_1}\right)^{t_a}.
```

由于 $M_a(i)M_a(j)$ 在交换两个颜色时保持不变，最后一个等式可用第 2 节在 $d=1$ 时的转移矩阵计算得到。

令 $B=\sum_a a t_a$，并令 $g(x)=G(x)-G(0)$。由假设，$`B`$ 为整数。因为所有 $t_a\ge1$，且外臂总数至少为四，每种出现的长度都满足 $0<a<B$。由凹性及 $g(0)=0$，可得 $g(a)\ge (a/B)g(B)$。当权重不全相等时不等式严格成立。乘以 $t_a$ 后求和，得到

$$
\sum_a t_a\log\left(\frac{L_{1+2a}}{L_1}\right)
=\sum_a t_a g(a)\ge g(B)
=\log\left(\frac{L_{1+2B}}{L_1}\right).
$$

故 $Z_T(w)\ge L_{1+2B}=Z_{P_n}(w)$，权重不全相等时为严格不等式。全等权时，由第 2 节的染色计数可知取等。

## 4. 相邻分叉点的一次并臂

当两个分叉点相邻且所有外臂都长为二时，还可以直接比较一次并臂前后的树。设两个分叉点的外臂条数分别为 $m$ 和 $k$，其中 $m\ge k\ge2$。在有 $m$ 条外臂的一端，将一条外臂的第一个顶点与分叉点断开，再将它接到另一条外臂的叶子上。由此得到同阶树 $T'$，原来的两条二边外臂合为一条四边外臂。以下证明，颜色权重不全相等时有 $Z_T(w)>Z_{T'}(w)$。第 2 节已直接证明与同阶路径的比较。

记 $H=M_2^{m-2}A(M_2^k)$ 为两条待并外臂以外的部分在所选分叉点处的贡献。向量乘方和乘积均逐分量进行。对颜色 $i,j$，设 $x=w_i>y=w_j$，令 $U=\sum_{b\ne i,j}w_b$、$`E_0=\sum_{b\lt c,\ b,c\ne i,j}w_b w_c`$。再记 $E=\sum_{b<c}w_b w_c$、$`C=E+E_0`$。展开 $M_2=A^2\mathbf 1$ 得

$$
M_2(i)=C+yU,\qquad M_2(j)=C+xU,\qquad C-xU=xy+yU+2E_0>0.
$$

所以 $r=M_2(i)/M_2(j)$ 是 $1$ 与 $y/x$ 的凸组合，其中 $1$ 的系数 $C/(C+xU)>1/2$。特别地，$`1>r>(1+y/x)/2\ge\sqrt{y/x}`$。令 $S=\sum_{b\ne i,j}w_b M_2(b)^k$、$`B=xM_2(i)^k`$，两者均为正数。剩余部分的贡献之比为

```math
\frac{H(i)}{H(j)}
=r^{m-2}\frac{S+yM_2(j)^k}{S+xM_2(i)^k}
=\frac{S}{S+B}\,r^{m-2}+\frac{B}{S+B}\,\frac{y}{x}r^{m-2-k}.
```

凸组合中的第一个值至多为一。由 $m\ge k$ 和 $r<1$，第二个值至多为 $(y/x)r^{-2}<1$。因此对每一对 $w_i>w_j$，都有 $H(i)<H(j)$。若两种颜色等权，交换两色可知 $H(i)=H(j)$。

由两臂合并的狄利克雷恒等式得到染色权重差。[并臂比较，式 (5)](weighted-tree-colorings-odd-bridge.zh-CN.md#3-与同阶路径比较)

$$
Z_T(w)-Z_{T'}(w)
=\frac12\sum_{i,j}w_i(A^2)_{ij}
    \bigl(H(i)-H(j)\bigr)\bigl(M_2(i)-M_2(j)\bigr).
$$

对任意颜色对，两项差值的符号相同。若存在不等权的颜色对，它的贡献严格为正，因为 $(A^2)_{ij}>0$ 且两项差值均严格。全等权时，由任意同阶树的染色计数可知取等。

[奇距双三度分叉](weighted-tree-colorings-odd-bridge.zh-CN.md) · [任意正权的三色定理](weighted-tree-colorings-three-colors.zh-CN.md)
