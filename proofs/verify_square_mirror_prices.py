"""Extract the diagonal-reflection corner prices from square_phase_dual.xz.

Usage: python verify_square_mirror_prices.py [output.bin] [square_phase_dual.xz]
The binary can be passed directly to verify_square_mirror_corner.cs.
Only the Python standard library is required.
"""

from itertools import product
import lzma
from pathlib import Path
import sys


def extract(prices):
    keys = tuple(product(range(2), (-1, 1), range(6), range(3)))
    # An axis corner has slope +1 and intercept 0 in outgoing coordinates.
    # Both label residues are 2 mod 3. The incoming side has slope -1.
    selected_columns = tuple(
        sorted(keys.index((direction, slope, label, deficit))
               for label in (2, 5) for deficit in range(3))
        for direction, slope in ((0, -1), (1, 1))
    )
    result = bytearray([120]) * 131072
    data = memoryview(prices).cast('b')
    row = 0
    for previous in range(256):
        for current in range(256):
            shared = previous & current
            if shared & (shared >> 1):
                continue
            code = 256 * previous + current
            for direction, columns in enumerate(selected_columns):
                value = min(data[72 * row + k] for k in columns)
                result[65536 * direction + code] = value % 256
            row += 1
    assert row == 44631 and len(data) == 72 * row
    return result


if __name__ == '__main__':
    directory = Path(__file__).resolve().parent
    output = Path(sys.argv[1]) if len(sys.argv) >= 2 else directory / 'mirror_corner_prices.bin'
    source = Path(sys.argv[2]) if len(sys.argv) >= 3 else directory / 'square_phase_dual.xz'
    output.write_bytes(extract(lzma.decompress(source.read_bytes())))
    print('Extracted both diagonal-corner prices for 44,631 valid states.')
