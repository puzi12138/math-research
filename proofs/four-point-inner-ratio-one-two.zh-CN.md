# 前三点等距且第四点遥远时的四点公平性

[English](four-point-inner-ratio-one-two.md) · **简体中文**

**定理。** 设 $`u,w`$ 为正整数，$`w\ge10^9u`$。若独立、有限整数支撑的随机变量 $`X,Y`$ 满足 $`\operatorname{supp}X=\{0,u,2u,w\}`$，且 $`X+Y`$ 在其支撑上均匀，则 $`X,Y`$ 分别在各自支撑上均匀。$`w\bmod u`$ 可取任意余数，$`Y`$ 的点数与跨度均无限制。

将两支撑的最小值平移至零，将两个概率生成多项式各除以自身常数项。最小和只有一种表示，所以归一化乘积 $`C`$ 的系数全是零或一。通过另一因子的常数项可知，每一因子系数均在 $`[0,1]`$ 内。两因子的最高次系数之积为一，故二者均为一。写作

```math
\begin{aligned}
A&=1+a x^u+b x^{2u}+x^w,\\
B&=\sum_n d_nx^n,\\
C&=AB=\sum_n c_nx^n .
\end{aligned}
```

其中 $`a,b\gt 0`$，$`d_0=1`$，$`c_n\in\{0,1\}`$。各序列在支撑外补零。若 $`a=b=1`$，由低到高作除法即知所有 $`d_n`$ 都是整数，故已得到结论。下证其余情形不可能。

## 非负性所迫出的两行系数

记 $`N=\lceil w/u\rceil-1`$。各整数 $`n`$ 处有

```math
\begin{aligned}
c_n={}&d_n+a d_{n-u}\\
 &{}+b d_{n-2u}+d_{n-w}.
\end{aligned}
```

度 $`u`$ 给出 $`d_u=1-a`$。若 $`b=1`$，度 $`2u`$ 给出 $`1\ge1+a(1-a)`$，故 $`a=1`$。以下设 $`0\lt b\lt 1`$。度 $`w`$ 的 $`d_0=1`$ 已填满该位，故 $`d_w=d_{w-u}=d_{w-2u}=0`$。实际对一切 $`j\le0`$ 都有 $`d_{w+ju}=0`$。否则取使其为正的最大 $`j\le-3`$。在 $`w+(j+2)u`$ 处，唯一非零的贡献便是 $`b d_{w+ju}\in(0,1)`$，矛盾。

记 $`e_j=d_{ju}`$。当 $`0\le j\le N`$ 时，$`c_{ju}=e_j+ae_{j-1}+be_{j-2}`$。若 $`e_0,\ldots,e_N`$ 中出现首对相邻零 $`e_{j-1}=e_j=0`$，则 $`j\ge2`$ 且 $`e_{j-2}\gt 0`$，于是 $`c_{ju}=be_{j-2}\in(0,1)`$。因此 $`2\le j\le N`$ 时两个前驱不全为零，$`c_{ju}=1`$。前两位也为一。所以 $`e_0,\ldots,e_N`$ 是 $`1/G(y)`$ 的前 $`N+1`$ 个系数。令 $`\delta=1-a`$、$`h=b-a`$，其分母可写作

```math
\begin{aligned}
G(y)&=(1-y)(1+ay+by^2)\\
    &=1-\delta y+h y^2-by^3 .
\end{aligned}
```

这里 $`e_2=\delta^2-h\ge0`$。从度三起，$`1/G(y)`$ 的每个系数都严格为正。当 $`h\le0,\delta\gt 0`$ 时，几何级数在每个度 $`j`$ 都有正贡献 $`\delta^j`$。当 $`\delta=0`$ 时，正步长为 $`2,3`$，它们生成一切不小于二的整数。当 $`h\gt 0`$ 时，$`\delta\gt 0`$，而且

```math
\begin{aligned}
G(y)(1+\delta y)
 &=1-(\delta^2-h)y^2\\
 &\quad -(b-\delta h)y^3-\delta b y^4 .
\end{aligned}
```

右侧最后两项被减去的系数均为正。分子 $`1+\delta y`$ 乘上所得几何级数便在度 $`3,4,5`$ 取正值。每个不小于六的整数都由 $`3,4`$ 生成，因此其系数也为正。特别地，$`3\le j\le N`$ 时 $`e_j\gt 0`$。这一项对 $`c_{w+ju}`$ 也有贡献，故第二行的这些位置全为一，$`j=0`$ 处同样为一。第二行只剩 $`c_{w+u},c_{w+2u}`$ 两位尚未指定。

## 二次傅里叶乘子的统一界

给定复数 $`\alpha,\beta`$，令 $`p(y)=1+\alpha y+\beta y^2`$，并令

```math
\begin{aligned}
p^\#(y)&=y^2+\overline\alpha y+\overline\beta,\\
Q(y)&=p(y)p^\#(y)-y^2,\\
H(y)&=Q(y)^2,\\
F(y,z)&=p(y)+z .
\end{aligned}
```

在二维环面 $`y=e^{i\theta},z=e^{i\phi}`$ 上取归一化测度。取 $`U\ge1`$，使 $`|p|,|\partial_\theta p|`$ 在单位圆上均不超过 $`U`$。令 $`K=H/F`$，在 $`F=0`$ 时补值零。其傅里叶系数满足

```math
\lVert\widehat K\rVert_1\le600U^5.\qquad\text{(1)}
```

记 $`D=\bigl||p|-1\bigr|`$。单位圆上 $`Q=y^2(|p|^2-1)`$，故 $`|Q|\le2UD`$，$`|\partial_\theta Q|\le6U^2`$，且 $`D\le|F|`$。由此 $`|K|\le2U|Q|`$，补值后的函数连续。

固定 $`\theta`$，按 $`|p|`$ 大于一或小于一分别对 $`1/(p+z)`$ 作几何展开。对 $`j\ge0`$，$`K`$ 关于 $`z`$ 的傅里叶系数为

```math
\begin{gathered}
g_j=Q^2(-1)^j p^{-j-1}\quad (|p|\gt 1),\\
g_{-j-1}=Q^2(-p)^j\quad (|p|\lt 1).
\end{gathered}
```

每个公式均在指定区域外补零。若 $`|p|=1`$，乘子关于 $`z`$ 恒为零。由于 $`Q^2`$ 在区域边界至少二阶消失，补零所得的两个函数关于 $`\theta`$ 均为 $`C^1`$。若 $`|p|\equiv1`$，所求估计直接成立。

置 $`v=\min(|p|,1)/\max(|p|,1)`$ 和 $`n=j+1`$。则 $`v\le1-D/U`$，两个系数的模均至多为 $`4U^2D^2v^j`$。二者的导数各有一项至多为 $`24U^3 Dv^j`$。另一项在 $`g_j`$ 中至多为 $`4U^3(j+1)D^2v^j`$，在 $`g_{-j-1}`$ 中至多为 $`4U^3jD^2v^{j-1}`$，后者在 $`j=0`$ 时为零。对 $`\ell=1,2`$ 和整数 $`m\ge0`$，$`D^\ell(1-D/U)^m`$ 在 $`[0,U]`$ 上的最大值至多为 $`(U\ell/(m+\ell))^\ell`$。代入即得

```math
\begin{aligned}
\lVert g\rVert_\infty&\le16U^4/n^2,\\
\lVert g'\rVert_\infty&\le(24U^4+16U^5)/n\\
                      &\le40U^5/n .
\end{aligned}
```

为估计关于 $`\theta`$ 的傅里叶系数，记

```math
\begin{aligned}
A_n&=\sum_{\ell\in\mathbb Z}\frac1{n^2+\ell^2},\\
B_n&=n^2\lVert g\rVert_2^2+\lVert g'\rVert_2^2 .
\end{aligned}
```

用积分估计正项递减和，得 $`A_n\le n^{-2}+\pi/n\le5/n`$。再由柯西–施瓦茨不等式和帕塞瓦尔恒等式得

```math
\begin{aligned}
\sum_{\ell\in\mathbb Z}|\widehat g(\ell)|
 &\le\sqrt{A_n B_n}\\
 &\le100U^5 n^{-3/2}.
\end{aligned}
```

每个 $`n`$ 有两列，且 $`\sum_{n\ge1}n^{-3/2}\le3`$，故得到 (1)。若 $`\mathbb Z^2`$ 上的有界阵列 $`V,R`$ 满足 $`F*V=R`$ 和 $`\lVert R\rVert_\infty\le1`$，则 $`\lVert H*V\rVert_\infty\le600U^5`$。事实上，环面上的恒等式 $`KF=H`$ 给出 $`\widehat K*F=H`$，而 $`\widehat K`$ 绝对可和、$`F`$ 有限支撑，故对有界 $`V`$ 可交换卷积次序。

## 在模大于一的共轭下估计行长度

首一多项式 $`A`$ 整除首一整系数多项式 $`C`$，故其根及系数 $`a,b`$ 均为代数整数。由 $`0\lt b\lt 1`$ 及非零的整数范数，存在模大于一的 $`b`$ 的共轭。将相应嵌入延拓到 $`\mathbb Q(a,b)`$，记 $`\alpha=\sigma(a),\ \beta=\sigma(b)`$。由低次除法 $`d_n\in\mathbb Z[a,b]`$。对 $`V_{i,j}=\sigma(d_{iw+ju})`$、$`R_{i,j}=c_{iw+ju}`$ 用 (1)。这些阵列的值取自有限系数序列，故都有界。无论不同格点是否对应同一整数，逐格都有 $`F*V=R`$。

$`V`$ 的第 $`i=0,1`$ 行在 $`j\lt 0`$ 处均为零。令 $`V_i(y)=\sum_{j\ge0} V_{i,j}y^j`$，并令

```math
\begin{aligned}
r_j&=c_{w+ju}-1\quad(j=1,2),\\
S(y)&=r_1 y+r_2 y^2,\\
J(y)&=1+(1-y)S(y).
\end{aligned}
```

上述两行已确定的部分给出模 $`y^{N+1}`$ 的恒等式

```math
\begin{aligned}
V_0&\equiv\frac1{(1-y)p},\\
V_1&\equiv\frac{pJ-1}{(1-y)p^2}.
\end{aligned}
```

第二式来自 $`pV_1+V_0\equiv J/(1-y)`$。由于 $`H`$ 只沿行方向卷积，$`H V_0,H V_1`$ 的各项系数都受 (1) 控制。

写 $`p(y)=(1-\lambda_1 y)(1-\lambda_2 y)`$，记 $`L=\max(|\lambda_1|,|\lambda_2|)`$。因 $`|\lambda_1\lambda_2|=|\beta|\gt 1`$，故 $`L\gt 1`$。选取 $`p`$ 的根 $`\rho`$ 使 $`|\rho|=1/L`$。有 $`|\alpha|\le2L`$，$`|\beta|\le L^2`$，所以在 (1) 中取 $`U=4L^2`$，得到两行经卷积后的系数模均至多为 $`614400 L^{10}`$。取 $`H V_0`$ 至度 $`1000`$ 的截断为 $`T_0`$。假设保证 $`N\ge1000`$。由 $`\deg H\le8`$ 和第一行恒等式得

```math
\begin{gathered}
(1-y)p T_0-H=y^{1001}J_0(y),\\
\deg J_0\le2 .
\end{gathered}
```

$`(1-y)p`$ 的系数绝对值和至多为 $`8L^2`$，故 $`J_0`$ 各系数模至多为 $`8L^2\cdot614400 L^{10}`$。在 $`\rho`$ 处 $`Q(\rho)=-\rho^2`$，$`H(\rho)=\rho^4`$，故

```math
\begin{aligned}
L^{997}&=|J_0(\rho)|\\
       &\le14745600 L^{12},\\
L^{985}&\le14745600 .
\end{aligned}
```

由 $`(11/10)^{10}\gt 2`$ 和 $`2^{24}\gt 14745600`$ 得 $`L\lt 11/10`$。于是 $`|\alpha|\lt 2.2`$，$`|\beta|\lt 1.21`$，$`p`$ 的系数绝对值和及 $`|\partial_\theta p|`$ 的上界都小于五。由 (1) 得到两行经卷积后的统一界 $`M=600\cdot5^5=1875000`$。

设 $`T_1`$ 为 $`H V_1`$ 至度 $`N`$ 的截断，记 $`W=H(pJ-1)`$。第二行给出

```math
\begin{gathered}
(1-y)p^2 T_1=W+y^{N+1}J_1(y),\\
\deg J_1\le4 .
\end{gathered}
```

因 $`\deg W\le13`$，超过度 $`N`$ 的系数只来自左侧。$`(1-y)p^2`$ 的系数绝对值和至多为 $`50`$，故 $`J_1`$ 的各系数模至多为 $`50M`$，结合 $`1+2+3+4=10`$ 得 $`|J_1'(\rho)|\le500M=937500000`$。左侧在 $`\rho`$ 处本身及一阶导数均为零，分别代入得

```math
\begin{gathered}
\rho^{N+1}J_1(\rho)=H(\rho),\\
\frac{N+1}{\rho}
=-\frac{W'(\rho)}{H(\rho)}
 -\frac{J_1'(\rho)}{J_1(\rho)} .
\end{gathered}
```

特别地，$`|J_1(\rho)|=|\rho|^{3-N}\ge1`$。在 $`|y|\le1`$ 上 $`|p^\#(y)|,|p'(y)|\le5`$，又有 $`Q'(\rho)=p'(\rho)p^\#(\rho)-2\rho`$，故 $`|Q'(\rho)|\le27`$。又由 $`|Q(\rho)|=|\rho|^2\gt (10/11)^2\gt 1/2`$ 得 $`|H'(\rho)/H(\rho)|\le108`$。同时 $`|J(\rho)|\le5`$。求导得

```math
\begin{aligned}
\frac{W'(\rho)}{H(\rho)}
 &=-\frac{H'(\rho)}{H(\rho)}\\
 &\quad+p'(\rho)J(\rho).
\end{aligned}
```

由此可得 $`|W'(\rho)/H(\rho)|\le133`$。因此

```math
\begin{aligned}
\lceil w/u\rceil&=N+1\\
 &\le (N+1)/|\rho|\\
 &\le937500133\lt10^9 .
\end{aligned}
```

这与 $`w\ge10^9u`$ 矛盾，定理得证。

二维系数阵列和傅里叶卷积界的思路也见三项因子预印本。这里的两行递推、二次乘子及截断求导给出上述四项因子的显式阈值。[*The unfair 0–1 polynomial conjecture for trinomial factors*](https://hexagonmath.org/pdf/2611.00674v2)

[与权重无关的主定理](four-point-inner-ratio.zh-CN.md)
