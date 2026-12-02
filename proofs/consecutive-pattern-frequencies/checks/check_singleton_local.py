"""Reproduce the singleton local limit table from exact permutation counts.

Run from the checks directory with Python 3:
    python -B check_singleton_local.py
    python -B check_singleton_local.py --sizes 30 99 100

The two neighboring count modules and this script use the standard library.
"""

from argparse import ArgumentParser
from math import exp, log, pi, sqrt

from check_singleton_fluctuations import positive_w
from check_singleton_leading import by_last_ranks, by_suffix


def local_error(row, n, total, center, scale):
    """Find the largest absolute error on the full lattice of parity n."""
    first = n % 2
    assert first <= center <= n
    # Beyond the first exterior lattice point on either side the density falls.
    largest = 0.0
    for s in range(first - 2, n + 3, 2):
        z = (s - center) / scale
        density = exp(-0.5 * z * z) / sqrt(2 * pi)
        scaled_mass = (row.get(s, 0) / total) * scale / 2
        largest = max(largest, abs(scaled_mass - density))
    return largest


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--sizes", nargs="+", type=int, default=[30, 50, 99, 100, 199, 200, 299, 300]
    )
    sizes = parser.parse_args().sizes
    if min(sizes) < 3:
        parser.error("each requested length must be at least 3")

    rows = by_suffix(max(30, max(sizes)))
    for n, row in by_last_ranks(30).items():
        assert rows[n] == row, f"count recurrences differ at length {n}"
    print("All singleton counts agree for lengths 2 through 30.")
    print("   n   explicit center/scale      true mean/sd")

    for n in sorted(set(sizes)):
        row = rows[n]
        assert set(row) == set(range(n % 2, n + 1, 2))
        total = sum(row.values())
        first = sum(s * count for s, count in row.items())
        second = sum(s * s * count for s, count in row.items())
        mean = first / total
        sd = sqrt((second * total - first * first) / (total * total))
        explicit = local_error(row, n, total, n / positive_w(2 * n), sqrt(2 * n) / log(n))
        actual = local_error(row, n, total, mean, sd)
        print(f"{n:4} {explicit:22.10f} {actual:17.10f}")


if __name__ == "__main__":
    main()
