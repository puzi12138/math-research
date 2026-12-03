"""Check three large witnesses directly in the grid using the neighbouring seed files.

The input masks come from the two published construction verifiers. The grid
expansion and the walk validating its induced edges are independent of them.
Only the Python standard library is used.
"""

from pathlib import Path

import verify_five_family
import verify_square_zero_three


def families():
    for base, target in ((27, 4137), (30, 4140)):
        yield verify_square_zero_three.SEEDS[base], verify_square_zero_three.BLOCKS[base], 39, 1, target
    seed = Path(__file__).with_name("seed-23-Q36.txt").read_text(encoding="ascii").splitlines()
    yield seed, verify_five_family.BLOCKS, 36, 0, 4139


def occupied_grid(seed, blocks, phase, n):
    base = len(seed)
    assert all(len(row) == base and set(row) <= {"#", "."} for row in seed)
    repeat, remainder = divmod(n - base, 6)
    assert repeat >= 0 and not remainder
    stride = n + 2
    cells = bytearray(stride * stride)
    for row in range(n):
        triplet = bytes(int((row - col - phase) % 3 != 0) for col in range(3))
        start = (row + 1) * stride + 1
        cells[start:start+n] = (triplet * (n // 3 + 1))[:n]

    def position(face, size, t, depth):
        last = size - 1
        if face == 0:
            return depth, last - t
        if face == 1:
            return t, last - depth
        if face == 2:
            return last - depth, t
        return last - t, depth

    # The four original corner squares overlap. Check both descriptions there.
    corners = {}
    for face in range(4):
        cut, first, second, *_ = blocks[face // 2]
        insertion = (first, second)[face % 2]
        assert 8 <= cut <= base - 8 and len(insertion) == 6
        masks = []
        for t in range(base):
            mask = 0
            for depth in range(8):
                i, j = position(face, base, t, depth)
                mask |= int(seed[i][j] == "#") << depth
            masks.append(mask)
        word = masks[:cut] + list(insertion) * repeat + masks[cut:]
        assert len(word) == n
        for t, mask in enumerate(word):
            for depth in range(8):
                row, col = position(face, n, t, depth)
                address = (row + 1) * stride + col + 1
                bit = (mask >> depth) & 1
                if min(t, n - 1 - t) < 8:
                    assert corners.setdefault(address, bit) == bit
                cells[address] = bit
    return stride, cells


def certify(grid, n, residual):
    stride, cells = grid
    occupied = cells.count(1)
    assert 3 * occupied == 2 * n * n - 4 * n + residual
    start = None
    for p in range(stride + 1, len(cells) - stride):
        if cells[p] and cells[p-1] + cells[p+1] + cells[p-stride] + cells[p+stride] == 1:
            start = p
            break
    assert start is not None

    current, previous, length = start, -1, 0
    while True:
        assert cells[current] == 1
        cells[current] = 2
        length += 1
        following = None
        for neighbor in (current-1, current+1, current-stride, current+stride):
            if cells[neighbor] and neighbor != previous:
                assert following is None and cells[neighbor] == 1
                following = neighbor
        if following is None:
            break
        previous, current = current, following
    assert length == occupied
    return occupied


if __name__ == "__main__":
    for seed, blocks, residual, phase, target in families():
        for n in (len(seed), len(seed) + 6, target):
            size = certify(occupied_grid(seed, blocks, phase, n), n, residual)
            print(f"n={n}, length={size}, residual={residual}", flush=True)
