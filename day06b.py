from pathlib import Path

def print_vertx(vertices):
    print(len(vertices))
    for k,v in vertices.items():
        print(f"{k}:{v}")

def process(vertices):
    # regularize
    reg_vertices = {}
    for v,neighbors in vertices.items():
        reg_vertices.setdefault(v, set()).update(neighbors)
        for nbr in neighbors:
            if nbr in vertices:
                if nbr not in reg_vertices:
                    reg_vertices[nbr]=vertices[nbr]
                reg_vertices[nbr].add(v)
            else:
                reg_vertices.setdefault(nbr, set()).add(v)
    print("regularized:")
    print_vertx(reg_vertices)

    #assign dist to boundary
    dist_to_boundary = {0: set()}
    next_dist = set()
    remaining = reg_vertices.copy()
    for v,neighbors in reg_vertices.items():
        if len(neighbors) < 4:
            dist_to_boundary[0].add(v)
            next_dist.update(neighbors)
            remaining.pop(v, None)
    dist_to_boundary[1] = next_dist - dist_to_boundary[0]
    print("Boundary:")
    print(len(dist_to_boundary[0]))
    print(dist_to_boundary[0])
    print("remaining")
    print_vertx(remaining)

    i=1
    removed = dist_to_boundary[0].copy()
    while len(dist_to_boundary[i]) > 1:
        next_dist=set()
        still_remaining = remaining.copy()
        for v,neighbors in remaining.items():
            if v in dist_to_boundary[i]:
                next_dist.update(neighbors)
                still_remaining.pop(v, None)
        removed.update(dist_to_boundary[i])
        dist_to_boundary[i+1] = next_dist - removed
        remaining=still_remaining
        print("dist to boundary", i)
        print(len(dist_to_boundary[i]))
        print(dist_to_boundary[i])
        print("remaining")
        print_vertx(remaining)
        i+=1
    print("Finished at", i, dist_to_boundary[i])
    level = {}    
    iscorner = {}
    # use lists instead of sets:
    for v,nbr in reg_vertices.items():
        reg_vertices[v] = list(reg_vertices[v])
    # assign levels and corners
    for lvl in range(n_levels):
        for v in dist_to_boundary[lvl]:
            level[v] = lvl
    assert len(level) == len(reg_vertices)
    for v, neighbors in reg_vertices.items():
        lvl = level[v]
        if len(neighbors) == 1:
            iscorner[v] = True
        elif len(neighbors) == 2:
            iscorner[v] = True
        elif len(neighbors) == 3:
            iscorner[v] = False
        elif (
            level[neighbors[0]] == lvl+1 
            or level[neighbors[1]] == lvl+1 
            or level[neighbors[2]] == lvl+1 
            or level[neighbors[3]] == lvl+1 
        ):
            iscorner[v] = False
        else:
            iscorner[v] = True
    print("Corners:", sum(iscorner.values()))
    return reg_vertices, dist_to_boundary, iscorner, level

def process2(reg_vertices, dist_to_boundary, iscorner, level, direction):
    print("Part 2:")
    n_levels = len(dist_to_boundary)
    nvertices = len(reg_vertices)
    coordinates = {
        1 : [47,30],
        2 : [29,59],
        3 : [56,35],
        #2026 : [40,40]
    }
    # need to find 2026
    for v,c in coordinates.items():
        for i in range(len(dist_to_boundary)):
            if v in dist_to_boundary[i]:
                print(reg_vertices[v])
                print(f"Vertex {v} is at distance {i} from the boundary")
                break
    v0 = 1
    lvl=4
    location = "bottom"
    vaim = 2026
    done = False
    while not done or i<nvertices:
        v=v0
        nbrs = reg_vertices[v]
        d = 
        for nbr in nbrs:
        if v0 == vaim:
            done = True
            print(vaim, "coord", coordinates[vaim])

# MAIN
vertices={}
#input_file = Path(__file__).with_suffix('.test')
#input_file = Path(__file__).with_suffix('.txt')
input_file = Path(__file__).parent / "day06.txt"
with open(input_file, 'r', encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split('-')
        vertices[int(parts[0])] = set([int(value) for value in parts[1].split(',')])
#print("input:")
#print_vertx(vertices)
reg_vertices, dist_to_boundary, iscorner, level = process(vertices)

process2(reg_vertices, dist_to_boundary, iscorner, level, 1)