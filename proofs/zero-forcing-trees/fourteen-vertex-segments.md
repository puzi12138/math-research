# Ultra-log-concavity for caterpillars with spine segments of length at most fourteen

**English** · [简体中文](fourteen-vertex-segments.zh-CN.md) · [Full certificate](checks/audit_mixed_forts.cpp) · [Independent integer check](checks/audit_mixed_packed.py)

Take any finite nonempty caterpillar represented by a path with pendant leaves attached at its vertices. Call a spine vertex carrying at least two leaves an H vertex. Delete every spine edge whose two ends are H vertices. For a tree of order $`n`$, write $`z_k`$ for the number of initial sets of $`k`$ blue vertices that color the entire tree under the ordinary zero-forcing rule. A blue vertex may color its unique white neighbor blue, and the initial set can be disconnected.

**Theorem.** If each resulting segment has at most fourteen spine vertices, then $`(z_k/\binom nk)_{k=0}^n`$ is log-concave. In particular the ordinary counts $`(z_k)_{k=0}^n`$ are log-concave and weakly unimodal. Both the number of segments and the number of leaves at any H vertex can be arbitrarily large.

## The cut factors the count

Two white leaves of the same vertex prevent success, since neither can be the first of the pair to be forced. Whenever this obstruction is absent, every H vertex has a blue leaf. First color all H vertices blue using their leaves. Both endpoints of each deleted edge are then blue, and the edge cannot affect any later white-neighbor count. A legal completion on the original tree is therefore equivalent to legal completions on the separate segments. The preprocessing consists of legal moves and can always be performed first by skipping targets that are already blue in a successful sequence. The segments have disjoint vertex sets, so their white-count polynomials multiply. Their vertex counts add. Convolution of nonnegative ultra-log-concave sequences of orders $`n_1,n_2`$ with interval support is ultra-log-concave of order $`n_1+n_2`$. It suffices to prove the normalized inequality for one segment. [Convolution theorem and reference](broom-ulc.md)

## Counting one segment by white forts

Encode the $`m`$ spine positions of one segment by the letters $`0,1,\mathrm H`$ according as they carry zero, one or at least two leaves. No two H letters are consecutive. The ends may be $`0`$, and $`m=1`$ is allowed. Write $`Q(y)=\sum_k c_k y^k`$ for successful colorings counted by their number of white vertices. A fort is a nonempty set such that every exterior vertex has either zero or at least two neighbors in the set. No member of a white fort can be forced first. Conversely the nonempty white set remaining when forcing stops is itself a fort. Thus we count white sets that contain no fort.

Assume each leaf cluster contains at most one white leaf, let $`d_i\in\{0,1\}`$ be its white-leaf count, and let $`e_i`$ indicate that the spine vertex and all its leaves are white. The possible letters $`(e_i,d_i)`$ are $`(0,0),(1,0),(0,1),(1,1)`$. A white fort exists precisely when some nonzero binary word $`s_1,\ldots,s_m`$, with $`s_0=s_{m+1}=0`$, satisfies

```math
s_i\le e_i,\qquad s_i=d_i=0\quad\Longrightarrow\quad s_{i-1}=s_{i+1}.
```

Here $`s_i`$ selects spine vertex $`i`$ for the fort. All leaves of a selected spine vertex must also be selected. At a nonselected vertex with just one selected spine neighbor, its white leaf must be added. These choices suffice to produce a fort, and a fort consisting only of leaves would require two white leaves in the same cluster. This proves both implications. [Caterpillar fort recurrence](caterpillar.md)

Before reading position $`i`$, the program tracks the set of possible triples $`(p,q,t)=(s_{i-1},s_i,\max_{j<i}s_j)`$. The initial set is $`\{(0,0,0),(0,1,0)\}`$. For a new letter $`(e_i,d_i)`$ try both choices of $`r=s_{i+1}`$ and keep $`(q,r,\max(t,q))`$ if $`q\le e_i`$ and at least one of $`q=1`$, $`d_i=1`$, $`p=r`$ holds. If $`(0,0,1)`$ is reachable, a nonempty fort extends through the remaining input using a zero suffix, so reject that prefix. At the end reject any state containing a triple $`(p,0,1)`$. Generating the surviving sets from the four letters gives six states. Tracking a set of possibilities ensures that a coloring admitting several forts is counted only once.

At each H position write its leaf multiplicity as $`a_i=2+u_i`$. For each position enumerate its spine color and the choice of zero or one white leaf, weighting by the power of $`y`$ for its white count. At an H there are $`2+u_i`$ choices of a single white leaf, so $`c_k`$ is affine in each separate $`u_i`$. If $`s`$ positions have one leaf and $`h`$ have multiple leaves, the maximum possible white count is at most $`D`$, and the actual segment order $`n`$ is

```math
D=m+s+h,\qquad n_0=D+h,\qquad n=n_0+\sum_{i=1}^h u_i.
```

## Coefficientwise certificate

For each $`1\le k<D`$ form the following polynomial with integer coefficients. Nonnegativity of all its coefficients proves the required inequality simultaneously for every nonnegative specialization of the $`u_i`$. At $`k=D`$ the cross product vanishes. For $`k>D`$ both sides vanish. Feasible white sets form a downward-closed family, so their positive coefficients form an interval.

```math
G_k=k(n-k)c_k^2-(k+1)(n-k+1)c_{k-1}c_{k+1}.
```

The program computes $`S=c_k^2`$, $`X=c_{k-1}c_{k+1}`$ and $`L=kS-(k+1)X`$. Since $`S`$ and $`X`$ have individual exponents at most two, their coefficients can be accumulated by adding the exponent vectors of square-free monomials in base three. The remaining terms follow from

```math
G_k=(n_0-k)L-(k+1)X+\left(\sum_i u_i\right)L
```

For an exponent vector $`\gamma\in\{0,1,2\}^h`$, add the coefficients of $`L`$ at $`\gamma-e_i`$ for every $`\gamma_i>0`$, where $`e_i`$ is a unit vector. If exactly one exponent is three, only the corresponding $`u_iL`$ can contribute. Two exponents equal to three are impossible. The table counts the first two types, including any zero coefficients. This representation accounts for the dependence of the binomial normalization on every leaf multiplicity.

All arithmetic in the full checker is exact. At $`u_i=1`$ each H permits at most eight local colorings and every other position at most four. Through length fourteen, at most seven H positions occur, so the sum of nonnegative state coefficients is at most $`8^7 4^7=2^{35}`$ and fits in signed 64 bits. A coefficient of $`S`$ or $`X`$ is at most $`2^{70}`$, while $`k+1\le28`$ and $`n_0\le35`$. Even summing the base term and at most seven shifted terms of $`G_k`$ gives intermediate absolute values less than $`2^{86}`$. The multiplication and the signed differences use 128-bit integers.

The independent Python checker uses the three-state recurrence and unbounded integer arithmetic. Substitute $`u_i=\beta^{4^{i-1}}`$ with $`\beta=2^b`$. Since each exponent in $`G_k`$ is at most three, distinct monomials occupy distinct base-$`\beta`$ digits. Choose half a digit strictly larger than a bound on every coefficient of either nonnegative side of the defect. Adding that guard to every digit before subtraction prevents carries or borrows across digits, and the top bit of each digit reports the sign. The independent run through length eleven uses $`b=68`$. [Full fort-based program](checks/audit_mixed_forts.cpp) · [Independent three-state program](checks/audit_mixed_packed.py)

## Templates and results

Let $`N_m`$ count oriented words without adjacent H. A final $`0`$ or $`1`$ gives $`2N_{m-1}`$ choices, and a final H preceded by $`0`$ or $`1`$ gives $`2N_{m-2}`$. Hence $`N_0=1`$, $`N_1=3`$, $`N_m=2(N_{m-1}+N_{m-2})`$. A reversal-fixed word is determined by a valid first half including its center at odd length, giving $`N_{(m+1)/2}`$ possibilities. At even length the two central letters agree and must be $`0`$ or $`1`$, giving $`2N_{m/2-1}`$. Half the sum of $`N_m`$ and the reversal-fixed count gives the number of classes below. Reversal merely permutes the independent H variables.

| Spine vertices | Reversal classes | Coefficients tested | Positive coefficients |
|---:|---:|---:|---:|
| 1 | 3 | 5 | 5 |
| 2 | 5 | 26 | 25 |
| 3 | 15 | 268 | 240 |
| 4 | 33 | 1,032 | 875 |
| 5 | 93 | 5,752 | 4,629 |
| 6 | 232 | 23,100 | 18,183 |
| 7 | 642 | 112,431 | 86,135 |
| 8 | 1,694 | 467,362 | 353,206 |
| 9 | 4,650 | 2,076,678 | 1,544,578 |
| 10 | 12,540 | 8,649,280 | 6,369,301 |
| 11 | 34,320 | 36,912,278 | 26,899,401 |
| 12 | 93,316 | 152,557,760 | 110,348,118 |
| 13 | 255,108 | 633,827,216 | 455,191,525 |
| 14 | 695,744 | 2,590,742,432 | 1,850,078,116 |
| **Total** | **1,098,395** | **3,425,375,620** | **2,450,894,337** |

Every tested coefficient is nonnegative. The full program additionally constructs actual adjacency lists for the $`340`$ oriented models with one to four spine vertices and zero to three leaves per vertex. Direct forcing on all $`837{,}930`$ initial sets gives the same white counts as the symbolic recurrence. The independent checker covers all $`54{,}227`$ reversal classes through length eleven. Thus the polynomial inequality holds on every segment in the theorem. Since $`c_k=z_{n-k}`$ and $`\binom nk=\binom n{n-k}`$, reversing and multiplying the segment polynomials proves the stated result on the entire tree.

## Reproduction

From the directory containing this note, compile the full checker with GCC or Clang supporting C++17 and signed 128-bit integers. It prints the direct-forcing totals and the fourteen rows of the table. The second command sequence uses Python’s standard library. On Windows, use the generated executable name with its `.exe` extension as needed.

```sh
g++ -O3 -std=c++17 checks/audit_mixed_forts.cpp -o audit_mixed_forts
./audit_mixed_forts 14
python checks/audit_mixed_packed.py 11
```
