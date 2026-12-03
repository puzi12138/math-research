"""Check the two-arm corner replacement, onset arithmetic, and full odd-square snakes."""

from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
import sys


OLD = (56, 40, 24, 7, 5, 3, 0)
NEW = (63, 33, 31, 0, 7, 1, 1)
COLLAR = {(0, 7), (1, 6), (3, 4), (4, 3), (6, 1)}
CUT = {(i, j) for i in range(7) for j in range(7 - i)}
EXPECTED = {((1, 6), (3, 4)), ((4, 3), (6, 1))}


def sites(masks):
    return {(i, j) for i, j in CUT if masks[i] >> j & 1}


def neighbours(cell):
    i, j = cell
    return {(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)}


def components(cells):
    unseen = set(cells)
    while unseen:
        todo = [unseen.pop()]
        part = set(todo)
        for v in todo:
            extra = unseen & neighbours(v)
            part.update(extra)
            todo.extend(extra)
            unseen.difference_update(extra)
        yield part


def check_local(masks, lengths):
    cells = sites(masks)
    matching = {}
    for part in components(cells):
        assert all(len(neighbours(v) & (cells | COLLAR)) == 2 for v in part)
        exits = sorted(w for v in part for w in neighbours(v) & COLLAR)
        assert len(exits) == 2
        matching[tuple(exits)] = len(part)
    assert set(matching) == EXPECTED
    assert [matching[k] for k in sorted(matching)] == lengths


def check_arithmetic():
    for residue, first, offset, Q, K in (
            (1, 139, 0, 23, 128), (3, 183, -2, 15, 136), (5, 113, 2, 27, 132)):
        assert first % 6 == residue
        delta = 42 - Q
        # With endpoints near the boundary they cannot spoil any of these deep rings.
        last_near = 3 + 6 * (delta // 2)
        assert (first - 1) // 2 >= last_near + 10
        # With both endpoints in the core there is no boundary degree deficit.
        delta_core = 35 - Q
        last_deep = 8 + 6 * (delta_core // 2)
        assert (first - 1) // 2 >= last_deep + 10
        rest = 35 - Q - 14
        if rest >= 0:
            assert residue == 3 and rest == 6
            assert (first - 29) // 8 > 3 * rest
            assert first - 20 > 20 * rest
            assert 95 - K // 2 - 14 < Q
        for n in range(first, first + 72, 6):
            q = n // 3
            B = 2 * q * (2 * n - 3 * q - 2) + 5
            violation = B + offset + 2
            assert violation % 4 == 3
            assert 3 * violation - 2 * n * n + 4 * n == Q


def check_board(n, old):
    N = n - 1
    half = N // 2
    root = (half, half)
    rotate = lambda p: (N - p[0], N - p[1])
    seed = old.joined(n, half, old.cycle(n, old.arm(n)), True)
    assert seed & CUT == sites(OLD)
    assert {p for p in seed if sum(p) == 7} == COLLAR
    delta = sites(OLD) ^ sites(NEW)
    updated = seed ^ delta ^ {rotate(p) for p in delta}
    q = n // 3
    B = 2 * q * (2 * n - 3 * q - 2) + 5
    assert len(updated) == len(seed) + 8 == B + {1: 0, 3: -2, 5: 2}[n % 6]
    assert updated == {rotate(p) for p in updated}
    assert len(list(components(updated))) == 1
    degree = {p: len(neighbours(p) & updated) for p in updated}
    assert Counter(degree.values()) == {2: len(updated) - 2, 1: 2}
    assert degree[root] == 2
    assert {p for p, k in degree.items() if k == 1} == {(half - 2, half), (half + 2, half)}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=119)
    parser.add_argument("--certificates", type=Path,
                        help="directory containing verify_square_symmetric_centres.py")
    args = parser.parse_args()
    if args.limit < 17:
        parser.error("--limit must be at least 17")
    here = Path(__file__).resolve().parent
    directory = args.certificates if args.certificates else here
    required = ("verify_square_symmetric_centres.py",)
    if all((directory / filename).is_file() for filename in required):
        sys.path.insert(0, str(directory))
    elif not args.certificates and (here / "grid-snakes-count-certificates.zip").is_file():
        sys.path.insert(0, str(here / "grid-snakes-count-certificates.zip"))
    else:
        parser.error("place the downloaded certificate modules beside this file or use --certificates")

    import verify_square_symmetric_centres as old

    check_local(OLD, [7, 7])
    check_local(NEW, [13, 5])
    check_arithmetic()
    for n in range(17, args.limit + 1, 2):
        check_board(n, old)
    print("Both attachments are preserved. Local orders 7 + 7 become 13 + 5.")
    print("All full odd boards from 17 through", args.limit, "passed degree, length, and connectivity.")
    print("First covered sides on residues 1, 3, 5 modulo 6 are 139, 183, 113.")


if __name__ == "__main__":
    main()
