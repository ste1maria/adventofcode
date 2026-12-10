import os
import re

def press_button(display, button) -> str:
    new_value = display
    button = button.replace('[', '').replace(']', '')
    if '*' in button:
        new_value = str(int(new_value) * int(button.replace('*', '')))
    elif '/' in button:
        new_value = str(int(int(new_value) / int(button.replace('/', ''))))
    elif '->' in button:
        new_value = new_value.replace(button[0], button[-1])
    elif 'oct' in button:
        new_value = format(int(new_value), 'o')
    elif 'bksp' in button:
        new_value = new_value[:-1] if len(new_value) > 1 else '0'
    elif len(button) == 1:
        new_value = new_value + button[0] if new_value != '0' else button[0]
    return new_value


def permutate(sequence,  prev_layer=None):
    layer = list()
    for button in sequence:
        if len(prev_layer) == 0:  #
            layer.append(press_button('0', button))
        else:
            for displayed in prev_layer:
                result = press_button(displayed, button)
                layer.append(result)
    return layer


def sum_of_button_sequences(sequence, layers = 3):
    sum_of_results = 0
    layer = list()
    results = set()
    for i in range(layers):
        layer = permutate(sequence, layer)
        for result in layer:
            results.add(result)
    sum_of_results = sum(int(result) for result in results)
    return sum_of_results


if __name__ == '__main__':
    cwd = os.getcwd()
    path_to_input = os.path.join(cwd, '../inputs/rhytmic_factory.txt')
    with open(path_to_input) as f:
        combination = f.readline().strip()

    buttons = combination.split(' ')

    print(sum_of_button_sequences(buttons))
