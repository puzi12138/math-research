"""Verify the four-corner sum by assigning the two deficits to 12 places."""

import argparse
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import re


def read_prices(path):
    if path.suffix == ".json":
        return json.loads(path.read_text(encoding="utf-8"))
    table = {}
    for name, a, b, c in re.findall(r"([^\s;/\\]+)\.bin; transposed (\d+), (\d+), (\d+); forest True\.",
                                    path.read_text(encoding="utf-8-sig")):
        table[name] = [int(a), int(b), int(c)]
    if len(table) != 144:
        raise ValueError(f"incomplete transposed enumeration: {len(table)} prices")
    return table


def attach_charges(prices, n, starting_phase, side_parities):
    # Observable vacancy rule at the upper-right corner: x=sigma*y+c.
    # Clockwise movement exchanges these coordinates by (x',y')=(n-1-y,x).
    local = [(1, starting_phase)]
    for _ in range(4):
        slope, intercept = local[-1]
        local.append((-slope, (n-1+slope*intercept) % 3))
    assert local.pop() == local[0]
    corners = []
    for k, (slope, intercept) in enumerate(local):
        previous_slope, previous_intercept = local[k-1]
        incoming = (n-8 + previous_slope*previous_intercept + 3*side_parities[k-1]) % 6
        outgoing = (8 + slope*intercept + 3*side_parities[k]) % 6
        assert incoming % 3 == (intercept-7) % 3
        assert outgoing % 3 == (8+slope*intercept) % 3
        head = f"s{slope}_c{intercept}_a{incoming//3}_b{outgoing//3}"
        corners.append({(i,j,z): prices[f"{head}_i{i}_j{j}"][z] - 7*(i+j)
                        for i in range(3) for j in range(3-i) for z in range(3-i-j)})
    return corners


def combined_charge(corners):
    best = 1000
    # Positions 3k,3k+1,3k+2 are the incoming arc, outgoing arc and
    # square at corner k. The extra 13th place absorbs any unused budget.
    for first, second in combinations_with_replacement(range(13), 2):
        charge = [0]*13
        charge[first] += 1
        charge[second] += 1
        cost = sum(corners[k][tuple(charge[3*k:3*k+3])] for k in range(4))
        best = min(best, cost)
    return best


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file", type=Path, nargs="?",
                   default=Path(__file__).with_name("square_corner_resource_prices.json"))
    p.add_argument("--compare", type=Path)
    args = p.parse_args()
    prices = read_prices(args.file)
    if args.compare:
        other = read_prices(args.compare)
        assert prices == other
        print("All 144 transposed corner profiles match, three exact deficits per profile.")
    for n in range(6):
        row = []
        for c in range(3):
            options = [combined_charge(attach_charges(prices,n,c,b)) for b in product((0,1),repeat=4)]
            row.append(min(options))
        real_upper = (192-min(row))//2 - 1
        residue = (-2*n*n+4*n) % 3
        rounded = real_upper - (real_upper-residue) % 3
        print(f"n = {n} mod 6, minima {row}, Q <= {rounded}")
        if n == 1:
            assert row == [116,116,116] and rounded == 35


if __name__ == "__main__":
    main()
