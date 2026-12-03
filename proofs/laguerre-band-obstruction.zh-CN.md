# Toeplitz 矩阵在固定带宽比例上的非平方和定理

[English](laguerre-band-obstruction.md) · **简体中文**

设 $X,Y$ 为实 $n$ 阶 Toeplitz 矩阵，对角线 $-b,\ldots,b$ 的系数分别独立取值，其余系数为零。考虑多项式

```math
F_{n,b}=2\bigl(\|X\|_F^2\|Y\|_F^2-\langle X,Y\rangle_F^2\bigr)-\|XY-YX\|_F^2 .
```

**定理。** 存在显式常数 $a<1$ 和 $n_0$，使得对每个 $n\ge n_0$ 及每个 $\lfloor an\rfloor\le b\le n-1$，$`F_{n,b}`$ 均不能表示为对角线系数的实多项式平方和。可取

```math
m=2^{9\,961\,474},\qquad q=2^{\,2^{100m^4}},\qquad
a=1-\frac{1}{2q^2},\qquad n_0=q^{10m}.
```

证明把一个已知的有限维障碍转移到全部这些阶数，整个过程中只使用同一组 $4m$ 个实变量。Zhu 与 Nie 已证明，对上述具体深度 $m$，只保留每侧最外面 $m$ 条对角线的限制型是非平方和，原例的矩阵阶数可取 $2m$。本文证明，随着阶数增大，即使将每侧最外面固定正比例的对角线全部置零，非平方和障碍仍然存在。[Zhu 与 Nie，引理 2.2、命题 D.1](https://arxiv.org/pdf/2610.08980v3#page=23)

尺度在此起决定作用。映射 $X\mapsto X\otimes I_s$ 会把范数平方的乘积和内积的平方都乘上 $s^2$，却只把交换子范数平方乘上 $s$。本文将两个矩阵等距实现在同一个有限维子空间上，在正交补上同时补零。利用经典的 Laguerre 表示，得到可作截断和采样的 Hankel 积分核。固定比例的存在性只依赖一个有限反例和固定变量数的平方和锥的闭性。显式常数则需要控制分离泛函的大小。[Yafaev，离散与连续 Hankel 算子的表示](https://arxiv.org/abs/1607.04988)

## 角部限制的精确提升

固定一个使 Zhu–Nie 角部限制多项式非平方和的深度 $m$。取原矩阵阶数为 $2m$，行列下标从 $0$ 到 $2m-1$。设 $x_r^+$ 和 $x_r^-$ 分别是对角线 $2m-1-r$ 和 $-(2m-1-r)$ 上的系数，其中 $0\le r<m$。两列合计给出 $x$ 的 $2m$ 个坐标，各自在 $r\ge m$ 时延零。定义 $m\times m$ 矩阵

$$
M(a)_{ij}=a_{i+j},\qquad 0\le i,j<m .
$$

将行列共同重排为 $0,1,\ldots,m-1,\ 2m-1,2m-2,\ldots,m$。右上块中的第 $i,j$ 个位置对应对角线 $-(2m-1)+(i+j)$，左下块中的第 $i,j$ 个位置对应对角线 $(2m-1)-(i+j)$。因此角部支撑的矩阵在这一坐标次序下为

$$
A(x)=
\begin{pmatrix}
0&M(x^-)\\
M(x^+)&0
\end{pmatrix}.
$$

对两个矩阵施加同一重排，Böttcher–Wenzel 型的各项都保持原值。

在 $L^2(0,\infty)$ 上取 Laguerre 函数

$$
e_j(t)=e^{-t/2}L_j(t),\qquad
L_j(t)=\sum_{k=0}^j\binom{j}{k}\frac{(-t)^k}{k!}.
$$

这些函数构成标准正交系。由 $L_j(t)=e^t(j!)^{-1}(d/dt)^j(t^je^{-t})$ 作分部积分，得 $i<j$ 时 $`\int_0^\infty e^{-t}L_i(t)L_j(t)\,dt=0`$。当 $i=j$ 时，由首项系数 $(-1)^j/j!$ 可得积分为 $1$。边界项均消失，因为 $t^je^{-t}$ 在零点有 $j$ 阶零点，且在无穷远按指数衰减。

对 $p>0$，$`e_j`$ 的 Laplace 变换为 $(p-1/2)^j/(p+1/2)^{j+1}$。将 $e_i,e_j$ 的变换相乘，得到 $e_{i+j}-e_{i+j+1}$ 的变换，因此

```math
\int_0^s e_i(t)e_j(s-t)\,dt=e_{i+j}(s)-e_{i+j+1}(s).
```

此处只需在 $e^{-s/2}$ 乘以多项式的函数类中使用变换的唯一性。该函数类中，各单项式因子对应的变换线性独立。

对 $a=(a_0,\ldots,a_{m-1})$，定义

```math
c_j=\sum_{r=j}^{m-1}a_r\quad(0\le j\lt m),\qquad
c_j=0\quad(j\ge m),\qquad
h_a(s)=\sum_{j=0}^{m-1}c_j e_j(s).
```

以 $h_a(t+s)$ 为核定义 Hankel 积分算子 $H_a$。核的平方积分等于 $`\int_0^\infty u\,|h_a(u)|^2\,du`$，因此该算子是 Hilbert–Schmidt 算子。它的值域包含于 $`V=\mathop{\mathrm{span}}\nolimits(e_0,\ldots,e_{m-1})`$，在 $V^\perp$ 上恒为零。这可以直接将 $h_a(t+s)$ 写成 $e^{-(t+s)/2}$ 乘以 $t+s$ 的至多 $m-1$ 次多项式，再逐项展开得到。由卷积恒等式，

```math
\langle e_i,H_a e_j\rangle
=\int_0^\infty h_a(u)\bigl(e_{i+j}(u)-e_{i+j+1}(u)\bigr)\,du
=c_{i+j}-c_{i+j+1}=a_{i+j}.
```

所以 $H_a$ 在 $V$ 上的矩阵恰为 $M(a)$。在两个 $L^2(0,\infty)$ 的直和上，将 $A(x)$ 中的 $M(x^-),M(x^+)$ 分别替换为 $H_{x^-},H_{x^+}$，即在 $V\oplus V$ 上得到原来的矩阵，并在正交补上补零。这个识别保留矩阵乘积，原矩阵的 Frobenius 内积也等于提升后的 Hilbert–Schmidt 内积。交换子由同一识别保留。因此，提升后的四次多项式与有限维的非平方和多项式逐项相同。

## 去掉外侧对角线并返回有限阶矩阵

第 $j$ 个单位深度系数的核函数为 $f_j(u)=\sum_{k=0}^j e_k(u)$。对整数 $q\ge2$，将它截为 $g_j(u)=f_j(u)\mathbf 1_{[1/q,q]}(u)$。对区间外的 $u|f_j(u)|^2$ 积分，就得到 Hilbert–Schmidt 误差的平方。当 $q\to\infty$ 时，此误差趋于零。由于核函数个数固定，可同时控制所有误差。对 Hilbert–Schmidt 算子有

```math
\|AB-A'B'\|_{\rm HS}\le
\|A-A'\|_{\rm HS}\|B\|_{\rm HS}
+\|A'\|_{\rm HS}\|B-B'\|_{\rm HS}.
```

因此四次多项式的各个系数均收敛，其中包括交换子产生的系数。

固定 $q$，对任意阶数 $n$，令 $p=\lfloor n/2\rfloor$、$`h=2q/n`$。对原变量 $x$ 定义 $\gamma_x^\pm(u)=\sum_{j=0}^{m-1}x_j^\pm g_j(u)$。构造一个 $n$ 阶 Toeplitz 矩阵，其第 $\pm(n-r)$ 条对角线取值 $h\gamma_x^\pm(rh)$，其中 $1\le r\le p$，其余对角线全为零。对 $y$ 作同一线性代换。系数非零必须满足 $rh\ge1/q$，故

$$
|n-r|\le n-\left\lceil\frac{n}{2q^2}\right\rceil
=\left\lfloor \left(1-\frac{1}{2q^2}\right)n\right\rfloor .
$$

保持最前 $p$ 个坐标的次序，同时将最后 $p$ 个坐标倒序。两个角块是仅有的非零块，在 $0\le i,j<p$ 处的系数为 $h\gamma_x^\pm((i+j+1)h)$。若 $i+j+1>p$，函数的自变量超过 $q$，所以公式在省去的对角线上也给出零。对奇数阶，中间坐标给出两个矩阵共有的一行和一列零。

把第 $i$ 个坐标识别为 $L^2(0,\infty)$ 中的 $h^{-1/2}\mathbf 1_{[ih,(i+1)h)}$。此时，单位系数矩阵对应的积分算子在下标为 $i,l$ 的网格单元上取常值核 $g_j((i+l+1)h)$，在 $[0,ph]^2$ 外取零。矩阵元中的 $h$ 正是两个归一化区间示性函数所给出的内积因子。由于 $ph\to q$，两条跳跃线 $s+t=1/q,q$ 面积为零，这些阶梯核在 $[0,q]^2$ 中几乎处处收敛到 $g_j(s+t)$。各核在该方形上有一致上界，在其外几乎处处为零。由控制收敛定理，沿全部趋于无穷的阶数都有 Hilbert–Schmidt 收敛。

两次取极限都用到下面的闭性。若上述某个四次多项式为平方和，由于最高次实平方无法相消，每个平方中的多项式次数至多为二。它在 $x=0$ 和 $y=0$ 时均消失，因此是双线性式。在 $x=y$ 时它也消失，故为交替双线性式，可写成二阶子式 $z_{ij}=x_i y_j-x_jy_i$（$`i\lt j`$）的线性组合。于是平方和等价于存在 $D\succeq0$ 使多项式等于 $z^{\mathsf T}Dz$。在此表示中，$`x_i^2y_j^2`$ 的系数恰为 $D_{ij,ij}$。若一列平方和的系数逐项收敛，其半正定 Gram 矩阵的对角元均有界。由 $|D_{\alpha\beta}|^2\le D_{\alpha\alpha}D_{\beta\beta}$ 可知所有矩阵元有界，取子列就得到极限的半正定 Gram 矩阵。

该闭锥的补集是开集。先固定一个充分大的有限 $q$，使截断后的多项式仍为非平方和。再让 $n$ 充分大，使采样后的多项式也为非平方和。如果整个带状空间的多项式是平方和，上述线性代换会给这个限制型一个平方和表示，产生矛盾。由此已得固定带宽比例的存在性，对更大带宽同样成立。下文估计用以证明定理开头给出的显式常数。

## 由半径界得到显式常数

若角部深度为 $m\ge2$ 的初始 Böttcher–Wenzel 型不是平方和，可以取下列常数。

```math
q=2^{\,2^{100m^4}},\qquad
a=1-\frac{1}{2q^2},\qquad
n_0=q^{10m}.
```

具体可用 Zhu 与 Nie 命题 D.1 中的 $m=2^{9961474}$。下文证明，对每个整数阶数 $n\ge n_0$，取带宽 $b=\lfloor an\rfloor$ 即可得到非平方和结论。[Zhu 与 Nie，命题 D.1](https://arxiv.org/pdf/2610.08980v3#page=23)

### 对偶证书的大小

记 $w=\binom{2m}{2}$ 为楔坐标数，$`G`$ 为初始问题的自然 Gram 矩阵，并定义 $\mathcal A(D)=z^{\mathsf T}Dz$。半正定锥在 $\mathcal A$ 下的像是闭集，因为每个对角元 $D_{(i,j),(i,j)}$ 都等于单项式 $x_i^2y_j^2$ 的系数。因此，对系数有界的多项式，其所有半正定 Gram 矩阵的矩阵元也有界。初始多项式不是平方和，而 Böttcher–Wenzel 型的任一平方和表示都由交错双线性式组成。用闭凸锥分离定理并作正数倍缩放，可取 $B\succeq0$ 满足

```math
\mathop{\mathrm{tr}}\nolimits(BG)=-1,\qquad
\mathop{\mathrm{tr}}\nolimits(BP)=0\quad\text{对任意 }P\in\ker\mathcal A .
```

选取元素为 $0,\pm1$ 的 Plücker 矩阵作为核的基。对 $i<j<k<l$，相应矩阵表示 $z_{ij}z_{kl}-z_{ik}z_{jl}+z_{il}z_{jk}$ 的两倍。写 $B=LL^{\mathsf T}$，考虑下面多项式的实零点集。由上述分离结论，实零点集非空。

```math
Q(L)=\left(1+\mathop{\mathrm{tr}}\nolimits(LL^{\mathsf T}G)\right)^2
             +\sum_P \mathop{\mathrm{tr}}\nolimits(LL^{\mathsf T}P)^2 .
```

这里的 Plücker 二次式张成次数二的整个关系空间。将子式乘积按四个下标组成的多重集分组，代换后各下标的总次数保持不变。有重复下标时，每组至多一个非零单项式。四个下标互异时，每组包含三个乘积并满足上述关系。在 $(x,y)=(e_i+e_k,e_j+e_l)$ 和 $(e_i+e_j,e_k+e_l)$ 处取值可见前两个乘积相互独立，其中 $e_i$ 表示坐标向量。因此每个四元组恰有一个独立关系。

这个多项式有 $k=w^2\le4m^4$ 个变量，次数为 $d=4$。初始问题的单位对角线矩阵均为整数矩阵，Frobenius 范数至多为 $\sqrt m$。带权楔项是对角矩阵，元素至多为 $2m^2$，而交换子的 Gram 矩阵元绝对值至多为 $4m^2$。因此 $|G_{ij}|\le6m^2$。每个被平方的多项式至多有 $w^3+1$ 项，系数绝对值至多为 $12m^2$，故其系数绝对值之和至多为 $108m^8$。共有至多 $17m^4$ 个此类多项式。所以 $Q$ 的各系数绝对值小于 $2^{18}m^{20}$，二进制位数至多为 $\tau=100m^2$。

Basu 与 Roy 的定理 2 给出一个以原点为球心、与 $Q$ 的实零点集的每个连通分支相交的球。其半径 $R$ 满足下式。 [Basu 与 Roy，最终作者稿定理 2](https://www.math.purdue.edu/~sbasu/jsc_final-06-05-10.pdf#page=4) · [*Journal of Symbolic Computation* 45 (2010), 1270–1279](https://doi.org/10.1016/j.jsc.2010.06.009)

```math
R\le\left[(2DN(2N-1)+1)\,
2^{(2N-1)(\tau'+\mathop{\mathrm{bit}}\nolimits(2N-1)+\mathop{\mathrm{bit}}\nolimits(2DN+1))}\right]^{1/2}.
```

这里 $`\mathop{\mathrm{bit}}\nolimits(j)`$ 表示 $|j|$ 的二进制位数。当次数 $d=4$ 时，各参数为

```math
\begin{aligned}
d'&=\max\{2(d+1),6\}=10,
\\ D&=k(d'-2)+2=8k+2,\qquad N=d'(d'-1)^{k-1}=10\cdot 9^{k-1},
\\ \tau_0&=2\tau+k\mathop{\mathrm{bit}}\nolimits(d+1)+\mathop{\mathrm{bit}}\nolimits(2d')
      =2\tau+3k+5,
\\ \tau_1&=D\bigl(\tau_0+4\mathop{\mathrm{bit}}\nolimits(2D+1)+\mathop{\mathrm{bit}}\nolimits(N)\bigr)
          -2\mathop{\mathrm{bit}}\nolimits(2D+1)-\mathop{\mathrm{bit}}\nolimits(N),
\\ \tau_2&=\tau_1+2(k-1)\mathop{\mathrm{bit}}\nolimits(N)+(2k-1)\mathop{\mathrm{bit}}\nolimits(k),
\\ \tau'&=N\bigl(\tau_2+\mathop{\mathrm{bit}}\nolimits(N)+2\mathop{\mathrm{bit}}\nolimits(2D+1)+1\bigr).
\end{aligned}
```

有 $D\le10k$、$`N<2^{4k}`$、$`\mathop{\mathrm{bit}}\nolimits(k)\le k`$ 和 $`\mathop{\mathrm{bit}}\nolimits(2D+1)\le21k`$。将 $\tau_1,\tau_2$ 代入 $\tau'$ 后，先前减去的两个二进制位数项恰好抵消。再用 $\tau=100m^2$，得到

$$
\begin{aligned}
\frac{\tau'}{N}
&\le 2000km^2+10k(3k+5+84k+4k)+8k^2+2k^2+1\\
&\le 2000km^2+971k^2\le 23536m^8 .
\end{aligned}
$$

由 $2DN+1\le(2D+1)N$ 得 $`\mathop{\mathrm{bit}}\nolimits(2DN+1)\le25k`$。又有 $`\mathop{\mathrm{bit}}\nolimits(2N-1)\le4k+1`$，所以半径界指数中两个额外位数项之和至多为 $30k\le120m^4$。此外，$`2DN(2N-1)+1\le5DN^2`$，所以这个因子的二进制对数的一半至多为 $3+9k/2\le21m^4$。合并得到

```math
\begin{aligned}
\log_2 R
&\le 21m^4+23536N^2m^8+120Nm^4
\\ &\le 23677N^2m^8
 \le 25000\,m^8\,2^{32m^4}\le2^{40m^4}.
\end{aligned}
```

最后一步用到了 $25000<2^{15}$，且 $m\ge2$ 时 $15+8\log_2 m\le8m^4$。在球内选取一个零点 $L$。对应的 $B=LL^{\mathsf T}$ 满足上述迹配对条件，且 $`\sum_{i,j}|B_{ij}|\le w\|B\|_F\le wR^2`$。

### 截断和采样的误差

各单位深度核函数 $f_j$ 的 Laguerre 系数公式给出

$$
|f_j(t)|\le m e^{-t/2}(1+t)^{m-1}.
$$

截去部分的 Hilbert–Schmidt 范数平方等于 $t|f_j(t)|^2$ 在 $t<1/q$ 和 $t>q$ 上的积分。小端用 $1+t\le2$，大端用 $1+t\le2t$ 和 $e^t\ge t^{2m+2}/(2m+2)!$。因此范数平方至多为

$$
\frac{m^2 2^{2m-2}}{2q^2}\bigl(1+(2m+2)!\bigr).
$$

记 $K_m=m2^m(2m+2)!$，则截断误差至多为 $K_m/q$。在 $[0,2q]$ 上，$`|f_j|`$ 和 $|f_j'|$ 分别可用 $V=m(1+2q)^{m-1}$ 和 $J=m^2(1+2q)^{m-1}$ 控制，由 $q\ge\max(m,3)$ 知两者均至多为 $q^{2m}$。记网格宽为 $h=2q/n$。对覆盖区域中位于 $|s+t-1/q|\le h$ 和 $|s+t-q|\le h$ 之外的点，采样核和截断核之差至多为 $Jh$。上述两个条带在 $[0,q]^2$ 中的总面积至多为 $4qh$，核的差在其内至多为 $2V$。奇数阶时，$`[0,q]^2`$ 中未被网格覆盖的面积至多为 $qh$。于是当 $n\ge q^{10m}$ 时，采样误差的平方至多为

$$
q^2J^2h^2+17qV^2h\le 4q^{4-16m}+34q^{2-6m}\le q^{-2}.
$$

在扰动前后，单位系数算子 $A_i$ 的自然 Gram 矩阵元均按下式计算。

$$
G_{ij,kl}=2\bigl(\langle A_i,A_k\rangle\langle A_j,A_l\rangle
-\langle A_i,A_l\rangle\langle A_j,A_k\rangle\bigr)
-\langle[A_i,A_j],[A_k,A_l]\rangle .
$$


每个基算子的总误差至多为 $2K_m/q<1$，故扰动前后的 Hilbert–Schmidt 范数均至多为 $m+1$。若每个算子的 Hilbert–Schmidt 扰动至多为 $\varepsilon$，则相应自然 Gram 的每项改变量至多为 $32(m+1)^3\varepsilon$。具体地，每个算子内积至多变化 $2(m+1)\varepsilon$，每个交换子至多变化 $4(m+1)\varepsilon$。对带权楔项中的两个乘积和交换子的内积分别应用乘积误差界，即得常数 $32$。

记截断并采样后的自然 Gram 为 $G_n$。由此得到

```math
\bigl|\mathop{\mathrm{tr}}\nolimits(B(G_n-G))\bigr|
\le \frac{1024m^6 2^m (2m+2)!\, R^2}{q}<\frac12 .
```

最后一个不等式可将最右边的分式乘以 $2$ 后取二进制对数验证。此时分子对数至多为 $11+7m+9m^2+2\cdot2^{40m^4}$，小于 $\log_2 q=2^{100m^4}$。因此 $`\mathop{\mathrm{tr}}\nolimits(BG_n)<0`$。该迹配对在所有 Plücker 修正上为零，在半正定矩阵上非负，故排除采样后限制多项式的每种平方和 Gram 表示。保留的对角线深度至少为 $\lceil n/(2q^2)\rceil$，这就给出所述带宽界。

## 对实际平方和带宽的推论

记 $b_{\rm SOS}(n)$ 为 $n$ 阶中有多项式平方和表示的最大半带宽。结合五分之四定理，有

$$
\frac45\le\liminf_{n\to\infty}\frac{b_{\rm SOS}(n)}n
\le\limsup_{n\to\infty}\frac{b_{\rm SOS}(n)}n\le a<1 .
$$

其中上界来自 $n\ge n_0$ 时的 $b_{\rm SOS}(n)\le\lfloor an\rfloor-1$。所给 $a$ 取自对偶分离泛函和近似误差的通用上界。最优上界仍待确定。带宽比在其下极限满足特定条件时收敛，证明见[连续带宽定理](toeplitz-sos-bandwidth-limit.zh-CN.md)。[五分之四定理与自然 Gram 临界值](banded-toeplitz-bw.zh-CN.md)

随稿的[精确恒等式核验程序](../code/toeplitz/verify_laguerre_transfer.py)以有理数运算核对小维数的 Laguerre 核恒等式及奇偶阶角块下标。大阶非平方和的起点是 Zhu 与 Nie 的定理，证明无需对原例的巨大 Gram 问题作数值求解。

~~~sh
python code/toeplitz/verify_laguerre_transfer.py
~~~
