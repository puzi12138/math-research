"""Compare every block-shape weight with direct consecutive-pattern enumeration."""

from collections import Counter
from itertools import permutations
from math import comb, prod


def block_shapes(length):
    if length == 0:
        yield ()
    for size in (1, 2):
        if size <= length:
            for rest in block_shapes(length - size):
                yield (size, *rest)


def shape_weight(shape):
    groups = [0]
    for size in shape:
        if size == 1:
            groups.append(0)
        else:
            groups[-1] += 1

    processed_pairs = 0
    factors = []
    for group, pairs in enumerate(groups):
        length_before_singleton = 2 * processed_pairs + max(group - 1, 0)
        factors.append(comb(length_before_singleton + pairs, pairs))
        processed_pairs += pairs
    return prod(factors)


def count_directly(length):
    counts = Counter()
    for word in permutations(range(length)):
        if any(not (b < a < c or c < a < b or c < b < a)
               for a, b, c in zip(word, word[1:], word[2:])):
            continue
        cuts = [0]
        cuts.extend(i for i in range(1, length) if word[i - 1] > word[i])
        cuts.append(length)
        shape = tuple(right - left for left, right in zip(cuts, cuts[1:]))
        counts[shape] += 1
    return counts


if __name__ == "__main__":
    print("length,shapes,permutations", flush=True)
    for n in range(1, 11):
        direct = count_directly(n)
        predicted = {shape: shape_weight(shape) for shape in block_shapes(n)}
        assert direct == predicted, n
        print(f"{n},{len(predicted)},{sum(predicted.values())}", flush=True)
