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
    removed = dist_to_boundary[0]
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
    

# MAIN
vertices={}
#input_file = Path(__file__).with_suffix('.test')
input_file = Path(__file__).with_suffix('.txt')
with open(input_file, 'r', encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split('-')
        vertices[int(parts[0])] = set([int(value) for value in parts[1].split(',')])
#print("input:")
#print_vertx(vertices)
process(vertices)
