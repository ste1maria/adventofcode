import os
from collections import defaultdict, deque

lights = defaultdict(set)

class GridPoint:
    def __init__(self, x, y):
        self.x = x
        self.y = y


def bfs(source):
    distances = source
    queue = deque(distances)
    while queue:
        current_light = queue.popleft()
        for next_light in lights[current_light]:
            if next_light not in distances:
                distances[next_light] = distances[current_light] + 1
                queue.append(next_light)
    return distances


def find_center():
    depth = {light: 0 for light in lights if len(lights[light]) < 4}
    distances = bfs(depth)
    center_light = max(distances, key=lambda light: distances[light])
    return center_light


def get_grid():
    start_corner = next(light for light, neighbors in lights.items() if len(neighbors) == 2)
    previous_light = start_corner
    current_light = next(iter(lights[start_corner]))
    length = 1

    while len(lights[current_light]) != 2:
        for neighbor in lights[current_light]:
            if len(lights[neighbor]) < 4 and neighbor != previous_light:
                previous_light = current_light
                current_light = neighbor
                length += 1
                break
    length += 1  # to next corner

    start_corner_dists = bfs({start_corner: 0})
    second_corner_dists = bfs({current_light: 0})

    #row shift/bias
    grid = {}
    for light in lights:
        x = (start_corner_dists[light] - second_corner_dists[light] + length - 1) // 2
        y = start_corner_dists[light] - x
        grid[int(light)] = GridPoint(x, y)

    return grid, length


known_coordinates = {
    1: GridPoint(47, 30),
    2: GridPoint(29, 59),
    3: GridPoint(56, 35)
}

# known_coordinates = {
#     1: GridPoint(11, 20),
#     2: GridPoint(10,22),
#     3: GridPoint(12,20)
# }

bulb_to_find = 2026

def transform(point, flip_plane, flip_x, flip_y) -> GridPoint:
    x, y = (point.y, point.x) if flip_plane else (point.x, point.y)
    return GridPoint(x if not flip_x else -x, y if not flip_y else -y)

# brute force, idk
def find_light_2026() -> GridPoint:
    grid, side = get_grid()
    rel_zero_point = known_coordinates[1]

    # iterating over orientations
    for flip_plane in [False, True]: # swap x,y
        for flip_x in [False, True]: # change x sign
            for flip_y in [False, True]: # change y sign
                new_zero_point = transform(grid[1], flip_plane, flip_x, flip_y)

                def offset(bulb):
                    point = transform((grid[bulb]), flip_plane, flip_x, flip_y)
                    return GridPoint(rel_zero_point.x + point.x - new_zero_point.x,
                                     rel_zero_point.y + point.y - new_zero_point.y)

                def points_equal(first_point, second_point):
                    return (first_point.x == second_point.x and
                            first_point.y == second_point.y)

                if all(points_equal(offset(bulb), known) for bulb, known in known_coordinates.items()):
                    return offset(bulb_to_find)

    return GridPoint(-1,-1)


if __name__ == '__main__':
    cwd = os.getcwd()
    path_to_input = os.path.join(cwd, 'inputs/obscured_airfield.txt')

    with open(path_to_input) as f:
        for line in f:
            u = line.strip()
            vertex, neighbours = u.split('-')
            for neighbour in neighbours.split(','):
                lights[vertex].add(neighbour)
                lights[neighbour].add(vertex)

    center = find_center()
    print(f'Center light is {center}')
    point_2026 = find_light_2026()
    print(f'Light with ID 2026 is at {point_2026.x}, {point_2026.y}')