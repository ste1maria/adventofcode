import os

distances = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6
}

colors = list('roygbv')

def get_total_distance(waypoints):
    distance = 0
    max_distance = len(distances)
    previous_waypoint = next(iter(distances))

    for waypoint in waypoints:
        if waypoint not in distances:
            continue

        if waypoint == previous_waypoint:
            increment = len(distances)
        elif distances[waypoint] < distances[previous_waypoint]:
            increment = max_distance - distances[previous_waypoint] + distances[waypoint]
        else:
            increment = distances[waypoint] - distances[previous_waypoint]

        previous_waypoint = waypoint
        distance += increment

    return distance


def get_maximum_distance(waypoints):
    old_route = waypoints
    previous_waypoint = next(iter(distances))
    new_route = ''
    max_distance = 0

    for color in colors:
        if waypoints.count(color) < 1:
            colors.remove(color)

    while len(colors) > 0:
        # first combine all points of this color
        increment = waypoints.count(previous_waypoint)
        new_route += previous_waypoint * increment

        colors.remove(previous_waypoint)
        # find next
        for point in reversed(colors):
            if old_route.count(point) > 0:
                previous_waypoint = point
                break

    distance = get_total_distance(new_route)
    return distance

if __name__ == '__main__':
    cwd = os.getcwd()
    path_to_input = os.path.join(cwd, '../inputs/waypoints.txt')

    with open(path_to_input) as f:
        robot_route = f.readline().strip()

    print(get_total_distance(waypoints=robot_route))

    new_distance = get_maximum_distance(waypoints=robot_route)
    print(new_distance)