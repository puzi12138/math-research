# Attaching a path at every vertex of a tree

**English** · [简体中文](weighted-tree-colorings-pendant-paths.zh-CN.md) · [Diameter theorems and proofs](weighted-tree-colorings-diameter.md) · [M005 overview](weighted-tree-colorings.md)

Assign positive weights $`w_1,\ldots,w_q`$ to $`q\ge3`$ colors, allowing ties. Write $`P_n`$ for the path on $`n`$ vertices. For a tree $`H`$ of order $`m`$, form $`H_a`$ by attaching to every vertex a fresh path of $`a\ge1`$ edges, with that vertex as one endpoint. Then $`H_a`$ has $`m(a+1)`$ vertices. Write $`Z_T(w)`$ for the sum of the vertex-weight products over proper colorings.

**Theorem.** For $`a=1`$ or $`a=3`$, any tree $`H`$ and any such weights,

```math
 Z_{H_a}(w)\ge Z_{P_{m(a+1)}}(w).
```

For unequal weights the inequality is strict exactly when $`H_a`$ is a nonpath. For every $`a\ge1`$ the same conclusions hold when $`H`$ is a path.

Put $`A_{ij}=w_j\mathbf1_{i\ne j}`$, $`M_b=A^b\mathbf1`$, and $`v_i=w_iM_a(i)`$. Summing the attached paths first gives the exact identity $`Z_{H_a}(w)=Z_H(v)`$. The weights $`v_i`$ have the same strict and weak order as the $`w_i`$. Indeed $`M_0=\mathbf1`$, and for $`w_i\gt w_j`$ the identities

```math
 (Af)_j-(Af)_i=w_i f_i-w_j f_j,\qquad
 w_i(Af)_i-w_j(Af)_j=(w_i-w_j)\sum_{k\ne i,j}w_kf_k+w_iw_j(f_j-f_i)
```

show inductively that $`M_b`$ is strictly decreasing across unequal weights for $`b\ge1`$ and $`w_iM_b(i)`$ strictly increasing for $`b\ge0`$.

## A path attached at each vertex of a path

Divide $`P_{m(a+1)}`$ into $`m`$ consecutive blocks of $`a+1`$ vertices, with one edge between successive blocks. In order $`j=1,\ldots,m-1`$, detach the edge leading from the last vertex of block $`j`$ to the first vertex of block $`j+1`$ and reattach its former end in block $`j`$ to the first vertex of that block. The graph remains a tree, with the blocks intact. Its final form is $`(P_m)_a`$.

At the two ends of the moving block the prefix and suffix messages are respectively $`F=A(v)^{j-1}\mathbf1`$ and $`G=A^{(a+1)(m-j)}\mathbf1`$, where $`A(v)_{ik}=v_k\mathbf1_{i\ne k}`$. Each of the $`j-1`$ earlier blocks has become a single weighted vertex after its pendant arm is summed out. The suffix is still one path, including its first edge. Put $`K_{ik}=w_i(A^a)_{ik}=K_{ki}`$. Before the move the contribution summed over both endpoint colors is $`\sum_{i,k}K_{ik}F_iG_k`$. After the move it is $`\sum_{i,k}K_{ik}F_iG_i`$. Averaging over the two orders of $`i,k`$ gives the increase

```math
 \tfrac12\sum_{i,k} w_i(A^a)_{ik}(F_i-F_k)(G_i-G_k).
```

This is nonnegative since both messages decrease in the same weight order. For unequal weights it is positive when $`2\le j\lt m`$, because all off-diagonal entries of $`A^a`$ are positive. For $`m=1,2`$ the construction is a path.

## Attachments of one or three edges to an arbitrary tree

Write $`V=\max_i v_i`$. The all-tree Perron theorem applies when the Perron root of $`A(v)`$ is at least $`V`$. This hypothesis is equivalent to $`\sum_i v_i/(V+v_i)\ge1`$, and holds in particular whenever $`2V\le\sum_i v_i`$. Under that criterion, $`Z_H(v)\ge Z_{P_m}(v)=Z_{(P_m)_a}(w)`$, so the path-backbone result gives the claim. [All-tree Perron criterion](weighted-tree-colorings-perron.md)

If $`a=1`$, $`v_i=\sum_{k\ne i}w_iw_k\le\sum_{j\lt k}w_jw_k=\tfrac12\sum_j v_j`$, which implies the criterion.

For $`a=3`$, homogeneity allows us to normalize the sum of all weights except for one largest weight $`X=w_*`$ to one. Denote those weights by $`p_j`$, and put $`\rho=\sum_j p_j(1-p_j)`$, $`f_2=\sum_j p_j(1-p_j)^2`$. The path recursion gives

```math
 M_2(*)=X+\rho,\qquad M_2(j)=(2-p_j)X+\sum_{k\ne *,j} p_k(1-p_k).
```

Multiplication by $`A`$ once more yields $`M_3(*)=(1+\rho)X+f_2`$ and

```math
 M_3(j)\ge X^2+[2\rho+(1-p_j)^2]X .
```

Consequently $`v_*=X M_3(*)\le (1+\rho)M_3(j)`$, since $`f_2\le\rho`$. As $`v_j=p_jM_3(j)`$,

```math
 \sum_{j\ne *}\frac{v_j}{v_*+v_j}
 \ge\sum_{j\ne *}\frac{p_j}{1+\rho+p_j}
 \ge\frac1{1+\rho+\sum_jp_j^2}=\frac12 .
```

The second inequality is Jensen with probabilities $`p_j`$. The term of the largest effective weight contributes the other half, as required. At unequal $`w`$, the effective weights are unequal. For $`m\ge3`$ the path-base comparison already provides a strict step. Equal weights $`c`$ give $`c^nq(q-1)^{n-1}`$ on every tree of order $`n`$.

For endpoint attachments of any positive length, the path-backbone argument also applies to any tree known to satisfy the comparison at all palettes. A mark in the interior of the attached path is included in the general substitution theorem. [Marked paths and repeated substitution](weighted-tree-colorings-marked-paths.md)
