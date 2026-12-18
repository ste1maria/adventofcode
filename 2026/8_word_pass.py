import os
from math import isqrt

input_data = {}

cwd = os.getcwd()
path_to_input = os.path.join(cwd, 'inputs/word_pass.txt')
with open(path_to_input) as f:
    for line in f:
        if line.strip() == '':
            continue
        key, value = line.strip().split(": ")
        input_data[key] = value

# Part 1
def extend_seed_simple(seed, min_target_length) -> str:
    extended_seed = seed
    n = 0

    while len(extended_seed) <= min_target_length:
        n += 1
        part = extended_seed[n - 1 : 2 * n - 1]
        extended_seed += part[::-1]

    return extended_seed


def extract_password_wrong_parameters():
    seed = input_data.get('Seed', '')
    if seed == '':
        raise ValueError('No seed in input data')

    pass_start = int(input_data.get('Password start', -1))
    if pass_start == -1:
        raise ValueError('Password start position not in input data')

    pass_len = int(input_data.get('Password length', -1))
    if pass_len == -1:
        raise ValueError('Password length not in input data')

    full_line = extend_seed_simple(seed, pass_start + pass_len)

    return full_line[pass_start - 1 : pass_start - 1 + pass_len]

print(f'Password from the first part (which is wrong) is "{extract_password_wrong_parameters()}"')

# Part 2
def get_iteration(position : int) -> int:
    return (isqrt(1 + 8 * position) + 1) // 2

def get_block_end(iteration : int) -> int:
    return iteration * (iteration + 1) // 2

def find_letter(pos: int, seed: str) -> str:
    if pos < len(seed):
        return seed[pos]

    pos_in_extension = pos - len(seed)
    iteration = get_iteration(pos_in_extension)
    current_block_end = get_block_end(iteration) - 1 + len(seed)
    offset_from_end = current_block_end - pos
    source_pos = (iteration - 1) + offset_from_end

    return find_letter(source_pos, seed)

# def extract_password_part2():
pass_offset = 100000000000000
def extract_password() -> str:
    seed = input_data.get('Seed', '')
    if seed == '':
        raise ValueError('No seed in input data')

    pass_start = int(input_data.get('Password start', -1)) - 1
    if pass_start == -1:
        raise ValueError('Password start position not in input data')

    pass_len = int(input_data.get('Password length', -1))
    if pass_len == -1:
        raise ValueError('Password length not in input data')

    pass_start += pass_offset
    password = ''.join(find_letter(pass_start + i, seed) for i in range (0, pass_len))
    return password

print(f'Real password is "{extract_password()}"')

