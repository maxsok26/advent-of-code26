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

            
def findRobots(table):
    robots = []
    for i, row in enumerate(table):
        for j, cell in enumerate(row):
            if cell == '@':
                robots.append(Robot((i, j), len(table), len(table[0])))
    return robots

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

def blockField(table, position):
    row, col = position
    table[row][col] = '#'

def processRobot(table, robot):
    score = 0
    branches = []
    visited = set()
    visited.add((robot.row, robot.col))
    #import pdb
    #pdb.set_trace()
    while True:
        available_directions = getAvailableDirections(table, robot, visited)
        if len(available_directions) > 1:
            direction = available_directions[0]
            branches.append((robot.row, robot.col, direction, score, visited.copy()))
            print(f"Branching at ({robot.row}, {robot.col}) with score {score}")
            robot.move(direction)
            score += 1
        elif len(available_directions) == 1:
            direction = available_directions[0]
            robot.move(direction)
            score += 1
        else:
            if branches:
                row, col, direction, score, visited = branches.pop()
                bad_field = neighbor((row, col), direction, robot.n_rows, robot.n_cols)
                blockField(table, bad_field)
                robot.reposition((row, col))
            else:
                assert False, "No more branches to explore"
        visited.add((robot.row, robot.col))
        if table[robot.row][robot.col] == 'S':
            print(f"Robot reached the goal at ({robot.row}, {robot.col}) with score {score}")
            break
    return score

def processTable(table):
    #n_rows, n_cols = len(table), len(table[0])
    score=0
    robots = findRobots(table)
    for robot in robots:
        score += processRobot(table, robot)
    return score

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
    this_score= processTable(table)
    score *= this_score
    print(f"Score for table: {this_score}")
print(f"Total score: {score}")



#with open(Path(__file__).parent / "day10.test") as f:
#    lines = [line.strip() for line in f.readlines()]
