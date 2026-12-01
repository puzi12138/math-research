"""Independent check of the signed square-triple minimum using two-square sums."""

from collections import defaultdict
from itertools import combinations, product
from math import isqrt


def difference_roots(gap):
    """List r >= 0 such that r^2 + gap is also a square, for a positive gap."""
    for left in range(1, isqrt(gap) + 1):
        if gap % left == 0:
            right = gap // left
            if (right - left) % 2 == 0:
                yield (right - left) // 2


def search(limit):
    max_q = 6 * limit // 5
    representations = defaultdict(list)
    for left in range(isqrt(max_q // 2) + 1):
        for right in range(left, isqrt(max_q - left * left) + 1):
            a, b = left * left, right * right
            representations[a + b].append((a,) if a == b else (a, b))

    squares = {r * r for r in range(isqrt(6 * limit) + 1)}
    results = set()
    for q, ways in representations.items():
        for three_ways in combinations(ways, 3):
            for choices in product(*three_ways):
                a, b, c = sorted(choices)
                z = a + b + c - q
                if a <= z:
                    continue
                for root in difference_roots(a - z):
                    first_average = root * root
                    if first_average <= c:
                        continue
                    fifth = 2 * first_average - z
                    total, remainder = divmod(2 * q + fifth, 3)
                    if remainder or total > limit:
                        continue
                    if (first_average + b - z not in squares
                            or first_average + c - z not in squares):
                        continue

                    transformed = (z, 2 * a - z, 2 * b - z, 2 * c - z, fifth)
                    if any((total - value) % 2 for value in transformed):
                        raise ArithmeticError("Inconsistent parity")
                    solution = tuple((total - value) // 2 for value in reversed(transformed))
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
    for solution in results:
        print(f"Unique solution of total at most {limit}: {solution}")
        print("Total:", sum(solution))
