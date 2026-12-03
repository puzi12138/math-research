# Reproducing the zero forcing checks / 零强制计数的复现

The scripts use Python 3.10 or newer and run from this directory. The optional `--verify-enumeration` switch also requires NetworkX. Install it using `python -m pip install networkx`. All counts use exact integer arithmetic.

脚本需在本目录用 Python 3.10 或更新版本运行。可选参数 `--verify-enumeration` 还需要 NetworkX，可使用 `python -m pip install networkx` 安装。计数核验均使用精确整数运算。

## Independent closure counts / 直接染色计数

```sh
python -B verify_closure.py --max-n 12 --verify-enumeration --verify-forts --verify-spine --output recomputed_counts.json
```

[The direct-enumeration program](verify_closure.py) enumerates all 560 nonisomorphic caterpillars through 12 vertices and tests each initial set by the zero forcing rule. It checks the fort characterization and the spine enumeration. The NetworkX check independently enumerates nonisomorphic trees and filters for caterpillars. The file [`closure_counts_12.json`](closure_counts_12.json) contains the corresponding stored results. The new output can be compared with it by loading the two JSON files, since formatting may differ.

[直接枚举程序](verify_closure.py)枚举不超过 12 个顶点的 560 种非同构毛虫树，直接对每个初始集运行零强制规则，并核对 fort 判据与脊表示的枚举。NetworkX 检查另外枚举非同构树再筛选毛虫树。[`closure_counts_12.json`](closure_counts_12.json) 保存对应结果。新生成的文件可以通过解析 JSON 后与其比较，以免格式差异影响比较。

```sh
python -c "import json; assert json.load(open('recomputed_counts.json', encoding='utf-8')) == json.load(open('closure_counts_12.json', encoding='utf-8')); print('Counts match')"
```

## Transfer recurrence / 转移递推

```sh
python -B verify_transfer.py
```

[The transfer check](verify_transfer.py) derives six safe automaton states and checks their 24 transitions. It checks the three-state transfer against all 560 stored caterpillar count vectors and directly tests all 1,023 ordered spine representations through 10 vertices, covering 699,050 initial sets.

[转移核验程序](verify_transfer.py)推导六个安全自动机状态，核对全部 24 条转移。三状态转移与 560 条已存计数向量逐项比较，并直接检验不超过 10 个顶点的 1,023 个有序脊表示，共 699,050 个初始集。

## Structural models and the double broom / 结构模型与双扫帚

```sh
python -B VERIFY_PROOF.py
```

[The structural check](VERIFY_PROOF.py) compares the structural formulas and double-broom formula with direct forcing on the finite families printed by the script, including selected non-path skeletons. For a longer check of all caterpillars of orders 13 and 14, add `--extended` to the command.

[结构核验程序](VERIFY_PROOF.py)在列出的有限树族上比较结构公式、双扫帚公式和直接染色，包含若干非路径骨架。若要进一步直接检验所有 13 阶和 14 阶毛虫树，可在命令后加入 `--extended`，耗时较长。

The finite comparisons are checks of implementations and examples. General statements follow from the accompanying proofs.

有限比较用于核对实现及例子。一般性结论由配套证明给出。

## Double-broom ultra-log-concavity / 双扫帚的超对数凹证书

With Python 3 and SymPy installed, run the exact symbolic expansion from this directory. 在此目录使用装有 SymPy 的 Python 3 运行以下命令。

```sh
python -B verify_double_broom_ulc.py
```

The substitution covers all interior parameter choices. The expanded polynomial has 3,325 nonzero positive integer coefficients. The proof treats the endpoints and restores normalization to the total vertex count. 代换覆盖所有内部参数，展开式的 3,325 个非零整系数全部为正。证明另外处理端点，并恢复按总顶点数的二项式归一化。[English](../broom-ulc.md) · [中文](../broom-ulc.zh-CN.md)
