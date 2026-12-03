# M028 三个方向的空间板覆盖

[English](m028-spatial-planks.md) · [数学课题目录](../README.zh-CN.md#m028)

**原题状态：部分已证。** 对恰好三块板、且三个法向线性无关的空间覆盖，相对宽度和是否总至少为 $`1`$，仍待解决。下面证明一个无条件下界，它适用于三维空间中任意有限块板，法向可以重复。

## 定理

设 $`K\subset\mathbb R^3`$ 是有非空内部的紧凸体，闭板 $`P_1,\ldots,P_N`$ 覆盖 $`K`$。设第 $`i`$ 块板的单位法向为 $`u_i`$，两边界平面间的距离为 $`d_i\ge0`$，并记

```math
w_K(u)=\max_{x\in K}\langle u,x\rangle-\min_{x\in K}\langle u,x\rangle,
\qquad p_i=\frac{d_i}{w_K(u_i)},\qquad P=\sum_{i=1}^N p_i .
```

则有

```math
P\ge C_3=\frac{8}{2+\sqrt3+\sqrt{71-12\sqrt3}}
       =0.739485488288204\ldots .
```

Bakaev 与 Yehudayoff 的定理 8在三维给出 $`\sqrt3-1=0.7320508075\ldots`$。下面把他们使用的弦长不等式与 Ball 的中心对称板定理结合起来。两者之间的联系来自极值弦的中点：弦越接近差体的外接球面，其中点就越接近由 John 接触方向确定的一个公共点。[Bakaev–Yehudayoff，引理 5、6 与定理 8](https://arxiv.org/html/2602.20290v2) · [Ball，中心对称板定理](https://arxiv.org/abs/math/9201218)

## 证明

### 极值弦的加权长度

令 $`L=(K-K)/2`$。对含原点为内点的凸体 $`L`$，记 $`h_L(u)=\max_{v\in L}\langle u,v\rangle`$，并记 $`\rho_L(u)=\max\{s\ge0:su\in L\}`$。对于单位向量 $`u`$，由差体定义，$`K`$ 的投影宽度为 $`2h_L(u)`$，$`K`$ 中平行于 $`u`$ 的最长弦长为 $`2\rho_L(u)`$。

可逆线性变换同时作用于凸体和板时，每个 $`p_i`$ 保持不变。因此可将 $`L`$ 的最大体积内接椭球变为欧氏单位球 $`B`$，并用 $`u_i`$ 表示变换后的板单位法向。在此坐标系中，对称 John 定理给出 $`B\subseteq L\subseteq\sqrt3 B`$，且存在单位接触向量 $`n_h`$ 和正数 $`a_h`$ 满足

```math
h_L(n_h)=1,\qquad \sum_h a_h n_h n_h^{\mathsf T}=I,\qquad \sum_h a_h=3 .
```

最后一式是对中间的恒等式取迹。对每个 $`i`$，取 $`L`$ 在 $`u_i`$ 方向的支撑点 $`v_i`$，令 $`r_i=\|v_i\|`$。因为 $`2v_i\in K-K`$，可取 $`m_i`$ 使 $`m_i-v_i,m_i+v_i\in K`$。这两点在 $`u_i`$ 上的投影跨度恰为 $`w_K(u_i)`$。

为了比较投影宽度和最长平行弦长，固定 $`u=u_i`$，取 $`b\in L^\circ`$ 使 $`\langle u,b\rangle=1/\rho_L(u)`$。这里 $`L^\circ`$ 是极体，这样的 $`b`$ 可由边界点 $`\rho_L(u)u`$ 的支撑平面取得。因 $`B\subseteq L`$，有 $`\|b\|\le1`$。又有 $`\langle v_i,b\rangle\le1`$，而 $`2uu^{\mathsf T}-I`$ 是正交变换，故

```math
\frac{2h_L(u)}{\rho_L(u)}
=2\langle u,v_i\rangle\langle u,b\rangle
=\langle v_i,b\rangle+\langle(2uu^{\mathsf T}-I)v_i,b\rangle
\le 1+r_i .
```

弦长不等式断言，被板覆盖的凸体满足 $`\sum_i d_i/(2\rho_L(u_i))\ge1`$。代入上式得

```math
1\le\sum_i p_i\frac{h_L(u_i)}{\rho_L(u_i)}
\le\frac12\sum_i p_i(1+r_i),\qquad
\sum_i p_i r_i\ge2-P .
```

### 在同一中心附近估计弦的中点

令 $`\mu_h`$ 是 $`K`$ 在 $`n_h`$ 上投影区间的中点。该区间的长度为 $`2h_L(n_h)=2`$。由于 $`m_i\pm v_i\in K`$，两个端点的投影都落在 $`[\mu_h-1,\mu_h+1]`$ 内，故

```math
|\langle n_h,m_i\rangle-\mu_h|\le1-|\langle n_h,v_i\rangle|.
```

取 $`c=\sum_h a_h\mu_h n_h`$。John 分解给出

```math
\begin{aligned}
E_i:=\|m_i-c\|
&=\left\|\sum_h a_h(\langle n_h,m_i\rangle-\mu_h)n_h\right\|\\
&\le\sum_h a_h(1-|\langle n_h,v_i\rangle|)\\
&\le\sum_h a_h(1-\langle n_h,v_i\rangle^2)=3-r_i^2 .
\end{aligned}
```

最后一个不等号用到了 $`|\langle n_h,v_i\rangle|\le1`$。对任意 $`x\in K`$ 和单位向量 $`u`$，用同一分解和 Cauchy–Schwarz 不等式可得

```math
|\langle u,x-c\rangle|
\le\left(\sum_h a_h\langle u,n_h\rangle^2\right)^{1/2}
   \left(\sum_h a_h(\langle n_h,x\rangle-\mu_h)^2\right)^{1/2}
\le\sqrt3 .
```

第一因子等于 $`1`$，第二因子中的每个投影偏差至多为 $`1`$。于是 $`K-c\subseteq\sqrt3 B`$。又因 $`B\subseteq L`$，每个方向都满足 $`h_{K-c}(u)+h_{K-c}(-u)=2h_L(u)\ge2`$，故 $`h_{K-c}(u)\ge 2-\sqrt3`$。由支撑函数的包含判据，$`K`$ 含有内球 $`c+RB`$，其中 $`R=2-\sqrt3>0`$。

### 以中心对称子体完成估计

令 $`\alpha_i=R/(R+E_i)`$。若 $`E_i>0`$，则 $`b_i=c-R(m_i-c)/E_i`$ 位于上述内球中。由凸性，

```math
c\pm\alpha_i v_i=\alpha_i(m_i\pm v_i)+(1-\alpha_i)b_i\in K .
```

当 $`E_i=0`$ 时，$`\alpha_i=1`$，这两个点已经在 $`K`$ 中。因此，中心对称凸体 $`C=K\cap(2c-K)`$ 同时包含所有这些弦，且含有内球 $`c+RB`$。第 $`i`$ 条弦在 $`u_i`$ 上的投影跨度为 $`\alpha_i w_K(u_i)`$，故 $`w_C(u_i)\ge\alpha_i w_K(u_i)`$。板覆盖限制到 $`C`$ 后，Ball 定理给出

```math
1\le\sum_i\frac{d_i}{w_C(u_i)}
\le\sum_i\frac{p_i}{\alpha_i}
=P+\frac1R\sum_i p_iE_i
\le P+\frac1R\left(3P-\sum_i p_i r_i^2\right).
```

只须考虑 $`P<1`$。弦长不等式保证 $`P>0`$ 且 $`\sum_i p_i r_i\ge2-P>0`$。对权重 $`p_i/P`$ 用平方函数的凸性，得

```math
\sum_i p_i r_i^2\ge\frac{(\sum_i p_i r_i)^2}{P}
\ge\frac{(2-P)^2}{P}.
```

代入上一个不等式并乘以 $`RW`$，即得

```math
(4-\sqrt3)P^2+(2+\sqrt3)P-4\ge0 .
```

左侧在非负半轴上严格递增，唯一正根即 $`C_3`$。它在 $`P=1`$ 处为正，在 $`P=\sqrt3-1`$ 处为负。故 $`\sqrt3-1<C_3<1`$，定理得证。
