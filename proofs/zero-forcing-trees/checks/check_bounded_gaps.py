"""Check the open-gap layers on bounded-gap caterpillars using exact integers.

Run with Python 3.10 or newer in the companion checks directory.
verify_transfer.py constructs the three-state recurrence from fort constraints.
verify_closure.py applies the ordinary color-change rule to one set at a time.
"""

from functools import lru_cache
from itertools import product
from math import comb

from verify_closure import is_forcing, make_tree
from verify_transfer import audit_table, transfer


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


@lru_cache(maxsize=None)
def gap_polynomials(q):
    """Enumerate raw blue masks, recording their number of white vertices."""
    if q == 0:
        return [0], [1]
    opened = [0] * (q + 1)
    closed = [0] * (q + 1)
    endpoint_mask = 1 | (1 << (q - 1))
    for blue in range(1 << q):
        open_coloring = not (blue & endpoint_mask) and not (blue & (blue >> 1))
        row = opened if open_coloring else closed
        row[q - blue.bit_count()] += 1
    assert closed[-1] == 0 and closed[-2] > 0
    return opened, closed[:-1]


def layers(gaps, cluster_sizes):
    m = len(cluster_sizes)
    positive = [i for i, gap in enumerate(gaps) if gap > 0]
    for bits in range(1 << len(positive)):
        open_indices = {i for bit, i in enumerate(positive) if bits & (1 << bit)}
        row = [comb(m, k) for k in range(m + 1)]
        cluster_sum = cluster_sizes[0]
        for i, gap in enumerate(gaps):
            opened, closed = gap_polynomials(gap)
            if i in open_indices:
                row = multiply(row, opened)
                cluster_sum += cluster_sizes[i + 1]
            else:
                row = multiply(row, closed)
                row = multiply(row, [1, cluster_sum])
                cluster_sum = cluster_sizes[i + 1]
        yield multiply(row, [1, cluster_sum])


def inspect_layer(row, m, degree, bound):
    assert len(row) == degree + 1 and row[-1] > 0
    first = next(i for i, value in enumerate(row) if value)
    assert all(value > 0 for value in row[first:])
    assert all(row[k] ** 2 >= row[k - 1] * row[k + 1]
               for k in range(1, degree))
    mass = sum(row)
    moment = sum(k * value for k, value in enumerate(row))
    moment2 = sum(k * k * value for k, value in enumerate(row))
    assert 7 * m * mass <= 6 * moment
    assert 2 * moment <= (2 * degree - m) * mass
    assert 4 * (mass * moment2 - moment ** 2) <= (bound ** 2 + 2) * m * mass ** 2


def spine(gaps, sizes):
    leaves = [sizes[0]]
    for gap, count in zip(gaps, sizes[1:]):
        leaves.extend([0] * gap)
        leaves.append(count)
    return leaves


def inspect_model(gaps, sizes, classes):
    m = len(sizes)
    degree = 2 * m + sum(gaps) - sum(q > 0 for q in gaps)
    total = [0] * (degree + 1)
    layer_count = 0
    for row in layers(gaps, sizes):
        inspect_layer(row, m, degree, max(gaps, default=0))
        for k, value in enumerate(row):
            total[k] += value
        layer_count += 1
    assert all(total)
    leaves = spine(gaps, sizes)
    n = len(leaves) + sum(leaves)
    expected = transfer(leaves, classes)[::-1]
    assert total + [0] * (n - degree) == expected, (gaps, sizes)
    return layer_count


def direct_check(gaps, sizes, classes):
    leaves = spine(gaps, sizes)
    n = len(leaves) + sum(leaves)
    graph = make_tree(n, leaves)
    counts = [0] * (n + 1)
    for blue in range(1 << n):
        if is_forcing(graph, blue):
            counts[blue.bit_count()] += 1
    assert counts == transfer(leaves, classes), (gaps, sizes)
    return 1 << n


def main():
    classes = audit_table()
    models = 0
    strata = 0
    for m in range(1, 5):
        for gaps in product(range(5), repeat=m - 1):
            for sizes in product((2, 3), repeat=m):
                strata += inspect_model(gaps, sizes, classes)
                models += 1
    examples = [
        ((), (3,)),
        ((0, 0), (2, 3, 2)),
        ((1, 4), (2, 2, 2)),
        ((4, 0, 1), (2, 2, 2, 2)),
    ]
    sets = sum(direct_check(gaps, sizes, classes) for gaps, sizes in examples)
    assert (models, strata, sets) == (2222, 12350, 148496)
    print(f"{models} ordered models, {strata} layers, {sets} direct initial sets.")


if __name__ == "__main__":
    main()
