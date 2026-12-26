"""Shortest common instruction string for N robots: BFS on packed states.

Each state (the positions of all robots) is one 64-bit integer, and each BFS
layer is a sorted NumPy array of those integers.

Usage:  python3 day10_numpy.py [input file]     (default: day10.txt next to this script)
"""
import sys
import time
from pathlib import Path

import numpy as np

MOVES = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}
BLOCK = 4_000_000       # states handled at once; lower it to use less memory


def step(maze, pos, d):
    r, c = pos[0] + d[0], pos[1] + d[1]
    if 0 <= r < len(maze) and 0 <= c < len(maze[0]) and maze[r][c] != '#':
        return (r, c)
    return pos                      # blocked: this robot stays put


def numberCells(maze, start):
    """Number the cells one robot can reach: 0, 1, 2, ... (the start is 0)."""
    ids, cells = {start: 0}, [start]
    for p in cells:                 # cells grows while we loop over it
        for d in MOVES.values():
            n = step(maze, p, d)
            if n not in ids:
                ids[n] = len(cells)
                cells.append(n)
    return ids, cells


def blocks(states):
    for k in range(0, len(states), BLOCK):
        yield states[k:k + BLOCK]


def sortedUnique(a):
    a.sort()
    keep = np.ones(len(a), dtype=bool)
    keep[1:] = a[1:] != a[:-1]
    return a[keep]


def contains(sorted_array, values):
    """For each value: is it in sorted_array?"""
    k = np.searchsorted(sorted_array, values)
    k[k == len(sorted_array)] = 0
    return sorted_array[k] == values


class Packer:
    """Converts states to integers and moves whole arrays of them at once."""

    def __init__(self, maze, starts):
        self.numbering = [numberCells(maze, s) for s in starts]
        most_cells = max(len(cells) for _, cells in self.numbering)
        self.bits = max(1, (most_cells - 1).bit_length())
        if self.bits * len(starts) > 64:
            raise ValueError(f"{len(starts)} robots x {self.bits} bits do not fit in 64 bits")
        self.mask = np.uint64((1 << self.bits) - 1)
        # tables[move][i][cell number] = new cell number, already shifted into robot i's bits
        self.tables = {
            name: [np.array([ids[step(maze, p, d)] << (self.bits * i) for p in cells], dtype=np.uint64)
                   for i, (ids, cells) in enumerate(self.numbering)]
            for name, d in MOVES.items()
        }

    def pack(self, positions):
        """One integer for all robots, or None if a robot can never be at its position."""
        code = 0
        for i, p in enumerate(positions):
            ids = self.numbering[i][0]
            if p not in ids:
                return None
            code |= ids[p] << (self.bits * i)
        return np.uint64(code)

    def move(self, states, name):
        out = np.zeros(len(states), dtype=np.uint64)
        for i, table in enumerate(self.tables[name]):
            cell = (states >> np.uint64(self.bits * i)) & self.mask
            out |= table[cell.astype(np.intp)]
        return out


def findPredecessor(packer, layer, target):
    """A (move, state) with state in layer that leads to target, or None."""
    for b in blocks(layer):
        for name in MOVES:
            hit = np.flatnonzero(packer.move(b, name) == target)
            if len(hit):
                return name, b[hit[0]]
    return None


def nextLayer(packer, layers):
    """All states first reached one instruction after the last layer."""
    last = layers[-1]
    older = np.sort(np.concatenate(layers[:-1])) if len(layers) > 1 else last
    parts = []
    for b in blocks(last):
        a = sortedUnique(np.concatenate([packer.move(b, name) for name in MOVES]))
        parts.append(a[~contains(older, a) & ~contains(last, a)])
    del older
    return sortedUnique(np.concatenate(parts))


def solve(maze, starts, shelters):
    packer = Packer(maze, starts)
    start, goal = packer.pack(starts), packer.pack(shelters)
    if goal is None:
        return None                 # a shelter is walled off from its robot
    if start == goal:
        return ''

    layers = [np.array([start], dtype=np.uint64)]       # layers[k]: states needing exactly k moves
    while len(layers[-1]):
        # Look for the goal before building the next layer, so the biggest one is never stored
        found = findPredecessor(packer, layers[-1], goal)
        if found:
            # Walk back through the layers to recover the instructions
            path = [found[0]]
            for layer in reversed(layers[:-1]):
                found = findPredecessor(packer, layer, found[1])
                path.append(found[0])
            return ''.join(reversed(path))
        layers.append(nextLayer(packer, layers))
        if len(layers[-1]) > 1_000_000:
            print(f"  depth {len(layers) - 1}: {len(layers[-1]):,} new states, "
                  f"{sum(map(len, layers)):,} in total", flush=True)
    return None                     # no sequence works


def findElement(table, ch):
    return [(i, j) for i, row in enumerate(table) for j, cell in enumerate(row) if cell == ch]


def readTables(path):
    tables, current = [], []
    for line in Path(path).read_text().splitlines():
        if line.strip():
            current.append(line.strip())
        elif current:
            tables.append(current)
            current = []
    if current:
        tables.append(current)
    return tables


def main():
    input_file = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "day10.txt"
    score = 1
    for number, table in enumerate(readTables(input_file), 1):
        robots, shelters = findElement(table, '@'), findElement(table, 'S')
        began = time.time()
        path = solve(table, robots, shelters)
        if path is None:
            print(f"Table {number}: no solution")
            return
        # Replay the instructions as a check
        state = robots
        for name in path:
            state = [step(table, p, MOVES[name]) for p in state]
        assert state == shelters, "replay did not end in the shelters"
        score *= len(path)
        print(f"Table {number}: {len(robots)} robots, {len(path)} instructions, "
              f"{time.time() - began:.1f} s: {path}", flush=True)
    print(f"Total score: {score}")


if __name__ == "__main__":
    main()