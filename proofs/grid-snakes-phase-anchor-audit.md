# An explicit side-anchor bound for square grid snakes

[简体中文](grid-snakes-phase-anchor-audit.zh-CN.md)

Let $`T_n`$ be the maximum number of cells of an induced path in the $`n\times n`$ grid and put $`Q=3T_n-2n^2+4n`$. For $`n\equiv0,1,2\pmod3`$, respectively, assume $`n\ge229,253,301`$. Every maximum path then has a critical state on each of its four boundary strips that matches the same diagonal pattern in the bulk. The six-phase calculation below gives, in particular,

```math
3T_n=2n^2-4n+35\qquad(n\equiv1\pmod6,\ n\ge181).
```

## Finding four compatible anchors

Count each edge with two vacant cells and each exterior side of a vacant cell once, obtaining $`E=6n-Q-1`$. The eight-row certificate with three transitions attached at each end of a central segment uses a subset of these edges. The counted energy $`E_*`$ satisfies $`E_*\ge6n-43`$ for every $`n\ge22`$. The four-corner construction gives $`Q\ge q_r`$, where $`(q_0,q_1,q_2)=(36,35,33)`$ and $`r=n\bmod3`$. Thus $`U=E-E_*\le9`$. All vacant–vacant edges inside $`[8,n-9]^2`$ and all central edges from depth 7 to depth 8 are uncharged. Index cells from zero. [Corner and side verifier](verify_square_corner_calibration.cs)

Mark both ends of the uncharged vacant–vacant edges and the two path endpoints. There are at most 20 marked cells. For centres in $`J^2`$, $`J=[10,n-11]`$, a $`3\times3`$ window enlarged by one cell in every direction lies in $`[8,n-9]^2`$. Whenever it misses the marks the three-cell rule gives a diagonal vacancy pattern on the window. In a column of centres whose horizontal coordinate is more than two units from every marked horizontal coordinate, every window is good, and its vertical overlaps force a common sign and residue. The corresponding assertion holds for rows. At most 100 rows or columns are excluded in either direction. A complete good row intersects every complete good column, so the same bulk pattern supplies all such rows and columns. [Three-cell rule](grid-snakes-local-structure.md)

Orient a boundary side clockwise, using $`t`$ for slice position and $`y`$ for inward depth. If $`14\le t\le n-15`$ and $`t`$ lies more than six units from every marked projection onto that side, all slices $`t-4,\ldots,t+3`$ are complete good slices in the preceding argument. Their cells at depths 9 and 10 have the common bulk pattern. To recover a cell one row farther out, an occupied cell at the current depth has degree two, so its other three neighbours determine the fourth. A vacant cell must have an occupied outer neighbour when their edge is uncharged, since a vacant neighbour would give a nearby mark. This recovers depth 8 on $`[t-3,t+2]`$ and depth 7 on $`[t-2,t+1]`$. At positions $`t-1,t`$, an occupied depth-7 cell also determines the depth-6 cell. The anchor signature uses the depth-7 bit and, when that bit is occupied, the depth-6 bit.

Use the potential $`p_7`$ obtained with side-deficiency surcharge seven. The slack of a step is $`s=2g-3+7\delta'+p_7({\rm in})-p_7({\rm out})\ge0`$. Let $`S`$ sum this slack between the two three-transition ends of each central segment. For exact corner deficiencies $`j=0,1,2`$, the corrected corner cost is at least $`30,23,16`$, respectively. Adding $`7j`$ gives at least 30 in every case. The side transition count is $`4(n-16)`$, total charged deficiency is at most two, and the two three-step end prices are lower bounds on their actual costs. Keeping the uncharged edges and middle slacks in this accounting gives

```math
2E+14\ge 3\cdot4(n-16)+120+2U+S,\qquad 2U+S\le2(42-Q).
```

The zero-deficiency zero-slack graph for $`p_7`$ has 7,151 arcs and two cyclic strongly connected components of 33 states each. After their deletion the longest directed path has seven arcs. Thus eight consecutive tight regular arcs visit a critical state. A regular directed cycle has zero total original cost precisely when every arc on it is tight. This identifies the same critical states using either the all-arc $`p_7`$ or the regular-only potential. [Finite graph verifier with the --seven option](verify_square_phase_anchor.py)

Partition the side positions $`14,\ldots,n-15`$ into consecutive eight-arc blocks. There are $`\lfloor(n-29)/8\rfloor`$ disjoint arc blocks, with consecutive blocks sharing a state. The two projections of an uncharged edge differ by at most one. Writing the smaller as $`u`$, all affected block starts are in $`[u-14,u+7]`$, which contains at most three starts eight units apart. A path endpoint likewise affects at most three blocks. Any positive-deficiency arc contains an endpoint in its current slice, so these arcs are already covered. At most $`S`$ further blocks contain an arc with positive slack. For $`\Delta=42-q_r`$, the number of spoiled blocks on any side is therefore at most $`S+3U+6\le3\Delta+6`$. The three stated size thresholds give at least $`25,28,34`$ blocks respectively, one more than the three upper bounds on spoiled blocks. Choose an anchor in any surviving block on each side.

## Verifying the corner charges

At each corner let $`x`$ increase opposite to the incoming direction and let $`y`$ increase in the outgoing direction. The bulk vacancy pattern is $`x\equiv\sigma y+c\pmod3`$. The next clockwise corner has coordinates $`(n-1-y,x)`$, hence parameters $`(-\sigma,n-1+\sigma c)`$. The six-label of a critical state increases by one along each critical arc and reduces modulo three to the side slope times the phase of its vacant inner row. Each side thus has an offset $`3b`$, $`b\in\{0,1\}`$, relative to its oriented coordinate. Its outgoing and incoming terminal positions are 8 and $`n-8`$ respectively. Their labels are $`8+\sigma c+3b`$ and $`n-8+\sigma c+3b`$ modulo six.

The compact dual certificate consists of 72 integer functions on 44,631 mask-pair states. Their indices specify orientation, sign, one of six labels and an exact deficiency budget from zero through two. At every critical anchor the incoming and outgoing charges at zero deficiency sum to at most zero. The verifier checks both directed inequalities on every side arc, with the new budget increased by its actual guarded deficiency. Telescoping before and after each chosen anchor bounds the two prices on that side. [Integer dual data](square_phase_dual.xz) · [Inequality verifier and profile exporter](verify_square_phase_profiles.py)

For an independent corner enumeration, transpose the corner. The two terminal prices then exchange roles. If $`F(U,M_8)`$ was the incoming price, $`G(R_8,V)`$ was the outgoing price and the outgoing seam was charged, use $`G(R_8,V)+2s(R_8,V)`$ as the transposed incoming price and $`F(U,M_8)-2s(M_8,U)`$ as its outgoing price. Here $`s`$ counts vacant–vacant edges on a seam. A suffix dynamic program and a prefix bound enumerate every possible improvement to the current minimum. The observed corner with its two adjacent slices must form a forest and each component must reach an adjacent slice, since a maximum path extends outside this corner. All 432 minima, three for each of 144 profiles, agree with the calculation in the original orientation. [Transposed corner checker](verify_square_corner_calibration.cs) · [Verified integer minima](square_corner_resource_prices.json)

There are twelve possible sites for the at most two units of deficiency, namely four corners and their incoming and outgoing side segments. An extra site absorbs unused budget, giving 91 unordered pairs with replacement. Checking the 16 choices of the four offsets for each of the three initial phases gives minimum total charges $`112,116,112,110,114,112`$ in order of $`n\bmod6`$. Substitution in $`2E\ge12n-192+\text{total charge}`$ yields the rounded upper bounds $`39,35,39,39,38,39`$ on $`Q`$. For residue one modulo six, all three initial phases give charge at least 116, hence $`Q\le37`$. Since $`Q\equiv2\pmod3`$, the upper bound is 35, attained by the four-corner construction. [Independent four-corner sum](verify_square_phase_sum.py)

The numerical bounds hold earlier by applying the anchor argument to a hypothetical violation. For residue one modulo six, a violation would require $`Q\ge38`$. Then $`U\le4`$, at most ten cells are marked, and $`S+3U+6\le18`$. For $`n\ge181`$ there are at least 19 available blocks, so all four anchors exist and the phase calculation excludes this violation. For residues $`0,2,3,5`$ a violation of 39 would give $`Q\ge42`$, so $`n\ge85`$ supplies the required seven blocks. For residue four a violation of 38 would give $`Q\ge41`$, so $`n\ge109`$ supplies ten blocks. In these two cases at most two and four cells, respectively, are marked, leaving complete good rows and columns.

## Reproducing the arithmetic

The following commands use PowerShell, a C# compiler, and Python with NumPy. Keep the scripts and both data files in the same directory. The small Python verifier checks the four-corner addition immediately. Rebuilding all 144 transposed forest tables also checks the table against the dual prices.

```powershell
python verify_square_phase_sum.py
python verify_square_phase_anchor.py --seven
python verify_square_phase_profiles.py --expand phase-inputs
csc /nologo /optimize+ verify_square_corner_calibration.cs
.\verify_square_corner_calibration.exe guarded 7 3 10
$profiles = (Get-ChildItem .\phase-inputs\*.bin).FullName
.\verify_square_corner_calibration.exe profiles --forest @profiles | Set-Content -Encoding utf8 transposed.log
python verify_square_phase_sum.py transposed.log --compare square_corner_resource_prices.json
```
