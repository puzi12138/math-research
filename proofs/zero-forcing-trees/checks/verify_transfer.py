#!/usr/bin/env python3
"""Independently audit the four-letter fort automaton and blue coefficients.

Run ``python verify_transfer.py`` from the project directory.  The script
derives all reachable safe sets of fort-projection triples directly from the
local fort condition.  It checks all four transitions from each of the six
safe sets, their advertised three equivalence classes and final acceptance.
It then calculates the three-state weighted transfer in the blue variable,
deriving local letter weights from binomial counts rather than copying the
published weight table.  Coefficients are compared with every ordinary count
in closure_counts_12.json, produced by literal vertex-by-vertex forcing.

For noncanonical spines, all ordered nonnegative leaf-count vectors of total
tree order at most --noncanonical-max-n (default 10) are separately compared
against literal forcing.  This includes (0,), (1,), (0, 0), and redundant
spine representations of the same tree.
"""

import argparse
from collections import deque
from math import comb
import json
from pathlib import Path

from verify_closure import caterpillar_types, count_sets, make_tree, weak_compositions


LETTERS = {"A": (0, 0), "B": (1, 0), "C": (0, 1), "D": (1, 1)}
O = (0, 0, 0)
P = (0, 1, 0)
Q = (0, 1, 1)
J = frozenset({(1, 0, 1), (1, 1, 1)})
LOSS = (0, 0, 1)
INITIAL = frozenset({O, P})
SAFE_CLASSES = {
    "U": frozenset({frozenset({O, P}), frozenset({O, Q})}),
    "V": frozenset({frozenset({O})}),
    "W": frozenset({frozenset({O}) | J, frozenset({O, P}) | J,
                    frozenset({O, Q}) | J}),
}
TABLE = {
    "U": {"A": "V", "B": "W", "C": "U", "D": "W"},
    "V": {"A": "V", "B": "V", "C": "U", "D": "U"},
    "W": {"A": "U", "B": "W", "C": None, "D": None},
}


def next_set(triples, letter):
    """Apply the fort condition q <= e and (q or d or p == r)."""
    e, d = LETTERS[letter]
    result = set()
    for p, q, seen in triples:
        for r in (0, 1):
            if q <= e and (q or d or p == r):
                result.add((q, r, max(seen, q)))
    if LOSS in result:
        return None
    return frozenset(result)


def discover_states():
    seen = {INITIAL}
    pending = deque([INITIAL])
    while pending:
        current = pending.popleft()
        for letter in LETTERS:
            successor = next_set(current, letter)
            if successor is not None and successor not in seen:
                seen.add(successor)
                pending.append(successor)
    return seen


def audit_table():
    seen = discover_states()
    expected = set().union(*SAFE_CLASSES.values())
    assert seen == expected, {"missing": expected - seen, "extra": seen - expected}
    classes = {state: name for name, states in SAFE_CLASSES.items() for state in states}
    for state in seen:
        name = classes[state]
        # At the right boundary, the second entry is the required virtual zero.
        accepted = not any(q == 0 and seen_nonzero for _, q, seen_nonzero in state)
        assert accepted == (name in ("U", "V")), (name, state)
        for letter in LETTERS:
            successor = next_set(state, letter)
            actual = None if successor is None else classes[successor]
            assert actual == TABLE[name][letter], (name, state, letter, actual)
    print(f"Automaton: {len(seen)} safe states, {len(seen) * len(LETTERS)} transitions checked")
    return classes


def local_weights(a):
    """Count actual cluster colorings grouped by the local letter."""
    weights = {letter: {} for letter in LETTERS}
    inverse = {value: letter for letter, value in LETTERS.items()}
    for white_leaves in range(min(a, 1) + 1):
        for blue_spine in (0, 1):
            all_white = int(blue_spine == 0 and white_leaves == a)
            letter = inverse[(all_white, white_leaves)]
            degree = blue_spine + a - white_leaves
            coefficient = comb(a, white_leaves)
            weights[letter][degree] = weights[letter].get(degree, 0) + coefficient
    return weights


def add_product(destination, first, second):
    for degree1, coefficient1 in first.items():
        for degree2, coefficient2 in second.items():
            degree = degree1 + degree2
            destination[degree] = destination.get(degree, 0) + coefficient1 * coefficient2


def transfer(leaves, classes):
    """Count successful colorings using transitions derived from triple sets."""
    representatives = {name: next(iter(states)) for name, states in SAFE_CLASSES.items()}
    polynomials = {name: {} for name in SAFE_CLASSES}
    polynomials["U"] = {0: 1}
    for a in leaves:
        weights = local_weights(a)
        following = {name: {} for name in SAFE_CLASSES}
        for source, polynomial in polynomials.items():
            for letter in LETTERS:
                successor = next_set(representatives[source], letter)
                if successor is not None:
                    add_product(following[classes[successor]], polynomial, weights[letter])
        polynomials = following
    n = len(leaves) + sum(leaves)
    return [polynomials["U"].get(k, 0) + polynomials["V"].get(k, 0)
            for k in range(n + 1)]


def canonical_leaves(record):
    if record["leaves"] is not None:
        return tuple(record["leaves"])
    return (record["n"] - 1,)


def verify_stored_counts(classes, path):
    data = json.loads(path.read_text(encoding="utf-8"))
    records = data["records"]
    for record in records:
        leaves = canonical_leaves(record)
        actual = transfer(leaves, classes)
        assert actual == record["ordinary"], (leaves, actual, record["ordinary"])
    for n in range(1, data["max_n"] + 1):
        stored = [canonical_leaves(record) for record in records if record["n"] == n]
        expected = [(n - 1,)] if n <= 2 else list(caterpillar_types(n))
        assert len(stored) == len(set(stored)) and set(stored) == set(expected), n
    print(f"Stored canonical cases: {len(records)} through n={data['max_n']}, discrepancies=0")


def verify_noncanonical(classes, max_n):
    total_types = 0
    total_subsets = 0
    for n in range(1, max_n + 1):
        types = 0
        for length in range(1, n + 1):
            for leaves in weak_compositions(n - length, length):
                adjacent = make_tree(n, leaves)
                expected, _ = count_sets(adjacent, leaves)
                actual = transfer(leaves, classes)
                assert actual == expected, (n, leaves, actual, expected)
                types += 1
        total_types += types
        total_subsets += types * (1 << n)
        print(f"n={n:2d} ordered spine representations={types:5d} "
              f"subsets={types * (1 << n):8d} discrepancies=0", flush=True)
    print(f"Ordered spine representations: {total_types}, subsets: {total_subsets}, discrepancies=0")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--counts", type=Path, default=Path("closure_counts_12.json"))
    parser.add_argument("--noncanonical-max-n", type=int, default=10)
    args = parser.parse_args()
    if args.noncanonical_max_n < 1:
        parser.error("--noncanonical-max-n must be positive")
    classes = audit_table()
    verify_stored_counts(classes, args.counts)
    verify_noncanonical(classes, args.noncanonical_max_n)


if __name__ == "__main__":
    main()
