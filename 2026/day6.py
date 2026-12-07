from collections import defaultdict

from utils import read_input

def make_graph(input: list[str]) -> dict[str, list[str]]:
    graph = defaultdict(list)
    for line in input:
        from_, to_ = line.split("-")
        dests = to_.split(',')
        graph[from_].extend(dests)
        for dest in dests:
            graph[dest].append(from_)
    return graph

def dijkstra(graph: dict[str, list[str]], origin: str) -> dict[(str, str), int]:
    seen = {origin: 0}
    to_visit = [origin]
    while len(to_visit) > 0:
        visited = []
        for node in to_visit:
            dist = seen[node]
            for dest in graph.get(node, ()):
                if dest in seen:
                    continue
                seen[dest] = dist + 1
                visited.append(dest)
        to_visit = visited
    return {(origin, dest): dist for dest, dist in seen.items()}


def part1() -> int:
    graph = make_graph(read_input(6))
    # compute all distances between all nodes
    max_distances = []
    for origin in graph.keys():
        distances = dijkstra(graph, origin)
        max_distance = max(distances.values())
        max_distances.append((max_distance, origin))
    radius, center = min(max_distances)
    print(center, radius)
    return int(center)

def part2() -> str:
    graph = make_graph(read_input(6))
    angles = []
    for node, edges in graph.items():
        if len(edges) == 2:
            angles.append(node)
    angle1 = angles[0]
    print("Angle 1:", angle1)
    distances1 = dijkstra(graph, angle1)
    angle2 = None
    for angle in angles[1:]:
        if distances1[(angle1, angle)] == 40:
            angle2 = angle
            print("Angle 2:", angle2)
            break
    distances2 = dijkstra(graph, angle2)
    coordinates = {}
    coordinates[angle1] = (0, 0)
    coordinates[angle2] = (0, 40)
    rev_coords = {}
    rev_coords[(0,0)] = angle1
    rev_coords[(0,40)] = angle2
    for node in graph.keys():
        d1 = distances1[(angle1, node)]
        d2 = distances2[(angle2, node)]
        x = (d1 + d2 - 40) // 2
        y = (40 + d1 - d2) // 2
        if (x, y) in rev_coords:
            print("Oops, already in the coordinates:", node, d1, d2, x, y)
        coordinates[node] = (x,y)
        rev_coords[(x,y)] = node
    # print(len(coordinates))
    coords1 = coordinates['1']
    coords2 = coordinates['2']
    coords3 = coordinates['3']
    orig1 = (47, 30)
    orig2 = (29, 59)
    orig3 = (56, 35)
    # manually because I'm lazy: x' = 60 - x, y' = 66 - y
    x, y = coordinates['2026']
    xx = 60 - x
    yy = 66 - y
    return "{},{}".format(str(xx),str(yy))


if __name__ == '__main__':
    # print("Part 1:", part1())
    print("Part 2:", part2())