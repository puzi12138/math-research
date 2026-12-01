#!/usr/bin/env python3
"""Verify the unique filling of a six-slot digit equation."""

from __future__ import annotations

from itertools import product


def solutions() -> list[tuple[int, int, int, int, int, int]]:
    """Find all a**(10*b+c-d) = 10*e+f using three distinct digits."""
    results = []
    digits = range(10)
    for a, b, c, d in product(digits, range(1, 10), digits, digits):
        exponent = 10 * b + c - d
        value = a**exponent
        if 10 <= value <= 99:
            e, f = divmod(value, 10)
            if len({a, b, c, d, e, f}) == 3:
                results.append((a, b, c, d, e, f))
    return results


def main() -> None:
    fillings = solutions()
    if fillings != [(9, 1, 1, 9, 8, 1)]:
        raise ArithmeticError(f"Unexpected fillings: {fillings}")
    a, b, c, d, e, f = fillings[0]
    print(f"Unique filling: {a}^({b}{c}-{d}) = {e}{f}")


if __name__ == "__main__":
    main()
