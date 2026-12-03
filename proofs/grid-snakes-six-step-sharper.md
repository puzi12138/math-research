# A shorter sufficient onset for the six-step square recurrence

**English** · [简体中文](grid-snakes-six-step-sharper.zh-CN.md)

Let $`T_n`$ be the greatest size of an induced path in the square grid. For each integer $`d\ge0`$, put $`N(d)=13\,047+3\,306d`$. For every $`n\ge N(0)`$,

```math
T_{n+6}=T_n+8n+16.
```

For $`n\ge N(d)`$, a path of length $`T_n-d`$ with a prescribed board symmetry exists if and only if a path of length $`T_{n+6}-d`$ with that symmetry exists. These are sufficient starting indices. We use the full boundary matching equality at lengths 16 and 22 from the [six-step theorem](grid-snakes-six-step-onset.md).

**Protecting exceptional cells.** Write $`Q=3L-2n^2+4n`$, $`\Delta=42-Q`$, and let $`U`$ count the unpaid vacant–vacant edges in the clockwise three-step corner accounting. For $`L\ge T_n-d`$, the four-corner construction gives $`Q\ge33-3d`$. The total integer reduced cost $`S`$ on the four middle side segments satisfies $`2U+S\le2\Delta`$, so $`U\le\Delta\le9+3d`$. [Corner accounting](grid-snakes-square-explicit-phase.md)

Mark the ends of each unpaid edge and the two path endpoints. In the array of window centers after ten outer rings are removed, each mark covers a five-by-five square of bad centers, clipped to the array. The two squares of one edge, if both nonempty, intersect even after clipping. Their union thus lies in one component of the complement of the good component containing the clean rows and columns. Its row and column spans sum to at most 11. For a single endpoint the sum is at most 10. Each row of a complementary component contains one of its bad centers, by following that row toward a wholly good column until first reaching the good component. The same holds for columns. Thus the sum of the row and column spans over all complementary components is at most $`11U+20`$, and their number is at most $`U+2`$.

For $`p=|j-i|`$ and $`q=n-1-|i+j-(n-1)|`$, each projection of a component is an interval of cardinality at most the sum of its spans. Protecting a margin of 80 on both sides of each interval excludes at most $`2(11U+20)+320(U+2)=342U+680`$ common starts. For the three extra layers at depths seven through nine, the reconstruction in the six-step theorem places each additional forbidden start within 94 positions of a mark projected on that side, apart from corners. The projections of the two ends of one edge differ by at most one. Their two protected intervals together have at most 190 positions, compared with 189 for one endpoint. Across all four sides this excludes at most $`4(190U+378)`$ further starts. Reserve 400 positions for both ends of the common time interval and the corners. [Margins and reconstruction](grid-snakes-six-step-onset.md)

**Counting transitions in both reading directions.** On the middle runs, after the three guarded transitions at each end, delete the steps with positive reduced cost or degree deficit. There are at most $`b=S+2\le2\Delta-2U+2`$ such steps. In the remaining zero-deficit, zero-cost graph there are two cyclic strongly connected components. The longest walk avoiding all their vertices has seven arcs. A tight run can traverse each component only once. Before entering the first component or after leaving the last there are at most eight arcs apiece. A passage between the two components uses at most nine arcs outside their internal arcs. Thus at most 25 arcs per tight run fail to lie on a zero-cost cycle. [Seven-arc certificate, option `--seven`](verify_square_phase_anchor.py)

The cyclic arcs are the same for the clockwise and folded side readings. Indeed a regular arc internal to a cyclic tight component lies on a regular cycle of total original weight zero, a property independent of the potential. Write $`h(a,b)`$ for the number of vacant–vacant edges on the seam between masks $`a,b`$. Reversing a triple $`(a,b,c)`$ preserves admissibility and deficit and changes its weight $`2g-3`$ by $`2[h(a,b)-h(b,c)]`$. This difference sums to zero around every cycle. Reversing each arc therefore carries the cyclic tight arcs exactly to the cyclic tight arcs in the folded graph used for the 16-to-22 replacement. [Full matching verifier](verify_square_six.py)

There are at most $`b+4`$ tight runs. Their internal cyclic arcs form at most $`2(b+4)`$ intervals, so their complement on the four sides occupies at most $`2(b+4)+4`$ intervals, with at most $`b+25(b+4)`$ steps altogether. Enlarging each such interval by 24 possible starts excludes any overlap of a 22-step patch with a bad step. Summing all exclusions gives

```math
\begin{aligned}
F&\le342U+680+4(190U+378)+400+b+25(b+4)+24[2(b+4)+4]
\\  &=1102U+2980+74b
\\  &\le954U+3128+148\Delta\le3128+1102\Delta\le13\,046+3\,306d.
\end{aligned}
```

There are $`n`$ common starting positions, so at least one remains when $`n\ge N(d)`$. All size conditions on the original construction hold there. At most $`5(2U+2)`$ entire lines in either direction can meet a mark within two positions, and the ten-ring core has $`n-20`$ rows and columns. All clean lines meet the same component. A different diagonal template disagrees on at least four cells per disjoint three-by-three tile, while the exceptional components cover at most $`[25(2U+2)]^2`$ cells. The transverse diagonal has at least $`\lfloor2(n-20)/3\rfloor-5(2U+2)\gt 1`$ occupied cells on clean lines. The full-box condition follows from $`3T(n,n-1)\le2n^2-6n+88`$ and $`3L\ge2n^2-4n+33-3d`$. The original insertion and deletion therefore apply at the selected interval, also in symmetry-related pairs when required. [Interface and symmetry proof](grid-snakes-six-step.md)
