"""Verify the reduced four-color profiles with at most fourteen leaves.

The ordered color weights are x, x+y, x+y+z, x+y+z+t. Both partition
functions are homogeneous of degree n, so setting x=1 preserves each
coefficient when the three remaining exponents are recorded.

For b=n+1 and a power of 256 called B, substitute y=B, z=B**b and
t=B**(b*b). The exponent of B encodes all three exponents without
collision. At y=z=t=1 every coefficient is at most 16**n, since there are
at most 4**n colorings and every weight is at most 4. Choose B>16**n
so that neither partition function has a carry between coefficients.
"""

from math import gcd


def double_spider(d: int, m: int, k: int) -> list[list[int]]:
    """Build a bridge with m two-edge arms and k (4-d)-edge arms."""
    n = 1 + d + 2 * m + (4 - d) * k
    children = [[] for _ in range(n)]
    for vertex in range(d):
        children[vertex].append(vertex + 1)

    next_vertex = d + 1
    for center, arm_count, arm_length in ((0, m, 2), (d, k, 4 - d)):
        for _ in range(arm_count):
            parent = center
            for _ in range(arm_length):
                children[parent].append(next_vertex)
                parent = next_vertex
                next_vertex += 1
    assert next_vertex == n
    return children


def partition(children: list[list[int]], weights: tuple[int, ...]) -> int:
    """Evaluate the partition function by rooting the tree at vertex zero."""
    messages: list[list[int]] = [[] for _ in children]
    for vertex in range(len(children) - 1, -1, -1):
        values = list(weights)
        for child_vertex in children[vertex]:
            child = messages[child_vertex]
            total = sum(child)
            values = [value * (total - child[i]) for i, value in enumerate(values)]
        messages[vertex] = values
    return sum(messages[0])


def check(d: int, m: int, k: int) -> tuple[int, int, int]:
    tree = double_spider(d, m, k)
    n = len(tree)
    path = [[vertex + 1] for vertex in range(n - 1)] + [[]]
    stride = n + 1
    digit_bytes = (4 * n) // 8 + 1
    y, z, t = (1 << (8 * digit_bytes * place) for place in (1, stride, stride**2))
    weights = (1, 1 + y, 1 + y + z, 1 + y + z + t)
    size = digit_bytes * (n * stride**2 + 1)
    tree_digits = memoryview(partition(tree, weights).to_bytes(size, "little"))
    path_digits = memoryview(partition(path, weights).to_bytes(size, "little"))

    def difference(a_y: int, a_z: int, a_t: int) -> int:
        start = digit_bytes * (a_y + stride * a_z + stride**2 * a_t)
        end = start + digit_bytes
        return int.from_bytes(tree_digits[start:end], "little") - int.from_bytes(
            path_digits[start:end], "little"
        )

    for a_t in range(n + 1):
        for a_z in range(n - a_t + 1):
            for a_y in range(n - a_t - a_z + 1):
                coefficient = difference(a_y, a_z, a_t)
                if coefficient < 0:
                    raise ValueError(
                        f"Profile {(d, m, k)} has coefficient {coefficient} "
                        f"at gap exponents {(a_y, a_z, a_t)}."
                    )

    pure_gaps = (difference(2, 0, 0), difference(0, 2, 0), difference(0, 0, 2))
    if any(coefficient <= 0 for coefficient in pure_gaps):
        raise ValueError(f"Profile {(d, m, k)} has pure quadratic coefficients {pure_gaps}.")
    return pure_gaps


def main() -> None:
    counts = [
        (m, k)
        for k in range(3, 11, 2)
        for m in range(4, 15 - k)
        if gcd(m, k) == 1
    ]
    all_coefficients = []
    for d in (1, 3):
        coefficients = [check(d, m, k) for m, k in counts]
        minimum = tuple(map(min, zip(*coefficients)))
        print(f"d={d}, profiles={len(coefficients)}, minimum pure-gap coefficients={minimum}")
        all_coefficients.extend(coefficients)
    minimum = tuple(map(min, zip(*all_coefficients)))
    print(f"total profiles={len(all_coefficients)}, minimum pure-gap coefficients={minimum}")


if __name__ == "__main__":
    main()
