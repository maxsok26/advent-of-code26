import re
from pathlib import Path
from heapq import heappush, heappop


def parseRooms(path):
    recursive, mundane = {}, {}
    text = Path(path).read_text().strip("\n")
    # blocks are separated by blank lines and come in threes: header, recursive map, mundane map
    blocks = [block.split("\n") for block in re.split(r"\n\s*\n", text)]
    assert len(blocks) % 3 == 0, f"expected header + 2 maps per room, got {len(blocks)} blocks"
    for k in range(0, len(blocks), 3):
        header, recursive_map, mundane_map = blocks[k:k + 3]
        name = re.fullmatch(r'Room "(.+)":', header[0].strip()).group(1)
        recursive[name] = recursive_map
        mundane[name] = mundane_map
    return recursive, mundane




def countSteps(table, start, goal):
    N = len(table)
    steps, seen, current = 0, {start}, {start}
    while current:
        if goal in current:
            return steps
        neighbors = {(r+dr, c+dc) for r, c in current for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1))}
        current = {(r, c) for r, c in neighbors - seen
                   if 0 <= r < N and 0 <= c < N and table[r][c] == '.'}
        seen |= current
        steps += 1
    return 0                               # blocked


def roomSteps(table, gates):
    TOP,BOTTOM,LEFT,RIGHT = gates
    J = countSteps(table, LEFT, TOP)
    H = countSteps(table, LEFT, RIGHT)
    T = countSteps(table, LEFT, BOTTOM)
    L = countSteps(table, TOP, RIGHT)
    I = countSteps(table, TOP, BOTTOM)
    r = countSteps(table, BOTTOM, RIGHT)
    return J, H, T, L, I, r

def getMundanePaths(mundane):
    N = len(next(iter(mundane.values())))      # every table is N x N
    M = N // 2                                 # openings are in the middle of each edge
    TOP, BOTTOM, LEFT, RIGHT = (0, M), (N-1, M), (M, 0), (M, N-1)
    gates = TOP, BOTTOM, LEFT, RIGHT
    room_paths = {}
    for k,table in mundane.items():
        room_paths[k] = roomSteps(table, gates)
    return room_paths

T,B,L,R = (0,1,2,3)
DIR={T:(-1, 0), B:(1, 0), L:(0, -1), R:(0, 1)}
OP={T:B, B:T, L:R, R:L}
#PATH = {"J":0, "H":1, "T":2, "L":3, "I":4, "r":5}
PATHFROMSIDE={T: [0,3,4], B: [2,4,5], L: [0,1,2], R: [1,3,5]}

def doorFromPaths(p, side):
    return any(p[i] for i in PATHFROMSIDE[side])

def unwrapRecursive(recursive_tbl, paths):
    N = len(recursive_tbl)
    paths_tbl = []
    for r in range(N):
        paths_tbl.append([list(paths[elm]) for elm in recursive_tbl[r]])
    while simplifyPathsTbl(paths_tbl):
        pass
    return paths_tbl

def isOutside(coords,N):
    return coords[0]<0 or coords[0]>N-1 or coords[1]<0 or coords[1]>N-1

def simplifyPathsTbl(paths_tbl):
    N = len(paths_tbl)
    changed = False
    for r in range(N):
        for c in range(N):
            current = paths_tbl[r][c]
            for side in range(4):
                dr, dc = DIR[side]
                nbr = (r + dr, c + dc)
                if isOutside(nbr,N):
                    continue
                nbrpaths = paths_tbl[nbr[0]][nbr[1]]
                if not doorFromPaths(nbrpaths, OP[side]):
                    if doorFromPaths(current, side):
                        for p in PATHFROMSIDE[side]:
                            current[p]=0
                            changed = True
    return changed


def printGraphical(x):
    for r, row in enumerate(x):
        for c, col in enumerate(row):
            print(pathToGraphical(col), end="")
        print()
    print()


SYMBOLS = {
    "":       '#',                                        # no way through
    "J":      '┘', "H":   '─', "T":   '┐',                # one path
    "L":      '└', "I":   '│', "r":   '┌',
    "Jr":     '╱', "TL":  '╲',                            # two separate paths, not connected
    "JTI":    '┤', "LIr": '├', "JHL": '┴', "HTr": '┬',    # three sides connected
    "JHTLIr": '┼',                                        # all four sides connected
}

def pathToGraphical(p):
    open_paths = "".join(name for name, steps in zip("JHTLIr", p) if steps)
    return SYMBOLS[open_paths]    

ENDS = [(L,T), (L,R), (L,B), (T,R), (T,B), (B,R)]      # the two sides joined by J, H, T, L, I, r


def assertDoorsInMiddle(paths_tbl, name):
    N = len(paths_tbl)
    M = N // 2
    for r in range(N):
        for c in range(N):
            for side in range(4):
                dr, dc = DIR[side]
                if isOutside((r + dr, c + dc), N) and doorFromPaths(paths_tbl[r][c], side):
                    along_edge = r if side in (L, R) else c
                    assert along_edge == M, f'Room "{name}": door not in the middle, cell ({r},{c}), side {"TBLR"[side]}'


def countRecursiveSteps(paths_tbl, start, goal):
    """Like countSteps, but every cell is a room that takes paths_tbl[r][c][i] steps to cross."""
    N = len(paths_tbl)
    M = N // 2
    gate = {T: (0, M), B: (N-1, M), L: (M, 0), R: (M, N-1)}
    target = (gate[goal][0] + DIR[goal][0], gate[goal][1] + DIR[goal][1])    # just outside the goal door
    heap, seen = [(0, gate[start], start)], set()       # (steps so far, cell, side we came in by)
    while heap:
        steps, cell, side = heappop(heap)
        if cell == target:
            return steps - 1                            # don't count the step that leaves the table
        if isOutside(cell, N) or (cell, side) in seen:
            continue
        seen.add((cell, side))
        r, c = cell
        for i in PATHFROMSIDE[side]:
            if paths_tbl[r][c][i]:
                a, b = ENDS[i]
                out = b if side == a else a
                dr, dc = DIR[out]
                # cross this room, then one more step into the next one
                heappush(heap, (steps + paths_tbl[r][c][i] + 1, (r + dr, c + dc), OP[out]))
    return 0                                            # blocked


def getRecursivePaths(recursive, paths):
    room_paths = {}
    for k, table in recursive.items():
        x = unwrapRecursive(table, paths)
        assertDoorsInMiddle(x, k)
        room_paths[k] = [countRecursiveSteps(x, start, goal) for start, goal in ENDS]
    return room_paths

# MAIN
recursive, mundane = parseRooms(Path(__file__).parent / "day12.txt")

for name in recursive:
    print(f'Room "{name}"')
    for rec_row, mun_row in zip(recursive[name], mundane[name]):
        print(rec_row, mun_row)

mundane_paths = getMundanePaths(mundane)
print(mundane_paths)


paths = mundane_paths
for level in range(1, 10):
    paths = getRecursivePaths(recursive, paths)
    print(f"Level {level}:")
    for k in recursive:
        print(f"  {k}: {paths[k]}")
