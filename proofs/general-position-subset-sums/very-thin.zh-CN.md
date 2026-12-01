# 很薄固定大小层

[English](very-thin.md) · **简体中文** · [固定大小层证明](sparse-layer.zh-CN.md) · [六次根至平方根层](sixth-root-layer.zh-CN.md)

设 $`P\subset\mathbb R^2`$ 是一个 $`n`$ 点集，任三点不共线。记

```math
\Sigma_h(P)=\left\{\sum_{p\in I}p:I\subseteq P,\ |I|=h\right\},
\qquad M(n,h)=\min_P|\Sigma_h(P)|,
```

必要时将 $`h`$ 换成 $`\min(h,n-h)`$。本文记录主固定大小层证明的三次匹配范围之外的两项估计。两项估计不匹配的区间，其精确阶仍未确定。

## 1. 每个固定 $`h\ge2`$ 的超线性下界

先整理加法输入。有限 cap 集 $`B`$ 所生成的加法群是有限生成无挠阿贝尔群，因而同构于某个 $`\mathbb Z^r`$。取一个同构 $`\psi`$。对 $`u,v,u',v'\in\psi(B)`$ 且 $`u+v\ne u'+v'`$ 的有限多个非零向量

```math
u+v-u'-v'
```

取一个整数线性泛函 $`\ell:\mathbb Z^r\to\mathbb Z`$，使它不在这些向量上取零值。这样的泛函存在，因为有限个真整数超平面的并不能覆盖 $`\mathbb Z^r`$。于是 $`\phi=\ell\circ\psi`$ 把 $`B`$ 映到 $`\mathbb Z`$ 中，并且是二阶 Freiman 同构。它保持普通二项和集与互异二项和集的基数，也保持非平凡三项等差关系。

cap 集没有非平凡三项等差数列，所以 $`A=\phi(B)`$ 也没有。令 $`r_3(m)`$ 表示 $`\{1,\ldots,m\}`$ 中不含非平凡三项等差数列的集合的最大基数。Ruzsa 的和集定理给出，对任意 $`m`$ 元无三项等差整数集，

```math
|A+A|,|A-A|\gg m\left(\frac{m}{r_3(m)}\right)^{1/4}.
```

Raghavan 定理 1.4 给出

```math
r_3(m)\le m\exp\!\left(-c\left(\frac{\log m}{\log\log m}\right)^{1/6}\right)
```

对充分大的 $`m`$ 成立。cap 集的 $`m`$ 个对角二倍值与互异点对和不相交，因此

```math
|\Sigma_2(B)|=|A+A|-m
\gg m\exp\!\left(c'\left(\frac{\log m}{\log\log m}\right)^{1/6}\right).
```

**(1)**

增大 $`m`$ 的阈值后，式 (1) 中的常数可以取绝对常数。和集输入见 [Schoen 引述的 Ruzsa 定理 1](https://link.springer.com/article/10.1007/s11139-025-01157-9#Sec1)，无三项等差估计见 [Raghavan 定理 1.4](https://arxiv.org/html/2603.27045v3#S1)。

现在把式 (1) 传递到任意固定大小层。取在线性泛函 $`\lambda`$ 下取值互异的点，并令

```math
s=\min\{h-2,\lfloor n/4\rfloor\}.
```

取最左的 $`s`$ 个点和最右的 $`s`$ 个点配对。当 $`h-2-s>0`$ 时，从中间点中固定这么多个点，令 $`B`$ 为其余中间点。于是

```math
|B|=n-h+2-s\ge n/4.
```

对 $`0\le k\le s`$，令 $`G_k`$ 为固定中间点的和、前 $`k`$ 对的右端点之和以及其余各对左端点之和。每个集合

```math
G_k+\Sigma_2(B)
```

都包含在 $`\Sigma_h(P)`$ 中。每次把一对左端点换成右端点时，$`\lambda`$ 值的增量严格大于 $`B`$ 的 $`\lambda`$ 直径。因此取 $`k=0,2,4,\ldots`$ 时，这些平移副本两两不交，因为 $`\Sigma_2(B)`$ 的 $`\lambda`$ 宽度至多为 $`B`$ 直径的两倍。于是

```math
|\Sigma_h(P)|\ge\bigl(\lfloor s/2\rfloor+1\bigr)|\Sigma_2(B)|.
```

**(2)**

当 $`2\le h\le n/4`$ 时 $`s=h-2`$，故得到精确比较式

```math
M(n,h)\ge\left\lfloor\frac h2\right\rfloor M(n-2h+4,2).
```

**(3)**

结合式 (1) 和式 (2)，对充分大的 $`n`$ 及 $`2\le h\le n/2`$，有

```math
M(n,h)\gg hn\exp\!\left(c'\left(\frac{\log n}{\log\log n}\right)^{1/6}\right).
```

**(4)**

特别地，对每个固定 $`h\ge2`$，有 $`M(n,h)/n\to\infty`$。这只是超线性下界，并未给出固定 $`h`$ 的完整渐近公式。

## 2. 球层构造给出的上界

对 $`2\le h\le n/2`$，置

```math
U=\log(2n),\qquad V=\log(2h),\qquad
k=\left\lceil\sqrt{U/V}\right\rceil,\qquad d=k+2,\qquad
q=\left\lceil(dn)^{1/k}\right\rceil.
```

考虑整数盒 $`\{0,\ldots,q-1\}^d`$。平方范数至多取 $`dq^2`$ 个值，因此某个球层至少含有

```math
\frac{q^{d-2}}d\ge n
```

个格点。直线与欧氏球面至多交两个点，所以该球层没有三点共线。保留其中任意 $`n`$ 点。

存在一个线性投影 $`\pi:\mathbb R^d\to\mathbb R^2`$，使投影点仍然任三不共线。对有限多个点三元组，投影后三点有向面积为零分别是投影矩阵元素的非零多项式，有限个零集不能覆盖整个投影空间。投影后的 $`h`$ 点和值至多有

```math
(hq)^d
```

种坐标可能。由于 $`q\le2(dn)^{1/k}`$，有

```math
\log\frac{(hq)^d}{n}
\le (k+2)V+\frac{2\log n}{k}+\left(1+\frac2k\right)\log d
\ll\sqrt{UV}.
```

这里使用了 $`\sqrt{U/V}\le k\le2\sqrt{U/V}`$、$`1<V\le U`$，而 $`\log d`$ 项可吸收到 $`\sqrt{UV}`$ 中。因此

```math
M(n,h)\le n\exp\!\left(C\sqrt{\log(2n)\log(2h)}\right).
```

**(5)**

这是 [Pach 定理 2](https://cims.nyu.edu/~pach/publications/midpoint.pdf#page=2) 中球层构造的参数化写法，显式保留了 $`h`$ 的依赖。

固定 $`h-1`$ 个点并改变最后一个点，得到初等下界 $`M(n,h)\ge n-h+1`$。因此当 $`h=n^{o(1)}`$ 时，式 (5) 给出

```math
M(n,h)=n^{1+o(1)}.
```

这只确定 $`n`$ 的主指数。$`h=1`$ 时 $`M(n,1)=n`$ 精确成立。对每个固定 $`h\ge2`$，式 (4) 说明其与 $`n`$ 的比值发散，而式 (5) 仍只给出 $`1+o(1)`$ 的指数。很薄范围 $`2\le h=o(n^{1/6})`$ 的完整阶仍未解决。
