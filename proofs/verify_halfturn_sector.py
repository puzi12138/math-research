"""Check the cap, clock parity, and exact integer spectrum for half-turn snakes."""

import argparse
from collections import Counter
from pathlib import Path
import sys


def check_cap(n, t):
    N = n - 1

    def inside(i, j):
        return j >= t and i <= N - t and j - i >= t - 7

    crossings = set()
    for i in range(n):
        for j in range(n):
            for a, b in ((i + 1, j), (i, j + 1)):
                if a < n and b < n and inside(i, j) != inside(a, b):
                    crossings.add(((i, j), (a, b)))
    frame = {((y, t - 1), (y, t)) for y in range(7)}
    frame |= {((N - t, N - y), (N - t + 1, N - y)) for y in range(7)}
    assert len(frame) == 14 and frame <= crossings
    for edge in crossings - frame:
        assert all(7 <= i <= N - 7 and 7 <= j <= N - 7 for i, j in edge)
        assert sorted(j - i for i, j in edge) == [t - 8, t - 7]
        if t % 3 in (1, 2):
            assert any((j - i) % 3 == 0 for i, j in edge)


def check_sector():
    from verify_square_period_six import recurrent_sides, sector_graph
    from verify_sector_spectrum import anchors, first_dependence, lift, multiplicities, six_step

    graph = sector_graph(recurrent_sides())
    labels, _ = anchors(graph)
    blocks = six_step(graph)
    counts = Counter()
    factors = Counter()
    for state, moves in graph.items():
        if not moves:
            continue
        phase, u, v = state
        ports = sum((a & b & 127).bit_count() for a, b in (u, v))
        offset = (labels[u] - labels[v]) % 6
        counts[offset, ports] += 1
        assert offset == 3 * (ports % 2)
        for target, _ in moves:
            for (a, b), (bb, c) in zip(state[1:], target[1:]):
                assert b == bb
                contact = (b >> 6) == 3
                assert contact == (phase == 2)
                left = (a & b & 127).bit_count()
                right = (b & c & 127).bit_count()
                assert (left + right + contact) % 2 == 0
        if offset == 0:
            start, lifted = lift(state, blocks)
            factors[multiplicities(first_dependence(lifted, start))] += 1
    assert counts == {(0, 2): 3, (0, 4): 166, (0, 6): 36, (3, 3): 40, (3, 5): 124}
    assert factors == {
        (1, 0, 1, 0): 84,
        (2, 0, 2, 0): 62,
        (3, 0, 2, 0): 28,
        (2, 0, 1, 0): 18,
        (1, 0, 2, 0): 10,
        (2, 0, 0, 0): 3,
    }
    print("Moving starts by (clock offset, number of ports):", sorted(counts.items()))
    print("Even starts by exponents of t, t-4, Q, R:", sorted(factors.items()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificates", type=Path,
                        help="directory containing verify_square_period_six.py and verify_sector_spectrum.py")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    directory = args.certificates if args.certificates else here
    required = ("verify_square_period_six.py", "verify_sector_spectrum.py")
    if all((directory / filename).is_file() for filename in required):
        sys.path.insert(0, str(directory))
    elif not args.certificates and (here / "grid-snakes-count-certificates.zip").is_file():
        sys.path.insert(0, str(here / "grid-snakes-count-certificates.zip"))
    else:
        parser.error("place the downloaded certificate modules beside this file or use --certificates")

    for n in (31, 42, 67, 96):
        for t in range(12, n - 12):
            check_cap(n, t)
    print("Physical cap edges checked for all eligible cuts in sides 31, 42, 67 and 96.")
    check_sector()


if __name__ == "__main__":
    main()
