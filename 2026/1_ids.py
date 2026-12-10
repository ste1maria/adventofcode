import os
import operator
import math


if __name__ == '__main__':
    cwd = os.getcwd()
    path_to_input = os.path.join(cwd, '../inputs/ids.txt')
    input_file = []

    with open(path_to_input) as f:
        for line in f:
            input_file.append(int(line.strip()))

    ids = {}

    for id in input_file:
        if id not in ids:
            ids[id] = 1
        else:
            ids[id] += 1

    i = 3
    maxes = []
    temp_ids = ids
    while i > 0:
        max_id = max(ids.items(), key=operator.itemgetter(1))[0]
        temp_ids.pop(max_id)
        maxes.append(max_id)
        i -= 1

    print(math.prod(maxes))

    i = 3
    mins = []
    temp_ids = ids
    while i > 0:
        min_id = min(ids.items(), key=operator.itemgetter(1))[0]
        temp_ids.pop(min_id)
        mins.append(min_id)
        i -= 1

    print (math.prod(mins))