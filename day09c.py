from collections import deque
from pathlib import Path
from copy import deepcopy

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
    return
    for row in codegrid:
        print(''.join(str(codeToNode(x)) for x in row))
    print()

def oppositeDirection(direction):
    return (direction + 2) % 4

def initcodegrid(input_grid):
    codegrid=[]
    hsize = len(input_grid[0])
    vsize = len(input_grid)
    count_bad = 0
    for i in range(vsize):
        row = []
        for j in range(hsize):
            if input_grid[i][j] == '#':
                count_bad += 1
            row.append(node2code[input_grid[i][j]].copy())
        codegrid.append(row)
    return codegrid, count_bad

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
        assert codegrid[i][j].count(1) < 3, f"Node at ({i},{j}) has more than 2 connections: {codegrid[i][j]}"

def setNodeCode(codegrid,pos,dir,value):
    codegrid[pos[0]][pos[1]][dir] = value
    neighbor_pos = nextPosition(pos, dir, codegrid)
    codegrid[neighbor_pos[0]][neighbor_pos[1]][oppositeDirection(dir)]=value
    assert codegrid[pos[0]][pos[1]].count(1) <3
    assert codegrid[pos[0]][pos[1]].count(0) <3
    assert codegrid[neighbor_pos[0]][neighbor_pos[1]].count(1) <3
    assert codegrid[neighbor_pos[0]][neighbor_pos[1]].count(0) <3

def updateNodeCode(codegrid,i,j):
    nodecode = codegrid[i][j]
    assert nodecode.count(1) < 3, f"Node at ({i},{j}) has more than 2 connections: {nodecode}"
    changed = False
    def set_value(idx, value):
        setNodeCode(codegrid, (i, j), idx, value)
        #nodecode[idx] = value
        #if idx == T:
        #    codegrid[i-1][j][B] = value
        #elif idx == R:
        #    codegrid[i][j+1][L] = value
        #elif idx == B:
        #    codegrid[i+1][j][T] = value
        #elif idx == L:
        #    codegrid[i][j-1][R] = value

    before = nodecode.copy()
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
    if nodecode.count(1) > 2:
        print(f"Node at ({i},{j}) has more than 2 connections: {nodecode}")
        import pdb
        pdb.set_trace()
        #raise ValueError(f"Node at ({i},{j}) has more than 2 connections: {nodecode}")k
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

def createLoopFrom(current_pos, direction,codegrid, branches, visited):
    printCodegrid(codegrid)
    start_pos = (0,0)
    while current_pos != start_pos:
        #print(f"Current position: {current_pos}")
        #assert current_pos not in visited
        if current_pos in visited:
            print(f"ERROR: Current position: {current_pos} already visited")
            import pdb
            pdb.set_trace()
        visited.append(current_pos)
        #import pdb
        #pdb.set_trace()
        assert direction is not None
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
                        #nodecode[nextdir]=1
                        #neighbor_pos = nextPosition(current_pos, nextdir, codegrid)
                        #codegrid[neighbor_pos[0]][neighbor_pos[1]][oppositeDirection(nextdir)]=1
                        print(f"Adding branch at {current_pos} with direction {nextdir}" )
                        printCodegrid(codegrid)
                        branches.append((current_pos, nextdir, deepcopy(codegrid), visited.copy()))
                        try:
                            setNodeCode(codegrid,current_pos,nextdir,1)
                        except AssertionError as e:
                            print(f"AssertionError during setNodeCode: {e}")
                            print(f"Current position: {current_pos}, direction: {nextdir}")
                            return False
                        direction = nextdir
                        #direction = outDirection(codegrid[current_pos[0]][current_pos[1]], incomin_dir)
                        made_change = True  
                    else:
                        try:
                            setNodeCode(codegrid,current_pos,nextdir,0)
                        except AssertionError as e:
                            print(f"AssertionError during setNodeCode: {e}")
                            print(f"Current position: {current_pos}, direction: {nextdir}")
                            return False
            if made_change:    
                try:
                    while updateCodegrid(codegrid):
                        pass
                except AssertionError as e:
                    print(f"AssertionError during updateCodegrid: {e}")
                    print(f"Current position: {current_pos}, direction: {direction}")
                    return False
                if hasStrandedCells(codegrid, current_pos, visited):
                    return False
                #print("Updated codegrid:")
                printCodegrid(codegrid)
        if direction is None:
            import pdb
            pdb.set_trace()
            return False
        current_pos = nextPosition(current_pos, direction, codegrid)
    return True
    
def hasStrandedCells(codegrid, head, visited):
    # Flood-fill from the head through edges that are not 0 (1 or None),
    # stepping only onto unvisited cells. Every unvisited cell must be reached.
    seen = set(visited)
    remaining = num_nodes - len(seen)
    reached = 0
    stack = [head]
    while stack:
        pos = stack.pop()
        code = codegrid[pos[0]][pos[1]]
        for d in range(4):
            if code[d] == 0:
                continue
            n = nextPosition(pos, d, codegrid)
            if n in seen:
                continue
            seen.add(n)
            reached += 1
            stack.append(n)
    return reached != remaining

# MAIN
input_grid = []
input_file = Path(__file__).parent / "day09.txt"
with open(input_file, 'r', encoding="utf-8") as file:
    for line in file:
        input_grid.append(list(line.strip()))

codegrid, bad_nodes = initcodegrid(input_grid)
defineCodegrid(codegrid)
tryagain = True
while tryagain:
    tryagain=updateCodegrid(codegrid)

printCodegrid(codegrid)
print("Create the loop")
#create the loop
num_nodes = len(codegrid) * len(codegrid[0]) - bad_nodes
start_codegrid=deepcopy(codegrid)
branches = deque()
start_pos = (0,0)
visited = [start_pos]
current_pos = (0,1)
direction = R
#direction = outDirection(codegrid[current_pos[0]][current_pos[1]], L)

loop_created = createLoopFrom(current_pos, direction, codegrid, branches, visited)

while not loop_created or len(visited) != num_nodes:
    print("Loop incomplete at", len(visited), "expected", num_nodes, "isloop:", loop_created,"Branches left:", len(branches))
    #print(visited)
    assert len(branches) > 0
    #print(branches)
    last_branch = branches.pop()
    print("Poped branch at", last_branch[0], "with direction", last_branch[1])
#    branches.append((current_pos, nextdir, codegrid.deepcopy(), visited.copy()))
    current_pos = last_branch[0]
    nextdir = last_branch[1]
    # we can use the outcoming direction to find incoming
    nodecode = codegrid[current_pos[0]][current_pos[1]]
    incoming_dir = outDirection(nodecode, nextdir) 
    codegrid = deepcopy(last_branch[2])
    #print("return to the branch codegrid")
    printCodegrid(codegrid)
    visited = last_branch[3].copy()   
    try:
        setNodeCode(codegrid,current_pos,nextdir,0)
        while updateCodegrid(codegrid):
            pass
    except AssertionError as e:
        print(f"AssertionError during setNodeCode: {e}")
        print(f"Current position: {current_pos}, direction: {nextdir}")
        continue
    if hasStrandedCells(codegrid, current_pos, visited):
        print("Stranded cells detected after setting branch to 0")
        continue
    visited.remove(current_pos)
    loop_created = createLoopFrom(current_pos, oppositeDirection(incoming_dir), codegrid, branches, visited)
    
# RESULT
print("The loop created succesfully")
print("cost:", calcCost(codegrid, input_grid))