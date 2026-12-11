import os
from collections import defaultdict, deque

lights = defaultdict(set)

# BFS
def find_center():
    q = {light: 0 for light in lights if len(lights[light]) < 4}
    queue = deque(q)
    while queue:
        current_light = queue.popleft()
        for next_light in lights[current_light]:
            if next_light not in q:
                q[next_light] = q[current_light] + 1
                queue.append(next_light)
    # farthest point from corners
    center_light = max(q, key=lambda light: q[light])
    return center_light

if __name__ == '__main__':
    cwd = os.getcwd()
    path_to_input = os.path.join(cwd, '../inputs/obscured_airfield.txt')

    with open(path_to_input) as f:
        for line in f:
            u = line.strip()
            vertex, neighbours = u.split('-')
            for neighbour in neighbours.split(','):
                lights[vertex].add(neighbour)
                lights[neighbour].add(vertex)

    print(find_center())