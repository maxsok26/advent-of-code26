from collections import deque
from itertools import product
from math.integer import isqrt
from pathlib import Path

def print_vertx(vertices):
    print(len(vertices))
    for k,v in vertices.items():
        print(f"{k}:{v}")

def bfs(graph, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        v = queue.popleft()
        for w in graph[v]:
            if w not in dist:
                dist[w] = dist[v] + 1
                queue.append(w)
    return dist

def assign_coordinates(graph, a, x0, y0):
    """a = vertex number of a corner, located at (x0, y0)"""
    n = isqrt(len(graph))
    dA = bfs(graph, a)
    # one of the nearest corners
    b = next(v for v in graph if len(graph[v]) == 2 and dA[v] == n - 1)
    dB = bfs(graph, b)

    coords = {}
    for v in graph:
        left = (dA[v] - dB[v] + n - 1) // 2
        up = (dA[v] + dB[v] - (n - 1)) // 2
        coords[v] = (x0 - left, y0 + up)
    return coords


def solve(graph, known):
    start = next(v for v in graph if len(graph[v]) == 2)
    trial = assign_coordinates(graph, start, 0, 0)
    ref = next(iter(known))
    solutions = []
    for swap, sx, sy in product([False, True], [1, -1], [1, -1]):
        # rotate / flip
        pts = {v: (sx * y, sy * x) if swap else (sx * x, sy * y)
               for v, (x, y) in trial.items()}

        # shift so the first known vertex is in place
        dx = known[ref][0] - pts[ref][0]
        dy = known[ref][1] - pts[ref][1]
        pts = {v: (x + dx, y + dy) for v, (x, y) in pts.items()}
        print(f"trial solution for {known.keys()}: {[pts[v] for v in known.keys()]}")

        # check against everything we know
        if not all(tuple(pts[v])== tuple(p) for v, p in known.items()):
            #print(f"did not work for {known}")
            continue
        print(f"found solution for {known.keys()}: {[pts[v] for v in known.keys()]}")
        solutions.append(pts)
    return solutions

def process(vertices, coordinates, point_question):
    # regularize
    graph = {}
    for v,neighbors in vertices.items():
        graph.setdefault(v, set()).update(neighbors)
        for nbr in neighbors:
            if nbr in vertices:
                if nbr not in graph:
                    graph[nbr]=vertices[nbr]
                graph[nbr].add(v)
            else:
                graph.setdefault(nbr, set()).add(v)
    for v,n in graph.items():
        graph[v] = list(n)

    print("regularized:")
    print_vertx(graph)

    solutions = solve(graph, coordinates)
    print("solutions:", len(solutions))
    #point_question=2026
    if solutions:
        solution=next(iter(solutions))
        print(f"coordinates for {point_question}: {solution[point_question]}")


# MAIN
vertices={}
#input_file = Path(__file__).parent / "day06.test"
#coordinates = {
#    1 : [11,20],
#    2 : [10,22],
#    3 : [12,20],
    #2026 : [40,40]
#}
#question_point = 7
#input_file = Path(__file__).with_suffix('.txt')
input_file = Path(__file__).parent / "day06.txt"
with open(input_file, 'r', encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split('-')
        vertices[int(parts[0])] = set([int(value) for value in parts[1].split(',')])
#print("input:")
#print_vertx(vertices)
coordinates = {
    1 : [47,30],
    2 : [29,59],
    3 : [56,35],
    #2026 : [40,40]
}
question_point = 2026
process(vertices, coordinates, question_point)

