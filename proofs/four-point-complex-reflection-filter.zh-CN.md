# 用反转商的虚部排除非全实权重

[English](four-point-complex-reflection-filter.md) · **简体中文** · [全实定理](four-point-totally-real-reflection.zh-CN.md)

设 $`P,B`$ 是首项与常数项均为 $`1`$ 的有限非负多项式，且 $`C=PB`$ 的系数均为 $`0`$ 或 $`1`$。记 $`K=\mathbb Q([x^j]P:j\ge0)`$、$`d=[K:\mathbb Q]`$，并对 $`w=\deg P`$ 记 $`P^*(x)=x^wP(1/x)`$。各嵌入 $`\sigma:K\hookrightarrow\mathbb C`$ 下定义反转商


```math
R_\sigma(x)=\frac{P_\sigma^*(x)}{P_\sigma(x)}.
```


对每个非实嵌入，假设约去公因子后的 $`R_\sigma`$ 在单位圆上无极点。设其在单位圆所在环带的 Laurent 展开为 $`R_\sigma=\sum_{j\in\mathbb Z}r_{\sigma,j}x^j`$，定义


```math
L_\sigma=\sum_{j\in\mathbb Z}|\mathop{\mathrm{Im}}\nolimits r_{\sigma,j}|.
```


**定理。** 若 $`\sum_{\sigma\ \mathrm{非实}} L_\sigma^2\le d`$，则 $`P,B`$ 的全部系数均为 $`0`$ 或 $`1`$。求和计入每对复共轭嵌入的两侧。判据适用于任意因子支撑及任意有限余因子跨度。

## 证明

由于 $`P`$ 首一且整除首一整系数多项式 $`C`$，$`P`$ 的根及系数均为代数整数。由 $`P(0)=1`$ 逐项递推，$`B`$ 的系数在 $`\mathcal O_K`$ 中。令 $`Q=P^*B=\sum_nq_n x^n`$，则 $`q_n\in\mathcal O_K`$。反转保留 $`P(1)`$，并给出 Laurent 多项式恒等式 $`Q(x)Q(1/x)=C(x)C(1/x)`$。取 $`x^0`$ 项及在 $`1`$ 处求值得


```math
\sum_n q_n^2=\sum_n c_n^2=\sum_n c_n=\sum_n q_n,
\qquad
\sum_n\mathop{\mathrm{Tr}}\nolimits_{K/\mathbb Q}(q_n^2-q_n)=0 .
```


若 $`q\in\mathcal O_K\setminus\{0,1\}`$，则 $`q,q-1`$ 的非零范数是整数。对它们各自的共轭模平方作算术几何平均，得


```math
\sum_\sigma|\sigma(q)|^2\ge d,\qquad
\sum_\sigma|\sigma(q-1)|^2\ge d .
```


两式不能同时取等。因为取等会使物理嵌入的实数 $`q`$ 同时满足 $`|q|=|q-1|=1`$。取迹时共轭对的虚部相消，故


```math
\mathop{\mathrm{Tr}}\nolimits_{K/\mathbb Q}(q^2-q)
=\frac{\sum_\sigma|\sigma(q)|^2+\sum_\sigma|\sigma(q-1)|^2-d}{2}
 -2\sum_\sigma(\mathop{\mathrm{Im}}\nolimits\sigma(q))^2
>\frac d2-2\sum_\sigma(\mathop{\mathrm{Im}}\nolimits\sigma(q))^2.
```


对非实嵌入，去掉公因子后的 $`R_\sigma`$ 在单位圆的一整块环邻域内无极点。用内外各一条圆的 Cauchy 估计可知其 Laurent 系数绝对可和。由于 $`P_\sigma(1)\ne0`$，有 $`R_\sigma(1)=1`$，故 Laurent 系数的虚部之和为零。再由 $`Q_\sigma=R_\sigma C`$，


```math
\mathop{\mathrm{Im}}\nolimits\sigma(q_n)=\sum_j(\mathop{\mathrm{Im}}\nolimits r_{\sigma,j})c_{n-j},
\qquad
|\mathop{\mathrm{Im}}\nolimits\sigma(q_n)|\le\frac{L_\sigma}{2}.
```


最后一个界来自二元系数只选取部分项，而全序列正部与负部的绝对和均为 $`L_\sigma/2`$。实嵌入的虚部为零。因此若 $`\sum_{\sigma\ \mathrm{非实}}L_\sigma^2\le d`$，对每个 $`q_n\notin\{0,1\}`$ 都有 $`\mathop{\mathrm{Tr}}\nolimits(q_n^2-q_n)>0`$，与总迹为零矛盾。特别地，若非二元系数有 $`f>0`$ 个，则任何实现都必须满足


```math
\sum_{\sigma,n}(\mathop{\mathrm{Im}}\nolimits\sigma(q_n))^2>\frac{df}{4}.
```


于是 $`Q`$ 也是二元多项式。对 $`PB`$ 与 $`P^*B`$ 而言，第 $`w`$ 次项均已由最高次项乘 $`b_0=1`$ 填满。因此对 $`\mathop{\mathrm{supp}}\nolimits P\cup\mathop{\mathrm{supp}}\nolimits P^*`$ 中的每个正指数 $`j\le w`$，都有 $`b_j=0`$。若 $`P`$ 有分数系数，设第一个为 $`p_j`$。在 $`PB=C`$ 中，低于 $`j`$ 次的递推给出所有 $`b_i`$ 为整数。第 $`j`$ 次因 $`b_j=0`$ 而等于 $`p_j`$ 加上一个整数，矛盾。故 $`P`$ 二元，再按次递推得 $`B`$ 二元。

## 一个非全实三次数域上的四点无限族

任取奇数 $`m\ge5`$、整数 $`M\ge3m`$ 及整数 $`h\ge2M+3`$。令 $`\alpha`$ 为


```math
F_M(y)=y(y+M)^2-1
```


的唯一实根，取


```math
(u,v,w)=(h+1,\,2h+1,\,mh),\qquad
P=1+\alpha x^u+\alpha x^v+x^w .
```


对 $`y\le0`$ 有 $`F_M(y)<0`$，而 $`y(y+M)^2`$ 在正半轴严格递增，并在 $`y=1`$ 时大于 $`1`$，故 $`0<\alpha<1`$。有理根只能是 $`\pm1`$，二者都不是根，故 $`F_M`$ 不可约。其常数项为 $`-1`$，所以 $`\alpha`$ 是代数整数单位，系数域次数为 $`3`$，恰有一对非实嵌入。对任一非实共轭 $`A`$，


```math
|A|^2=\alpha^{-1}=(M+\alpha)^2,\qquad |A|=M+\alpha>M.
```


对三个嵌入，$`1+x^h`$ 都是 $`P_\sigma`$ 与 $`P_\sigma^*`$ 的公因子。设


```math
H(x)=\frac{1+x^{mh}}{1+x^h}=\sum_{j=0}^{m-1}(-x^h)^j.
```


$`H`$ 是次数 $`(m-1)h`$ 的自反多项式，其系数绝对和为 $`m`$。在非实嵌入 $`A`$ 下，约去 $`1+x^h`$ 后的分母 $`H+A x^u`$ 在单位圆上无零点，因为 $`|A|>m`$。令 $`e=(m-1)h-2u`$、$`E(x)=A^{-1}x^{-u}H(x)`$。则


```math
R_\sigma(x)=x^e+(1-x^e)\frac{E(x)}{1+E(x)},
\qquad
L_\sigma\le\frac{2m}{|A|-m}<1 .
```


该界由 $`\|E\|_1=m/|A|<1`$ 和 Laurent 系数的绝对可和几何级数得到。整数幂 $`x^e`$ 的系数都为实数，故仅需对后一项取绝对和上界。两非实嵌入的 $`L_\sigma^2`$ 之和小于 $`2<3=[K:\mathbb Q]`$，因此该族的每个 $`P`$ 都不可实现。

这些支撑本原，因为 $`\gcd(u,v)=\gcd(h+1,2h+1)=1`$。反射后两个内点的最大公因数也为 $`1`$，因为它们相差 $`h`$ 且都同余于 $`-1\bmod h`$。两个方向上最小正内点均大于 $`h`$，而两个正内点同余于 $`1\bmod h`$ 或同余于 $`-1\bmod h`$。若端点 $`mh`$ 有内点的非负整数组合表示，组合中内点总数须是 $`h`$ 的正倍数，同时小于 $`m<h`$，矛盾。因此两个方向都通过端点半群必要条件。两内点均非端点中点，支撑也非对称。另有 $`\gcd(v,w)\le m`$ 与 $`\gcd(w,w-u)\le m`$，因为 $`u,v`$ 各与 $`h`$ 互素。

每个嵌入下，两个内权像相等且非零，所以每项模长严格小于其余三项模长之和。物理多项式对正实 $`x`$ 严格为正。非实嵌入的虚部是 $`(\mathop{\mathrm{Im}}\nolimits A)x^u(1+x^h)`$，在正实 $`x`$ 上不为零。所有嵌入下正序和倒序多项式的非常数项指数至少为 $`h`$，其模长在 $`|x|\le1/2`$ 上的总和至多为


```math
\frac{2M+3}{2^h}\le\frac h{2^h}<1 .
```


所以全部共轭根都在 $`1/2<|x|<2`$ 内。这里 $`P_\sigma`$ 在每个嵌入都含有 $`1+x^h`$ 的有限阶单位根，判据只要求检验约分后的反转商。
