from collections import deque
from pathlib import Path

node2code = {
    '#': [0,0,0,0],
    '-': [0,1,0,1],
    '|': [1,0,1,0],
    'F': [0,1,1,0],
    '7': [0,0,1,1],
    'J': [1,0,0,1],
    'L': [1,1,0,0],
    '.': [None,None,None,None]
}

def codeToNode(code):
    code2node = {
        (0,0,0,0): '#',
        (0,1,0,1): '-',
        (1,0,1,0): '|',
        (0,1,1,0): 'F',
        (0,0,1,1): '7',
        (1,0,0,1): 'J',
        (1,1,0,0): 'L'
    }
    if tuple(code) in code2node:
        return code2node[tuple(code)]
    return '.'


T=0
R=1
B=2
L=3

def printCodegrid(codegrid):
    for row in codegrid:
        print(''.join(str(codeToNode(x)) for x in row))
    print()

def oppositeDirection(direction):
    return (direction + 2) % 4

def initcodegrid(input_grid):
    codegrid=[]
    hsize = len(input_grid[0])
    vsize = len(input_grid)
    for i in range(vsize):
        row = []
        for j in range(hsize):
            row.append(node2code[input_grid[i][j]].copy())
        codegrid.append(row)
    return codegrid

def defineCodegrid(codegrid):
    hsize = len(codegrid[0])
    vsize = len(codegrid)
    for i in range(vsize):
        for j in range(hsize):
            if i==0:
                codegrid[i][j][T] =0
            elif codegrid[i-1][j][B] is not None:
                codegrid[i][j][T] = codegrid[i-1][j][B]
            if j==0:
                codegrid[i][j][L] =0
            elif codegrid[i][j-1][R] is not None:
                codegrid[i][j][L] = codegrid[i][j-1][R]
            if i==vsize-1:
                codegrid[i][j][B] =0
            elif codegrid[i+1][j][T] is not None:
                codegrid[i][j][B] = codegrid[i+1][j][T]
            if j==hsize-1:
                codegrid[i][j][R] =0    
            elif codegrid[i][j+1][L] is not None:
                codegrid[i][j][R] = codegrid[i][j+1][L]

def updateNodeCode(codegrid,i,j):
    nodecode = codegrid[i][j]
    changed = False
    def set_value(idx, value):
        nodecode[idx] = value
        if idx == T:
            codegrid[i-1][j][B] = value
        elif idx == R:
            codegrid[i][j+1][L] = value
        elif idx == B:
            codegrid[i+1][j][T] = value
        elif idx == L:
            codegrid[i][j-1][R] = value

    num_nones = nodecode.count(None)
    num_ones = nodecode.count(1)
    num_zeros = nodecode.count(0)
    if num_nones == 1:
        idx = nodecode.index(None)
        if num_ones == 1:
            set_value(idx, 1)
            changed = True
        if num_zeros == 1:
            set_value(idx, 0)
            changed = True
    elif num_nones == 2:
        unknown = [idx for idx, value in enumerate(nodecode) if value is None]
        if num_ones == 0:
            for idx in unknown:
                set_value(idx, 1)
                changed = True
        if num_zeros == 0:
            for idx in unknown:
                set_value(idx, 0)
                changed = True
    return changed

def updateCodegrid(codegrid):
    tryagain = False
    hsize = len(codegrid[0])
    vsize = len(codegrid)
    for i in range(vsize):
        for j in range(hsize):
            tryagain |= updateNodeCode(codegrid,i,j)
    return tryagain

def calcCost(codegrid, input_grid):
    base_cost = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
        '#': 0,
        '.': 0
    }
    def nodeCost(i,j,node):
        position_factor = 1+i+j*1000
        return base_cost[node] * position_factor
    cost = 0
    hsize = len(codegrid[0])
    vsize = len(codegrid)
    for i in range(vsize):
        for j in range(hsize):
            new_node = codeToNode(codegrid[i][j])
            #if new_node != input_grid[i][j]:
            cost += nodeCost(i,j,new_node)
    return cost

def outDirection(nodecode, direction_in):
    for i in range(4):
        if i != direction_in and nodecode[i]==1:
            return i
    return None


def nextPosition(current_pos, direction, codegrid):
    i, j = current_pos
    if direction == T:
        return (i-1, j)
    elif direction == R:
        return (i, j+1)
    elif direction == B:
        return (i+1, j)
    elif direction == L:
        return (i, j-1)

def createLoopFrom(current_pos, direction,codegrid, branches):
    return 0

# MAIN
input_grid = []
input_file = Path(__file__).parent / "day09.test"
with open(input_file, 'r', encoding="utf-8") as file:
    for line in file:
        input_grid.append(list(line.strip()))

codegrid = initcodegrid(input_grid)
defineCodegrid(codegrid)
tryagain = True
while tryagain:
    tryagain=updateCodegrid(codegrid)

printCodegrid(codegrid)
print("Create the loop")
#create the loop
num_nodes = len(codegrid) * len(codegrid[0])
start_codegrid=codegrid.copy()
branches = deque()
start_pos = (0,0)
visited = set([start_pos])
current_pos = (0,1)
direction = outDirection(codegrid[current_pos[0]][current_pos[1]], L)
while current_pos != start_pos:
    print(f"Current position: {current_pos}")
    assert current_pos not in visited
    visited.add(current_pos)
    #import pdb
    #pdb.set_trace()
    incomin_dir = oppositeDirection(direction)
    nodecode = codegrid[current_pos[0]][current_pos[1]]
    assert(nodecode[incomin_dir] == 1)
    direction = outDirection(codegrid[current_pos[0]][current_pos[1]], incomin_dir)
    if direction is None:
    #need to handle the case where there are unknown values
        made_change = False
        for i in range(1,4):
            nextdir= (incomin_dir+i) % 4
            if nodecode[nextdir] is None:
                if not made_change:
                    nodecode[nextdir]=1
                    direction = nextdir
                    #direction = outDirection(codegrid[current_pos[0]][current_pos[1]], incomin_dir)
                    branches.append((current_pos, nextdir, codegrid.copy(), visited.copy()))
                    neighbor_pos = nextPosition(current_pos, nextdir, codegrid)
                    codegrid[neighbor_pos[0]][neighbor_pos[1]][oppositeDirection(nextdir)]=1
                    made_change = True  
                else:
                    nodecode[nextdir]=0
                    neighbor_pos = nextPosition(current_pos, nextdir, codegrid)
                    codegrid[neighbor_pos[0]][neighbor_pos[1]][oppositeDirection(nextdir)]=0
        if made_change:    
            while updateCodegrid(codegrid):
                pass
            printCodegrid(codegrid)
    current_pos = nextPosition(current_pos, direction, codegrid)

if len(visited) == num_nodes:
    print("The loop created succesfully")
else:
    print("Loop too short at", len_loop)
    print(branches)


print("cost:", calcCost(codegrid, input_grid))