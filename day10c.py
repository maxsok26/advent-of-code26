from copy import deepcopy
from pathlib import Path
from collections import deque

MOVES = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}

def step(maze, pos, d):
    r, c = pos[0] + d[0], pos[1] + d[1]
    if 0 <= r < len(maze) and 0 <= c < len(maze[0]) and maze[r][c] != '#':
        return (r, c)
    return pos                      # blocked: this robot stays put
    
def solve(maze, starts, shelters):
    start, goal = tuple(starts), tuple(shelters)
    parent = {start: None}          # state -> (previous state, move); doubles as "visited"
    queue = deque([start])
    #import pdb
   #pdb.set_trace()
    while queue:
        state = queue.popleft()
        if state == goal:
            path = []
            while parent[state] is not None:
                state, move = parent[state]
                path.append(move)
            return ''.join(reversed(path))
        for name, d in MOVES.items():
            nxt = tuple(step(maze, p, d) for p in state)
            if nxt not in parent:
                parent[nxt] = (state, name)
                queue.append(nxt)
    return None                     # no sequence works    

def findElement(table, ch):
    elements = []
    for i, row in enumerate(table):
        for j, cell in enumerate(row):
            if cell == ch:
                elements.append((i, j))
    return elements

def processTable(table):
    printTable(table)
    robots = findElement(table, '@')
    shelters = findElement(table, 'S')
    return solve(table, robots, shelters)

def printTable(table):
    for row in table:
        for cell in row:
            if isinstance(cell, int) and int(cell) > 9:
                print(f"{cell:2}", end="")
            else:
                print(str(cell)+" ", end="")
        print()

# MAIN
tables = []
current_table = []

for line in Path("day10.txt").read_text().splitlines():
    if line:
        current_table.append(list(line))
    elif current_table:
        tables.append(current_table)
        current_table = []

if current_table:
    tables.append(current_table)

#print(tables[0])
#print(len(tables))

score = 1
for table in tables:
    best_instructions= processTable(table)
    this_score = len(best_instructions)
    score *= this_score
    print(f"Score for table: {this_score} for {best_instructions}")
print(f"Total score: {score}")



#with open(Path(__file__).parent / "day10.test") as f:
#    lines = [line.strip() for line in f.readlines()]
