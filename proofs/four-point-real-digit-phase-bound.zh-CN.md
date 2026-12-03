# 实输出差分的相位估计

[English](four-point-real-digit-phase-bound.md) · **简体中文**

设 $`\lambda=Re^{i\theta}`$，$`1\le R\le2`$。取 Baravelli 三项式证明所用的核和傅里叶权重。分子 $`P_R(y)`$ 是只依赖 $`R`$ 的实多项式。将 $`P_R(y)/(1+y+\lambda z)`$ 在二维环面上连续补定义，记为 $`K_\lambda`$；按单项式 $`y^nz^j`$ 记其傅里叶系数为 $`k_\lambda(n,j)`$。Baravelli 的附录 A 证明了以下能量有限且 $`S\le11\pi/10`$。[原文命题 4 及附录 A](https://hexagonmath.org/pdf/2611.00674v2)

```math
\ell_j=|j+1/2|,\qquad
v_{n,j}=\ell_j\bigl(\ell_j^2+16+(2n+j-5)^2\bigr),
```

```math
E_R=\sum_{n,j} v_{n,j}|k_R(n,j)|^2,\qquad
W_j=\sum_n v_{n,j}^{-1},\qquad S=\sum_j W_j.
```

若 $`a`$ 为 $`\mathbb Z^2`$ 上的实阵列且 $`|a_{n,j}|\le1`$，则

```math
\|k_\lambda*a\|_\infty^2
\le \frac{E_R}{2}\left(S+\left|\sum_j W_j e^{2ij\theta}\right|\right).
```

特别地，$`E_R`$ 前的因子至多为

```math
S-\frac{7}{10}(1-|\cos\theta|).
```

对每个非实 $`\lambda`$，该因子都严格小于 $`S`$。二元输出系数的差可以用作这里的实输入，卷积恒等式另一侧的余因子系数则允许为复数。

**证明。** 实参数核满足 $`K_R(\bar y,\bar z)=\overline{K_R(y,z)}`$；连续性使等式延伸至可去奇点。因此 $`k_R(n,j)`$ 全是实数。旋转变量 $`z`$ 得到 $`k_\lambda(n,j)=e^{ij\theta}k_R(n,j)`$。加权柯西–施瓦茨不等式保证系数绝对可和。在任一输出位置选择 $`\phi`$，使卷积和乘以 $`e^{-i\phi}`$ 后的实部等于原来卷积和的模。由于输入实且绝对值至多一，该实部至多为 $`\sum_{n,j}|k_R(n,j)|\,|\cos(j\theta-\phi)|`$。再次使用加权柯西–施瓦茨，其平方至多为 $`E_R\sum_j W_j\cos^2(j\theta-\phi)`$。对 $`\phi`$ 取最大值给出第一式，其中相位加权和的最大值已精确取到。

由 $`\sin^2\phi+\sin^2(\phi+\theta)\ge1-|\cos\theta|`$，相对于 $`S`$ 的扣减至少为 $`\min(W_0,W_{-1})(1-|\cos\theta|)`$。$`j=0,-1`$ 时两组 $`a=2n+j-5`$ 分别遍历奇数和偶数，求和项为 $`8/(65+4a^2)`$。将每组截到 $`|a|\le32`$，两个有限有理数和均大于 $`7/10`$，得到第二式。

例如，若条带论证在恒等式 $`P_R*b^\Delta=k_\lambda*c^\Delta`$ 的某个位置给出左端模的下界 $`L`$，则必有 $`L^2\le E_R(S-\tfrac7{10}(1-|\cos\theta|))`$。使用这条必要条件时，需要相应嵌入下的阵列有界。一般四点的有限非公平分解仍待判定。
