# 在任意树的每个顶点接一条等长路径

[English](weighted-tree-colorings-pendant-paths.md) · **简体中文** · [本批定理与证明](weighted-tree-colorings-diameter.zh-CN.md) · [课题导读](weighted-tree-colorings.zh-CN.md)

取 $`q\ge3`$ 种颜色及正实色权 $`w_i`$，允许不同颜色的权重相同。记 $`P_n`$ 为 $`n`$ 点路径，$`Z_T(w)`$ 为树 $`T`$ 所有合法染色的顶点权重乘积之和。给定一棵 $`m`$ 点树 $`H`$，在它的每个顶点接一条新的 $`a\ge1`$ 边路径，将所得 $`m(a+1)`$ 点树记为 $`H_a`$。

**定理。** 当 $`a=1`$ 或 $`a=3`$ 时，对任意树 $`H`$ 及任意上述色权，均有

```math
 Z_{H_a}(w)\ge Z_{P_{m(a+1)}}(w).
```

色权不全相等时，$`H_a`$ 为非路径即严格。若 $`H=P_m`$，则任意整数 $`a\ge1`$ 均有相同结论。

设 $`A_{ij}=w_j\mathbf1_{i\ne j}`$，$`M_b=A^b\mathbf1`$，$`v_i=w_iM_a(i)`$。先对外接路径内部的颜色求和，得到 $`Z_{H_a}(w)=Z_H(v)`$。向量 $`v`$ 与 $`w`$ 有相同的大小次序，包括严格关系和相等关系。事实上，对 $`w_i\gt w_j`$，有

```math
 (Af)_j-(Af)_i=w_if_i-w_jf_j,\qquad
 w_i(Af)_i-w_j(Af)_j=(w_i-w_j)\sum_{k\ne i,j}w_kf_k+w_iw_j(f_j-f_i).
```

从 $`M_0=\mathbf1`$ 归纳，$`b\ge1`$ 时 $`M_b`$ 在不同色权间严格反序，$`b\ge0`$ 时 $`w_i M_b(i)`$ 严格同序。

## 在路径的每个顶点接一条路径

把 $`P_{m(a+1)}`$ 从一端到另一端分成 $`m`$ 个连续块，每块有 $`a+1`$ 个顶点。依序对 $`j=1,\ldots,m-1`$，把从第 $`j`$ 块末点通往下一块首点的边移到第 $`j`$ 块首点，保持下一块一端不动。每次移动后仍为树，所有块完整保留，最后得到 $`(P_m)_a`$。

第 $`j`$ 次移动时，在该块两端，前方条件消息为 $`F=A(v)^{j-1}\mathbf1`$，后方为 $`G=A^{(a+1)(m-j)}\mathbf1`$，其中 $`A(v)_{ik}=v_k\mathbf1_{i\ne k}`$。前方的每个块都已能对其外臂求和，后方仍是一条普通路径且包含通往下一块的边。令 $`K_{ik}=w_i(A^a)_{ik}=K_{ki}`$。移动前，按该块两端的颜色求和得到 $`\sum_{i,k}K_{ik}F_iG_k`$，移动后为 $`\sum_{i,k}K_{ik}F_iG_i`$。将二者相减，交换 $`i,k`$ 取平均，得到配分函数的增加量

```math
 \tfrac12\sum_{i,k}w_i(A^a)_{ik}(F_i-F_k)(G_i-G_k).
```

两个消息在同一次序下递减，所以此式非负。当 $`w`$ 不全相等且 $`2\le j\lt m`$ 时，有一个严格正项，因为 $`A^a`$ 的非对角元均为正。$`m=1,2`$ 时，所得树本身是路径。

## 在任意树的每个顶点接一条一边或三边路径

令 $`V=\max_i v_i`$。若 $`A(v)`$ 的 Perron 根至少为 $`V`$，则所有树均满足比较。这个条件等价于 $`\sum_i v_i/(V+v_i)\ge1`$，特别地，$`2V\le\sum_i v_i`$ 即可保证该条件成立。满足判据时有 $`Z_H(v)\ge Z_{P_m}(v)=Z_{(P_m)_a}(w)`$，再应用基路径的结论即可。[任意树的 Perron 色权判据](weighted-tree-colorings-perron.zh-CN.md)

$`a=1`$ 时，$`v_i=\sum_{k\ne i}w_iw_k\le \sum_{j\lt k}w_jw_k=\tfrac12\sum_jv_j`$，该条件成立。

对于 $`a=3`$，选出一个最大色权 $`X=w_*`$，由齐次性可将其余色权归一化为总和一，记为 $`p_j`$。令 $`\rho=\sum_j p_j(1-p_j)`$，$`f_2=\sum_jp_j(1-p_j)^2`$。路径递推给出

```math
 M_2(*)=X+\rho,\qquad
 M_2(j)=(2-p_j)X+\sum_{k\ne *,j}p_k(1-p_k).
```

再乘 $`A`$ 得 $`M_3(*)=(1+\rho)X+f_2`$，且

```math
 M_3(j)\ge X^2+[2\rho+(1-p_j)^2]X .
```

由于 $`f_2\le\rho`$，可得 $`v_*=X M_3(*)\le(1+\rho)M_3(j)`$。代入 $`v_j=p_jM_3(j)`$，得

```math
 \sum_{j\ne *}\frac{v_j}{v_*+v_j}
 \ge\sum_{j\ne *}\frac{p_j}{1+\rho+p_j}
 \ge\frac1{1+\rho+\sum_jp_j^2}=\tfrac12 .
```

最后一步是对概率 $`p_j`$ 应用 Jensen 不等式。最大项本身还贡献 $`1/2`$，故 $`v`$ 满足所需的全树条件。若 $`w`$ 不全相等，则 $`v`$ 也不全相等，且 $`m\ge3`$ 时基路径的移边已给出严格性。若色权全为 $`c`$，所有同阶树均取 $`c^nq(q-1)^{n-1}`$。

对于任意正长度的端点外接，若一棵基树在所有正色权下满足比较，仍可用上述基路径的移边证明推出结论。路径标记取在内部的情形也有相应的替换定理。[标记路径与多轮替换](weighted-tree-colorings-marked-paths.zh-CN.md)
