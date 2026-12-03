# 四点均匀卷积的两类跨度界与全支撑误差界

[English](four-point-weight-and-span.md) · **简体中文**

设 $`0\lt u\lt v\lt w`$、$`0\lt s,t\le1`$，研究常数项为一的有限非负多项式 $`B`$ 能否使

```math
(1+s x^u+t x^v+x^w)B=C
```

的每个系数都为零或一。一般四点问题问这种精确分解是否必使两个因子各自二元，亦即两枚骰子分别在各自的支撑上均匀。

## 固定两个内点的步长比

固定互素正整数 $`p\lt q`$，令 $`u=pd,\ v=qd`$。存在可计算的 $`K_5(p,q)`$，使得当 $`\lfloor w/d\rfloor\ge K_5(p,q)`$ 且 $`[\mathbb Q(s,t):\mathbb Q]\le5`$ 时，输出二元必使两个因子各自二元。此前在 $`t\lt 1`$ 时已有[不限制次数的定理](four-point-inner-ratio.zh-CN.md)。新证明覆盖 $`t=1`$：严格模界留下的 19 个五次多项式，在全部 171 个局部情形中均违反第三行不等式，两套精确算法分别复核。阈值依赖 $`p:q`$。[五次定理与精确证书](four-point-unit-end-degree-five.zh-CN.md)

$`t=1`$ 且 $`q\gt 3\lfloor p/2\rfloor`$ 时，相同结论覆盖至七次。对任意次数，还有两个闭扇区不可能包含可容许单侧输出的权重共轭，排除了通过此前模界的一族无界次权重。在单个比例 $`(2,3)`$，分数权 $`s`$ 的有限实现必有 $`\lfloor w/d\rfloor\lt 88`$，无需限制次数。[共轭扇区定理](four-point-unit-end-sector.zh-CN.md) · [比例 2:3 的直接证明](four-point-unit-two-three-cutoff.zh-CN.md)

## 两个步长之比也变化时

若 $`0\lt s\lt 1`$ 且末端指数可写成 $`w=iv+ju`$，其中 $`i,j\ge1`$、$`ju\lt v`$，则精确分解必须满足

```math
(1-s)j\lt 8i,\qquad tj\lt 192i .
```

因此，沿 $`j/i\to\infty`$ 的这类表示，即使允许两权随支撑改变，也只能趋向 $`(1,0)`$。当 $`s\le1/2`$ 时，$`j\ge\lceil7i/2\rceil`$ 已足以排除。完整证明还允许从 $`b_a=1`$ 处平移起点，并在 $`t\gt 1-s+s^2`$ 时放宽宽度条件。它只需原实嵌入下的系数非负。[等差列递推证明](four-point-weighted-semigroup-strip.zh-CN.md)

有两个直接推论。其一，若 $`s=t\lt 1`$，两式相加即得 $`j/i\lt 200`$。其二，若 $`ju\lt v`$ 且 $`j\ge2`$，记 $`s,t`$ **各自**的代数次数为 $`m,n`$。由 $`v\gt 2u`$ 及径向多边形不等式，每个嵌入都满足 $`|\sigma(s)|\lt 6,\ |\sigma(t)|\lt 8`$，单一权重域的嵌入均可延拓到共同权重域。对非零代数整数 $`1-s`$ 与 $`t`$ 分别取绝对范数，得到 $`1-s\ge7^{1-m}`$、$`t\ge8^{1-n}`$。故 $`j/i\lt \min\{8\cdot7^{m-1},192\cdot8^{n-1}\}`$。在 $`j/i\to\infty`$ 时，两权各自的次数都必须趋向无穷。此结论要求第一内权为分数，允许 $`t=1`$。[径向估计证明](four-point-inner-ratio-estimates.zh-CN.md)

上文的常数六和八可由径向估计中的投影长度 $`L_e`$ 直接推出。令 $`A=|\sigma(s)|`$、$`T=|\sigma(t)|`$，则 $`T\lt A+2`$。若 $`A\ge6`$，取 $`y=A/2`$ 并在投影证明中取 $`r^{u/2}=1/y`$。投影三角不等式给出

```math
A\sqrt{1-\lambda/y^2}-y\sqrt{1-\lambda} \lt (T+1)y^{-(v-u)/u},
\qquad 0\le\lambda\le1 .
```

左边至少为 $`A-y`$，因为 $`A\le y^3`$ 使其关于 $`\lambda`$ 的导数非负。又因 $`v-u\ge u`$，必有 $`A^2/4\lt T+1\lt A+3`$，与 $`A\ge6`$ 矛盾。故 $`A\lt6`$ 且 $`T\lt8`$。

## 不限制支撑指数的正误差

对矩形 $`2/3\le s\le7/10,\ 8/9\le t\le1`$ 中的任意权对，每个归一非负余因子与每个二元目标，都有某个 $`0\le n\le2u+v`$ 的系数误差至少为 $`89/8100`$。这对所有 $`0\lt u\lt v\lt w`$ 同时成立，正向估计只要求 $`b_0=1`$。两内权相等时，正反五行和端点行却可以同时满足，而窗口外一个系数恰为 $`s(1-s)`$。判断精确实现仍须使用其他行。[正误差原证](four-point-weight-window.zh-CN.md) · [两个窗口的准确范围](four-point-weight-window-limits.zh-CN.md)

任意四点支撑的公平性仍开放。
