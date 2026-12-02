# 两种同余核格的直接基构造

[English](cap-lattice-bases.md) · **简体中文** · [四维格盒帽集的容量](affine-caps.zh-CN.md) · [目录](../../README.zh-CN.md)

给定素数 $`p`$ 和满射 $`T:\mathbb F_p^4\to\mathbb F_p^3`$，其三个同余式的整数解构成格

```math
\Lambda(T)=\{x\in\mathbb Z^4:T(x\bmod p)=0\}.
```

它在 $`\mathbb Z^4`$ 中的指数为 $`p^3`$。四维格盒帽集的两种构造用到这个格的两种形状。基向量接近坐标轴时，每个陪集都能放下同一个小格盒帽集。取体心格时，短的非零核向量只沿八个近似对角方向分布。下面在格盒原有的坐标系中直接构造这两组基。

**命题。** 记 $`U`$ 为以 $`\Lambda(T)`$ 的一组整数基为列的矩阵，$`e_i`$ 为 $`\mathbb R^4`$ 的标准基向量。

1. 对每个充分大的素数 $`p`$，可选择 $`T,U`$，使 $`p\to\infty`$ 时 $`p^{-3/4}U\to I_4`$。
2. 固定 $`1<s<2`$。对任意 $`K\to\infty`$ 及满足 $`p\sim(s^4/2)^{1/3}K^{4/3}`$ 的素数列，均可选择 $`T,U`$，使得对 $`\mathbf 1=(1,1,1,1)^{\mathsf T}`$ 有

```math
K^{-1}U\longrightarrow
\big[\, (s/2)\mathbf 1,\ s e_2,\ s e_3,\ s e_4\,\big].
```

右边四列生成体心格 $`s(\mathbb Z^4+\mathbb Z\mathbf 1/2)`$，其基本域体积为 $`s^4/2`$。由素数定理，对每个充分大的整数 $`K`$ 都可取到所需大小的素数。一般有向幺模格的逼近可由 Hecke 点等分布得到。[Einsiedler、Mozes、Shah 与 Shapira，定理 5.3](https://arxiv.org/pdf/1305.2678#page=23)

## 1. 把非零剩余表示成两个小整数的乘积

对每个充分大的素数 $`q`$ 及任意 $`R\in\mathbb F_q^\times`$，都存在整数 $`1\le h,t\le q^{9/10}`$，使 $`ht\equiv R\pmod q`$。

令 $`C=\{(x,y)\in\mathbb F_q^2:xy=R\}`$，则 $`|C|=q-1`$。记 $`r(v)=|C\cap(v+C)|`$。若 $`v\ne0`$，两个曲线方程相减给出一个非平凡的仿射线性方程。因 $`R\ne0`$，把任一直线代入曲线方程，至多有两个交点，所以 $`r(v)\le2`$。由 $`r(0)=q-1`$ 及 $`\sum_v r(v)=(q-1)^2`$ 得 $`\sum_v r(v)^2\le3(q-1)^2`$。

设 $`e_q(u)=\exp(2\pi i u/q)`$、$`A(\xi)=\sum_{z\in C}e_q(\xi\cdot z)`$。由特征标正交性，

```math
\sum_{\xi\in\mathbb F_q^2}|A(\xi)|^4
=q^2\sum_v r(v)^2\le3q^2(q-1)^2.
```

各变换 $`(x,y)\mapsto(ax,a^{-1}y)`$（$`a\in\mathbb F_q^\times`$）均保持 $`C`$。每个非零频率所在的轨道有 $`q-1`$ 个元素，轨道上的傅里叶系数相同。因此所有 $`\xi\ne0`$ 都有 $`|A(\xi)|\ll q^{3/4}`$，常数与 $`R`$ 无关。

取 $`m=\lfloor q^{9/10}/2\rfloor`$、$`I=\{0,\ldots,m-1\}`$，定义非负权函数

```math
W(x)=\frac{1}{m}\#\{(i,j)\in I^2:x=m+i-j\bmod q\}.
```

其支集在 $`[1,2m-1]`$ 内，归一化傅里叶系数为

```math
\widehat W(\xi)=\frac{e_q(-m\xi)}{qm}
\left|\sum_{i\in I}e_q(-i\xi)\right|^2 .
```

故 $`\widehat W(0)=m/q`$，且由正交性有 $`\sum_\xi|\widehat W(\xi)|=1`$。将两个权函数展开，并使用 $`A`$ 的非零频率估计，得到

```math
\sum_{(x,y)\in C}W(x)W(y)
=(q-1)(m/q)^2+O(q^{3/4}).
```

主项的量级为 $`q^{4/5}`$，所以对所有充分大的 $`q`$，左边为正。任一有正贡献的点都给出所需的两个因子。

## 2. 三个同余式的整数核基

选三个相异的素数 $`q_1,q_2,q_3<p`$，记 $`P=q_1q_2q_3`$。选取整数 $`0<c_i<q_i`$、$`t_i>0`$ 满足

```math
c_it_i\equiv -p(P/q_i)^{-1}\pmod {q_i}.
```

三个素数相异，故各个逆元存在。在整数上定义 $`\widetilde T_i(x)=q_i x_{i+1}-c_i x_1`$（$`1\le i\le3`$），将三式模 $`p`$ 化简得到 $`T`$。其后三列在 $`\mathbb F_p`$ 上构成可逆对角矩阵，所以 $`T`$ 是满射。

取四个列向量 $`v_0,v_1,v_2,v_3`$。令 $`(v_0)_1=P`$、$`(v_0)_{i+1}=c_iP/q_i`$。对 $`1\le j\le3`$，取 $`n_j=(P/q_j)t_j`$，令 $`v_j`$ 的首坐标为 $`n_j`$，其余坐标为

```math
(v_j)_{i+1}=\frac{c_i n_j+p\,\delta_{ij}}{q_i}
\qquad(1\le i\le3).
```

其中，当 $`i=j`$ 时 $`\delta_{ij}=1`$，其余情形取零。若 $`i=j`$，同余式保证分子被 $`q_i`$ 整除。若 $`i\ne j`$，则 $`q_i\mid n_j`$。所以四个向量均为整向量，且 $`\widetilde T(v_0)=0`$，$`\widetilde T(v_j)`$ 等于 $`\mathbb Z^3`$ 的第 $`j`$ 个标准基向量乘以 $`p`$。

若 $`x\in\mathbb Z^4`$ 满足 $`\widetilde T(x)=0`$，因各 $`q_i`$ 与 $`c_i`$ 互素，每个 $`q_i`$ 都必须整除 $`x_1`$。故 $`P\mid x_1`$，其余坐标随之确定，得 $`x=(x_1/P)v_0`$。再对任意 $`x\in\Lambda(T)`$，写 $`\widetilde T(x)=pa`$，其中 $`a\in\mathbb Z^3`$，则 $`x-\sum_j a_jv_j`$ 就是 $`v_0`$ 的一个整倍数。因此四列生成整个核格。由它们在 $`\widetilde T`$ 下的像以及 $`v_0`$ 的首坐标非零，还可知四列线性无关。

## 3. 两组参数的选择

**坐标格。** 取 $`q_i\sim p^{1/4}`$，例如可取 $`p^{1/4}`$ 之后的前三个素数，素数定理保证三者都满足所需的渐近式。将第 1 节用于 $`R=-p(P/q_i)^{-1}\bmod q_i`$，得到 $`c_i,t_i\le q_i^{9/10}`$。于是 $`P\sim p^{3/4}`$、$`n_j/P=t_j/q_j=o(1)`$、$`c_i/q_i=o(1)`$，从而 $`v_0/p^{3/4}\to e_1`$。对 $`v_j`$，仅第 $`j+1`$ 个坐标出现 $`p/q_j\sim p^{3/4}`$ 一项，其余含 $`n_j`$ 的项都是 $`o(p^{3/4})`$。故 $`v_j/p^{3/4}\to e_{j+1}`$。

**体心格。** 固定命题第二项中的 $`s`$，沿其中的 $`K,p`$ 取三个相异素数 $`q_i\sim p/(sK)`$，这同样可由素数定理做到。令 $`c_i=q_i-h_i`$，将第 1 节用于

```math
h_it_i\equiv p(P/q_i)^{-1}\pmod {q_i}.
```

这给出 $`h_i,t_i=o(q_i)`$，并使 $`c_i`$ 满足所需的同余式。此时 $`c_i/q_i\to1`$，且

```math
P\sim\frac{p^3}{s^3K^3}\sim\frac{sK}{2},\qquad
\frac{p}{q_i}\sim sK,\qquad n_j=o(K).
```

代入 $`v_0`$ 的公式得 $`v_0/K\to(s/2)\mathbf 1`$。对 $`j=1,2,3`$，同样代入得 $`v_j/K\to s e_{j+1}`$。这就证明了相对于格盒固定坐标轴的基矩阵收敛。
