# 加权树染色中奇距双三度树的路径极小性

[English](weighted-tree-colorings-odd-bridge.md) · **简体中文**

设有 $q\ge3$ 种颜色，颜色 $i$ 的权重为正数 $w_i$。对树 $T$，定义

$$
Z_T(w)=\sum_{\sigma}\prod_{v\in V(T)}w_{\sigma(v)},
$$

其中 $\sigma$ 遍历所有相邻顶点异色的合法染色。

**定理。** 设 $T$ 恰有两个度数至少为三的顶点，它们的度数均为三，且两者之间的距离为奇数。若 $T$ 有 $n$ 个顶点，则 $Z_T(w)\ge Z_{P_n}(w)$，其中 $P_n$ 是 $n$ 个顶点的路径。等号成立当且仅当各颜色的权重全相等。

当权重均为正整数时，$`Z_T(w)`$ 等于从 $T$ 到各部分大小为 $w_1,\ldots,w_q$ 的完全多部图的同态数。Galvin、Marmorino、McMillon、Nir 和 Redlich 在问题 6.4 中提出了完全多部目标图的路径比较问题。 [Hoffman–London graphs，第 6 节](https://arxiv.org/html/2512.23828v1#S6)

## 1. 路径的加权染色和

记 $`A_{ij}=w_j\mathbf 1_{\{i\ne j\}}`$，并对 $\ell\ge0$ 令 $M_\ell=A^\ell\mathbf 1$，其中 $\mathbf 1$ 为全一向量。于是 $M_\ell(i)$ 是一条 $\ell$ 边路径在起点颜色固定为 $i$ 时的合法染色权和，乘积中略去起点的权重。$`M_\ell`$ 的每个分量均为正。细致平衡表明，$`A`$ 及其各次幂在以下带权内积下自伴。

$$
\langle f,g\rangle_w=\sum_i w_i f(i)g(i),\qquad
w_i(A^\ell)_{ij}=w_j(A^\ell)_{ji}.
$$

$A^2$ 的每个元素均为正。起点与终点异色时，两步可经过第三种颜色。两端同色时，两步可经过任意一种不同的颜色。由于 $A$ 每列含有正元素，各元素均为正的矩阵右乘 $A$ 后仍保持各元素为正。因此对不同颜色 $i,j$ 和每个 $\ell\ge1$，均有 $(A^\ell)_{ij}>0$。

固定满足 $x=w_i>y=w_j$ 的颜色 $i,j$，并对 $\ell\ge0$ 记 $K_\ell=(A^{\ell+1})_{ij}/y$。用 $`A=\mathbf 1w^{\mathsf T}-\mathop{\mathrm{diag}}\nolimits(w)`$ 与细致平衡，分别从 $A^\ell A$ 和 $AA^\ell$ 展开同一个元素。

$$
(A^{\ell+1})_{ij}
=yM_\ell(i)-y(A^\ell)_{ij}
=yM_\ell(j)-x(A^\ell)_{ij}.
$$

由此得到 $xM_\ell(i)-yM_\ell(j)=(x-y)K_\ell$，并且对 $\ell\ge1$ 有

**(1)**

$$
M_\ell(i)=K_\ell+yK_{\ell-1},\qquad
M_\ell(j)=K_\ell+xK_{\ell-1}.
$$

因此只要 $w_i>w_j$，每个 $\ell\ge1$ 都满足 $M_\ell(i)<M_\ell(j)$。若 $w_i=w_j$，交换这两种颜色可知对应的路径权和相等。

## 2. 合并前后两种臂形的权和

对正臂长 $a,b$，令 $F=M_a M_b$ 表示两条臂在同一顶点处的贡献，乘法按分量进行。令 $P=M_{a+b}$ 表示将两臂接成一条后的贡献。对 $F$ 应用式 (1)，对 $P$ 应用带权差公式，得到

**(2)**

$$
\frac{x(F+P)(i)-y(F+P)(j)}{x-y}
=K_aK_b-xyK_{a-1}K_{b-1}+K_{a+b}.
$$

在矩阵乘积 $A^a A A^b$ 中保留中间颜色依次为 $j,i$ 的项。它计入先从 $i$ 到 $j$ 走 $a$ 步、再从 $j$ 到 $i$ 走一步、最后从 $i$ 到 $j$ 走 $b$ 步的拼接游走。其余项均非负，因此

$$
(A^{a+b+1})_{ij}
\ge (A^a)_{ij} A_{ji} (A^b)_{ij}
=x(A^a)_{ij}(A^b)_{ij},
\qquad
K_{a+b}\ge xyK_{a-1}K_{b-1}.
$$

故式 (2) 右端至少是 $K_aK_b>0$。取 $h=F+P$，则 $w_i h(i)$ 随不同的权重严格递增，权重相同处分量相等。

接下来沿两个分叉点之间的路径应用 $A$。对满足上述次序的向量 $h$，有

$$
(Ah)(i)-(Ah)(j)=w_j h(j)-w_i h(i),
$$

只要 $w_i>w_j$，右端就严格为负。对任意正向量 $f$，若 $w_i\ge w_j$ 蕴含 $f(i)\le f(j)$，则

**(3)**

$$
(A^2 f)(i)-(A^2 f)(j)
=-(w_i-w_j)\sum_{k\ne i,j}w_k f(k)
  +w_iw_j\bigl(f(i)-f(j)\bigr)
$$

表明 $A^2f$ 保持相同的次序，而且在权重不同时严格反序。因为 $q\ge3$，对 $k\ne i,j$ 的求和严格为正。由 $Ah$ 为正可知，再应用 $(d-1)/2$ 次 $A^2$，对每个正奇数 $d$，$`A^d h`$ 均随不同的权重严格递减。$`d=1`$ 时直接使用 $Ah$ 的公式即可。

## 3. 与同阶路径比较

设两个分叉点的距离为 $d$。两端的外臂都是路径，一端臂长为 $a,b$，另一端臂长为 $c,e$，均为正。树共有 $n=d+1+a+b+c+e$ 个顶点。沿用 $F,P$ 的记号，并令 $G=M_cM_e$、$`Q=M_{c+e}`$。把两端各自的两臂接成一条，所得路径有 $a+b+d+c+e$ 条边，因而仍有 $n$ 个顶点。先对各臂染色求和，再沿连接路径求和，得到

$$
Z_T(w)=\langle F,A^dG\rangle_w,\qquad
Z_{P_n}(w)=\langle P,A^dQ\rangle_w .
$$

利用 $A^d$ 的自伴性，

**(4)**

$$
Z_T(w)-Z_{P_n}(w)
=\frac12\left(
\langle F-P,A^d(G+Q)\rangle_w
+\langle G-Q,A^d(F+P)\rangle_w
\right).
$$

对任意向量 $J$，用 $M_a=A^a\mathbf 1$ 和 $M_{a+b}=A^aM_b$ 展开两种臂形的差。交换 $i,j$，利用细致平衡将两种写法取平均，得到狄利克雷型恒等式。

**(5)**

```math
\begin{aligned}
\langle F-P,J\rangle_w
&=\sum_{i,j}w_i(A^a)_{ij}\,J(i)\bigl(M_b(i)-M_b(j)\bigr)
\\ &=\frac12\sum_{i,j}w_i(A^a)_{ij}
      \bigl(J(i)-J(j)\bigr)\bigl(M_b(i)-M_b(j)\bigr).
\end{aligned}
```

先取 $J=A^d(G+Q)$，再在另一端取 $J=A^d(F+P)$，将臂长换作 $c,e$ 后应用同一恒等式。由式 (1)–(3)，式 (5) 每项的两个差同号。若某一对颜色权重不同，对应的两个差均非零，且矩阵的非对角元为正。因此式 (4) 非负，且在权重不全相等时严格为正。若所有颜色的权重均为 $s$，每棵 $n$ 个顶点的树都有 $q(q-1)^{n-1}$ 种合法染色，每种染色的权重均为 $s^n$，故等号成立。
