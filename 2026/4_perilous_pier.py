import os

colors = 'roygbv'

def count_minimum_instructions_list(barcode):
    barcode_len = len(barcode)
    instructions = 0
    for num_instructions in range(1, barcode_len + 1):
        matches = True # holds whether the char at the next position matches the previous
        for instr in range(num_instructions):
            slot = None
            for i in range(instr, barcode_len, num_instructions): # for each instruction in the group of N instructions
                                                                  # the next position is a multiple
                color = barcode[i]
                if color == '?':
                    continue
                if slot is None:
                    slot = color
                elif slot != color:
                    matches = False
                    break
            if not matches:
                break # go to the next assumed num of instructions
        if matches:
            instructions = num_instructions
            break
    return instructions

def count_minimum_instructions(barcode):
    barcode_len = len(barcode)
    instructions = 0
    return instructions

if __name__ == '__main__':
    cwd = os.getcwd()
    path_to_input = os.path.join(cwd, '../inputs/pier.txt')

    barcodes =[]
    with open(path_to_input) as f:
        for line in f:
            barcodes.append(line.strip())

    total_instructions = 0
    for barcode in barcodes:
        total_instructions += count_minimum_instructions_list(barcode.strip())

    print(total_instructions)

    barcode = "".join(barcodes)
    print(count_minimum_instructions_list(barcode))
