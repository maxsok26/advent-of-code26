"""Day 11, part 2: how many starting integers make the program end at 2026?

Track blocks (low, high, count): every integer y in low..high (inclusive)
is reached from exactly `count` different starting integers.
"""
import sys
from pathlib import Path

INF = float("inf")
TARGET = 2026


def parse_line(line):
    """Return (sign, offset, condition), meaning acc = sign * acc + offset."""
    target, expression = line.split(" = ")
    assert target == "acc", f"Unexpected line format: {line}"

    condition = None
    if " if " in expression:
        expression, text = expression.split(" if ")
        name, operator, value = text.split()
        assert name == "acc" and operator in ("<", ">"), f"Unsupported condition: {line}"
        condition = operator, int(value)

    left, operator, right = expression.split()
    if left == "acc" and operator == "+":
        return 1, int(right), condition
    if right == "acc" and operator == "-":
        return -1, int(left), condition
    raise ValueError(f"Unsupported expression: {line}")


def split_blocks(blocks, condition):
    """Cut the blocks into (those meeting the condition, the rest)."""
    if condition is None:
        return blocks, []

    operator, value = condition
    # First integer of the right-hand side of the cut.
    cut = value if operator == "<" else value + 1

    left, right = [], []
    for low, high, count in blocks:
        if low < cut:
            left.append((low, min(high, cut - 1), count))
        if high >= cut:
            right.append((max(low, cut), high, count))

    return (left, right) if operator == "<" else (right, left)


def move_block(block, sign, offset):
    """Shift a block, or flip it (which swaps its ends). The count is unchanged."""
    low, high, count = block
    if sign == 1:
        return low + offset, high + offset, count
    return offset - high, offset - low, count


def add_overlaps(blocks):
    """Turn possibly overlapping blocks into disjoint ones, adding the counts."""
    # Record how the count changes at each edge, then sweep left to right.
    changes = {}
    for low, high, count in blocks:
        changes[low] = changes.get(low, 0) + count
        changes[high + 1] = changes.get(high + 1, 0) - count

    edges = sorted(edge for edge, change in changes.items() if change != 0)
    result = []
    count = 0
    for edge, next_edge in zip(edges, edges[1:]):
        count += changes[edge]
        if count > 0:
            result.append((edge, next_edge - 1, count))
    return result


def count_starts(lines, target=TARGET):
    blocks = [(-INF, INF, 1)]
    for line in lines:
        if line:
            sign, offset, condition = parse_line(line)
            moving, staying = split_blocks(blocks, condition)
            moved = [move_block(block, sign, offset) for block in moving]
            blocks = add_overlaps(moved + staying)

    return sum(count for low, high, count in blocks if low <= target <= high)


if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "day11.txt"
    print(count_starts(Path(filename).read_text().splitlines()))
