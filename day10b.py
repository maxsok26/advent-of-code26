from copy import deepcopy
from pathlib import Path
    
def neighbor(position, direction, n_rows, n_cols):
    row, col = position
    if direction == T:
        if row > 0:
            return (row - 1, col)
        else: 
            return None
    elif direction == R:
        if col < n_cols - 1:
            return (row, col + 1)
        else: 
            return None
    elif direction == D:
        if row < n_rows - 1:
            return (row + 1, col)
        else: 
            return None
    elif direction == L:
        if col > 0:
            return (row, col - 1)
        else: 
            return None

class Robot:
    def __init__(self, position, n_rows, n_cols):
        self.row, self.col = position
        self.n_rows = n_rows
        self.n_cols = n_cols

    def move(self, direction):
        new_position = neighbor((self.row, self.col), direction, self.n_rows, self.n_cols)
        if new_position:
            self.row, self.col = new_position

    def reposition(self, position):
        self.row, self.col = position

def findElement(table, ch):
    elements = []
    for i, row in enumerate(table):
        for j, cell in enumerate(row):
            if cell == ch:
                elements.append((i, j))
    return elements
            
def findRobots(table):
    elements = findElement(table, '@')
    return [Robot((x,y), len(table), len(table[0])) for (x,y) in elements]

T = 0
R = 1
D = 2
L = 3

def getAvailableDirections(table, robot, visited):
    directions = []
    for direction in [T, R, D, L]:
        new_position = neighbor((robot.row, robot.col), direction, robot.n_rows, robot.n_cols)
        if new_position in visited:
            continue
        if new_position:
            new_row, new_col = new_position
            if table[new_row][new_col] != '#' and table[new_row][new_col] != '@':
                directions.append(direction)
    return directions

def getNeighbors(dist_table, positions):
    neighbors = []
    n_rows = len(dist_table)
    n_cols = len(dist_table[0])
    for pos in positions:
        for dir in [T, R, D, L]:
            nbl = neighbor(pos, dir, n_rows, n_cols)
            nbr_type = dist_table[nbl[0]][nbl[1]]
            assert nbr_type != 'S'
            if nbr_type in ['.', '@']:
                neighbors.append(nbl)
    return neighbors

def tableDistances(table, shelters):
    distances = deepcopy(table) 
    for shelter in shelters:
        positions=[shelter]
        neighbors = []
        last_distance = 0
        distances[shelter[0]][shelter[1]] = last_distance
        while positions:
            neighbors = getNeighbors(distances, positions)
            last_distance += 1
            for nbr in neighbors:
                distances[nbr[0]][nbr[1]] = last_distance
            positions = neighbors
    return distances

def findBestDirection(robots, distances):
    best_direction = None
    best_score=-10000
    best_robot_move = [0 for _ in robots]
    for direction in [T, R, D, L]:
        score = 0
        robot_move = [0 for _ in robots]
        for i, robot in enumerate(robots):
            cur_distance = distances[robot.row][robot.col] 
            assert isinstance(cur_distance, int)
            new_position = neighbor((robot.row, robot.col), direction, robot.n_rows, robot.n_cols)
            new_value = distances[new_position[0]][new_position[1]]
            if isinstance(new_value, int):
                score += int(cur_distance) - int(new_value)
                robot_move[i] = 1
        print(f"Direction: {direction}, Score: {score}")
        if score > best_score:
            if any(robot_move):
                best_score = score
                best_direction = direction
                best_robot_move = robot_move
    print(f"Best direction: {best_direction}, Best score: {best_score}")
    if best_direction is not None:
        for irobot, robot in enumerate(robots):
            if best_robot_move[irobot]:
                robot.move(best_direction)
    return best_direction

def printTable(table):
    for row in table:
        for cell in row:
            if isinstance(cell, int) and int(cell) > 9:
                print(f"{cell:2}", end="")
            else:
                print(str(cell)+" ", end="")
        print()

def processTable(table):
    #n_rows, n_cols = len(table), len(table[0])
    instructions = []
    score=0
    robots = findRobots(table)
    print("found robots")
    shelters = findElement(table, 'S')
    print("found shelters")
    distances = tableDistances(table, shelters)
    print("calculated distances")
    printTable(table)
    print()
    printTable(distances)
    while True:
        instruction =  findBestDirection(robots, distances)
        if instruction is None:
            break   
        instructions.append(instruction)
    print(f"Instructions: {instructions}")
    for robot in robots:
        assert table[robot.row][robot.col] == 'S'
    return len(instructions)

# MAIN
tables = []
current_table = []

for line in Path("day10.test").read_text().splitlines():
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
    this_score= processTable(table)
    score *= this_score
    print(f"Score for table: {this_score}")
print(f"Total score: {score}")



#with open(Path(__file__).parent / "day10.test") as f:
#    lines = [line.strip() for line in f.readlines()]
