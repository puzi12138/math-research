"""Exact first-gap certificate for supports {0, r, m, 2m} after gcd reduction.

Python 3.9 or later, standard library only. The accompanying proof reduces the
finite part to 3 <= r <= 5, r < m <= 12, gcd(r,m) = 1, and r*m < N <= 84*m.
Use --extended to repeat the same exact check up to m=43.
At T = 1000 a putative minimal polynomial has absolute value > (T-1)*(T-3).
It would divide each of the three integer predecessors at the first gap N.
"""
from argparse import ArgumentParser
from math import gcd

T = 1000
DIVISOR_BOUND = (T - 1) * (T - 3)


def reference_quotient(r, m, end):
    """Evaluate the first end+1 formal quotient coefficients at T."""
    exceptional = {j * m for j in range(3, r)}
    inverse = pow(m, -1, r)
    values = []
    for n in range(end + 1):
        # n = j*m mod r with 0 <= j < r. Membership in <r,m> is n >= j*m.
        j = (n * inverse) % r
        value = int(n >= j * m and n not in exceptional)
        if n >= r:
            value -= T * values[n - r]
        if n >= m:
            value -= values[n - m]
        if n >= 2 * m:
            value -= values[n - 2 * m]
        values.append(value)
    return values


def verify(r, m):
    end = 84 * m
    values = reference_quotient(r, m, end)
    largest = 0
    for n in range(r * m + 1, end + 1):
        common = gcd(values[n - r], values[n - m], values[n - 2 * m])
        if common == 0 or common > DIVISOR_BOUND:
            raise ArithmeticError(f"Unresolved first gap at r={r}, m={m}, n={n}")
        largest = max(largest, common)
    return end - r * m, largest


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--extended", action="store_true", help="check denominators up to 43")
    largest_m = 43 if parser.parse_args().extended else 12
    print(f"Evaluation T={T}; lower bound for a putative divisor is > {DIVISOR_BOUND}")
    total = 0
    for r in (3, 4, 5):
        checked = 0
        largest = 0
        for m in range(r + 1, largest_m + 1):
            if gcd(r, m) != 1:
                continue
            count, local_max = verify(r, m)
            checked += count
            largest = max(largest, local_max)
            if (r, m) == (3, 7):
                print(f"r=3 m=7: {count} indices (22 through 588); largest gcd={local_max}")
        print(f"r={r}: {checked} indices; largest gcd={largest}")
        total += checked
    print(f"Total: {total} indices; zero unresolved")


if __name__ == "__main__":
    main()
