"""Find all sets of five distinct integers with square triple sums and sum <= 306618.

Run: python verify_square_triples.py
Python 3.9+, standard library. Negative integers and the square 0 are allowed.
Original puzzle: https://erich-friedman.github.io/mathmagic/1010.html

Write the five integers as x1 < x2 < x3 < u < v; let gap = v-u.
Set t^2 = x1+x2+x3, and let a < b < c be the three sums of u with
two of x1,x2,x3. Then t^2 < a. Each of a,b,c and a+gap,b+gap,c+gap
is a square. Adding a,b,c shows 3u = a+b+c-2t^2. Hence total S obeys
    3S = 3*gap + 2*(a+b+c) - t^2.
In particular S > gap and 3S > 2c. This bounds the square pairs even
without imposing any lower bound on the individual integers. All ten
triple sums add up to 6S, so each is a square at most 6S.

Enumerate square pairs at each gap, select three lower squares a,b,c,
and try each t >= 0 with t^2 < a. The displayed identity determines u.
Then x1 = t^2+u-c, x2 = t^2+u-b, x3 = t^2+u-a, and v = u+gap.
The three remaining triple sums are a+b+gap-t^2, a+c+gap-t^2, and
b+c+gap-t^2. Their square tests complete the enumeration.
"""

from collections import defaultdict
from itertools import combinations
from math import isqrt


def search(limit):
    lower_squares = defaultdict(list)
    for root in range(1, isqrt(3 * limit // 2) + 1):
        square = root * root
        for higher in range(root + 1, isqrt(square + limit) + 1):
            lower_squares[higher * higher - square].append(square)

    squares = {r * r for r in range(isqrt(6 * limit) + 1)}
    results = set()
    for gap, values in lower_squares.items():
        for a, b, c in combinations(values, 3):
            if 3 * gap + a + 2 * b + 2 * c >= 3 * limit:
                # t^2 < a, so 3*S is strictly larger than this lower bound.
                continue
            for t in range(isqrt(a)):
                t2 = t * t
                u, remainder = divmod(a + b + c - 2 * t2, 3)
                total = t2 + 2 * u + gap
                if remainder or total > limit:
                    continue
                shift = gap - t2
                if not (a + b + shift in squares and a + c + shift in squares
                        and b + c + shift in squares):
                    continue
                solution = (t2 + u - c, t2 + u - b, t2 + u - a, u, u + gap)
                if (sum(solution) != total or sorted(set(solution)) != list(solution)
                        or not all(sum(triple) in squares for triple in combinations(solution, 3))):
                    raise ArithmeticError("Invalid reconstruction")
                results.add(solution)
    return sorted(results)


if __name__ == "__main__":
    limit = 306_618
    results = search(limit)
    if results != [(-126789, 36507, 91182, 108507, 197211)]:
        raise ArithmeticError(f"Unexpected solutions: {results}")
    print("All solutions of total at most", limit)
    for solution in results:
        print("Integers:", solution)
        print("Total:", sum(solution))
        print("Square roots:", [isqrt(sum(triple)) for triple in combinations(solution, 3)])
