import os

def press_button(display, button) -> str:
    limit_reached = len(display) > 3
    new_value = display
    button = button.replace('[', '').replace(']', '')
    if '*' in button:
        temp = str(int(new_value) * int(button.replace('*', '')))
        if len(temp) <= 4:
            new_value = temp
    elif '/' in button:
        new_value = str(int(int(new_value) / int(button.replace('/', ''))))
    elif '->' in button:
        new_value = new_value.replace(button[0], button[-1])
    elif 'oct' in button:
        temp = format(int(new_value), 'o')
        if len(temp) <= 4:
            new_value = temp
    elif 'bksp' in button:
        new_value = new_value[:-1] if len(new_value) > 1 else '0'
    elif len(button) == 1 and not limit_reached:
        new_value = new_value + button[0] if new_value != '0' else button[0]
    return str(int(new_value))


def permutate(sequence,  prev_layer=None):
    layer = set()
    for button in sequence:
        if len(prev_layer) == 0:  #
            layer.add(press_button('0', button))
        else:
            for displayed in prev_layer:
                result = press_button(displayed, button)
                layer.add(result)
    return layer


def sum_of_button_sequences(sequence, layers=None):
    sum_of_results = 0
    layer = set()
    all_numbers = set()
    if layers is not None:
        for i in range(layers):
            layer = permutate(sequence, layer)
            all_numbers |= layer
    else:
        while True:
            layer = permutate(sequence, layer)
            new_numbers = layer - all_numbers
            if not new_numbers:
                break
            all_numbers |= layer
    sum_of_results = sum(int(layer) for layer in all_numbers)
    return sum_of_results


if __name__ == '__main__':
    cwd = os.getcwd()
    path_to_input = os.path.join(cwd, '../inputs/rhytmic_factory.txt')
    with open(path_to_input) as f:
        combination = f.readline().strip()

    buttons = combination.split(' ')

    print("Sum of every reachable number in at most 3 presses:", sum_of_button_sequences(buttons, 3))
    print("Sum of every reachable number in at any number of presses:", sum_of_button_sequences(buttons))



