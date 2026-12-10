import os

def count_straight_squares(coordinates):
    squares = 0
    for i, tree in enumerate(coordinates):
        current_row = tree[1] # row
        tree_x = tree[0]
        for next_tree in coordinates[i+1:]:
            if next_tree[1] is not current_row: # this is next row
                break
            side = next_tree[0] - tree_x # x

            third = (tree_x, tree[1] + side)
            fourth = (next_tree[0], tree[1] + side)
            if third in coordinates and fourth in coordinates:
                squares += 1
    return squares

def count_all_squares(coordinates):
    squares = 0
    coordinates = sorted(set(coordinates))
    for i, tree in enumerate(coordinates):
        tree_x = tree[0]
        tree_y = tree[1]
        for next_tree in coordinates[i+1:]:
            next_tree_x, next_tree_y = next_tree
            side_x = next_tree_x - tree_x
            side_y = next_tree_y - tree_y
            if (side_x + side_y) & 1:
                continue
            third = ((tree_x + next_tree_x - side_y) >> 1, (tree_y + next_tree_y + side_x) >> 1)
            fourth = ((tree_x + next_tree_x + side_y) >> 1, (tree_y + next_tree_y - side_x) >> 1)
            if third > tree and fourth > tree and third in coordinates and fourth in coordinates:
                squares += 1
    return squares


if __name__ == '__main__':
    cwd = os.getcwd()
    path_to_input = os.path.join(cwd, '../inputs/forest.txt')

    trees = []
    with open(path_to_input) as f:
        row = 0
        for line in f:
            for col, ch in enumerate(line):
                if ch == '#':
                    trees.append((col, row))
            row += 1

    print(count_straight_squares(trees))
    print(count_all_squares(trees))