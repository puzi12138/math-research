#!/usr/bin/env python3
"""Exact certificate for repeated four-vertex gaps.

For m=3,4,5 hubs, four bare spine vertices separate consecutive hubs.  Each
hub has 2+u_i attached leaves, with u_i >= 0.  The script expands the
ultra-log-concavity differences as polynomials in the u_i and checks that
every coefficient is positive.  It also compares the recurrence with a
direct forcing enumeration for the smallest three-hub example.

Requires SymPy.  Run with Python 3.9 or later.
"""

from itertools import product

import sympy as sp


EXPECTED_TERMS = {
    3: [19, 44] + [54] * 10,
    4: [31, 106, 172] + [189] * 14,
    5: [46, 221, 472, 622] + [648] * 18,
}


def symbolic_polynomial(hubs):
    """Return Q(y), variables u_i, and the total number of vertices."""
    y = sp.Symbol("y")
    variables = sp.symbols(f"u0:{hubs}")
    leaves = [2 + u for u in variables]
    all_gap = (1 + y) ** 4
    open_gap = y**3 * (y + 2)
    closed_gap = all_gap - open_gap

    no_mark = sp.Integer(1)
    one_mark = leaves[0] * y
    for leaf_count in leaves[1:]:
        next_no_mark = sp.expand(all_gap * no_mark + closed_gap * one_mark)
        next_one_mark = sp.expand(
            leaf_count * y * next_no_mark + open_gap * one_mark
        )
        no_mark, one_mark = next_no_mark, next_one_mark

    polynomial = sp.Poly(
        sp.expand((1 + y) ** hubs * (no_mark + one_mark)), y
    )
    total_vertices = sum(leaves) + 5 * hubs - 4
    return y, variables, polynomial, total_vertices


def certify(hubs):
    """Check every normalized log-concavity difference symbolically."""
    _y, variables, polynomial, total_vertices = symbolic_polynomial(hubs)
    assert polynomial.degree() == 5 * hubs - 3
    term_counts = []
    for k in range(1, polynomial.degree() + 1):
        q_k = polynomial.nth(k)
        q_prev = polynomial.nth(k - 1)
        q_next = polynomial.nth(k + 1)
        difference = sp.expand(
            k * (total_vertices - k) * q_k**2
            - (k + 1) * (total_vertices - k + 1) * q_prev * q_next
        )
        certificate = sp.Poly(difference, *variables, domain=sp.ZZ)
        coefficients = certificate.coeffs()
        assert coefficients and min(coefficients) > 0, (hubs, k)
        term_counts.append(len(coefficients))
    assert term_counts == EXPECTED_TERMS[hubs], (hubs, term_counts)
    print(f"{hubs} hubs: {term_counts}")


def direct_forcing_counts(leaves):
    """Count successful initial blue sets by size on a labeled chain."""
    spine = []
    for i, leaf_count in enumerate(leaves):
        if i:
            spine.extend([0] * 4)
        spine.append(leaf_count)
    n = len(spine) + sum(spine)
    adjacency = [0] * n

    def edge(left, right):
        adjacency[left] |= 1 << right
        adjacency[right] |= 1 << left

    for i in range(len(spine) - 1):
        edge(i, i + 1)
    next_vertex = len(spine)
    for i, leaf_count in enumerate(spine):
        for _ in range(leaf_count):
            edge(i, next_vertex)
            next_vertex += 1

    counts = [0] * (n + 1)
    full = (1 << n) - 1
    for initial in range(1 << n):
        blue = initial
        while blue != full:
            white = full ^ blue
            candidates = blue
            while candidates:
                bit = candidates & -candidates
                vertex = bit.bit_length() - 1
                neighbors = adjacency[vertex] & white
                if neighbors and not neighbors & (neighbors - 1):
                    blue |= neighbors
                    break
                candidates ^= bit
            else:
                break
        if blue == full:
            counts[initial.bit_count()] += 1
    return counts


def recurrence_counts(leaves):
    """Evaluate (1+y)^m(A_m+B_m) at the supplied leaf sizes."""
    y = sp.Symbol("y")
    all_gap = (1 + y) ** 4
    open_gap = y**3 * (y + 2)
    closed_gap = all_gap - open_gap
    no_mark = sp.Integer(1)
    one_mark = leaves[0] * y
    for leaf_count in leaves[1:]:
        no_mark, one_mark = (
            sp.expand(all_gap * no_mark + closed_gap * one_mark),
            sp.expand(leaf_count * y *
                      (all_gap * no_mark + closed_gap * one_mark)
                      + open_gap * one_mark),
        )
    polynomial = sp.Poly(sp.expand((1 + y) ** len(leaves) *
                                   (no_mark + one_mark)), y)
    n = len(leaves) + 4 * (len(leaves) - 1) + sum(leaves)
    return [int(polynomial.nth(k)) for k in range(n + 1)]


def main():
    for hubs in (3, 4, 5):
        certify(hubs)

    leaves = [2, 2, 2]
    blue_counts = direct_forcing_counts(leaves)
    assert recurrence_counts(leaves) == list(reversed(blue_counts))
    expected = [1, 17, 133, 635, 2068, 4846, 8362, 10654,
                9857, 6373, 2693, 659, 70, 0, 0, 0, 0, 0]
    assert list(reversed(blue_counts)) == expected
    print("Direct 17-vertex enumeration passed.")
    print("All symbolic and direct checks passed.")


if __name__ == "__main__":
    main()
