# Reproducing the finite checks

[English](#english) · [简体中文](#简体中文)

## English

These scripts count permutations avoiding consecutive patterns `123`, `132` and `312`, and count occurrences of `213`, `231` and `321`. They use exact integer arithmetic and require Python 3 with only the standard library. Run the following from this directory.

```sh
python -B exhaustive_check.py
python -B check_recurrences.py
python -B finite_rank_dp.py --check --sizes 10 20 50 100 200
```

- [`exhaustive_check.py`](exhaustive_check.py) examines every permutation through length 10. It tests the window-count identities for each accepted permutation and checks every coefficient of the marked recurrence through length 10. The last row gives a total of 1,414 permutations and occurrence totals 3,609, 3,205 and 4,498 for `213`, `231` and `321`.
- [`check_recurrences.py`](check_recurrences.py) compares the last-two-ranks dynamic program with Kitaev's total-count recurrence for each length from 2 through 100. It also compares every coefficient indexed by the last rank and the number of `321` windows for lengths 2 through 20.
- [`finite_rank_dp.py`](finite_rank_dp.py) counts the three patterns using the ranks of the last two entries. Its `--check` option compares all four integer totals with direct enumeration through length 9. The final command additionally prints values through length 200, with probabilities normalized by `(n-2) a_n`. For example, the displayed `321` probabilities are approximately 0.252029857712 at length 100 and 0.222044588145 at length 200.

The exhaustive check visits up to `10!` permutations. The dynamic program uses `O(n^3)` arithmetic operations and `O(n^2)` stored integers. Assertions must remain enabled. These finite checks support the identities and recurrences used in the proof, which establishes the asymptotic statements for all sufficiently large lengths.

## 简体中文

这些脚本统计连续回避 `123`、`132`、`312` 的排列及其中连续模式 `213`、`231`、`321` 的出现次数。全部计数使用精确整数运算，只需 Python 3 标准库。在本目录运行上面的三个命令。

- [`exhaustive_check.py`](exhaustive_check.py) 穷举到长度 10，逐个合格排列检查窗口计数恒等式，并逐系数核对带标记递推。长度 10 的排列数为 1,414，三个模式的总出现次数依次为 3,609、3,205、4,498。
- [`check_recurrences.py`](check_recurrences.py) 对长度 2 至 100，比较末两项秩动态规划与 Kitaev 总数递推。它还对长度 2 至 20 按末项秩和 `321` 的出现次数逐系数比较两个计数方法。
- [`finite_rank_dp.py`](finite_rank_dp.py) 用末两项秩统计三个模式。`--check` 会在长度 9 以内用直接枚举核对四个整数总量。上面的最后一条命令还打印到长度 200 的结果，概率的分母是 `(n-2) a_n`。例如长度 100 和 200 的 `321` 概率分别约为 0.252029857712 和 0.222044588145。

穷举最多访问 `10!` 个排列。动态规划使用 `O(n^3)` 次算术运算和 `O(n^2)` 个整数的存储空间。运行时需要启用断言。有限核验为证明中使用的恒等式和递推提供检查，渐近结论由证明给出。
