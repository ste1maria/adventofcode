import os
from fractions import Fraction

cwd = os.getcwd()
path_to_input = os.path.join(cwd, 'inputs/lava_flows.txt')

instructions = {}
with open(path_to_input) as f:
    for line in f:
        instr = line.strip().split(" is ")
        location = instr[0]
        if location not in instructions:
            instructions[location] = [instr[1]]
        else:
            instructions[location].append(instr[1])

class Location:
    class Point:
        def __init__(self, x, y):
            self.x = x
            self.y = y

    def __init__(self, x:int, y:int):
        self.point = Location.Point(x, y)

    @classmethod
    def from_point_between(cls, a: Location, b: Location):
        return cls((a.point.x + b.point.x) // 2, (a.point.y + b.point.y) // 2)

    @classmethod
    def from_relative_point(cls, coordinates: Location.Point, start_point: Location):
        return cls(start_point.point.x + coordinates.x, start_point.point.y + coordinates.y)

    def __isub__(self, other: Location):
        self.point.x = self.point.x - other.point.x
        self.point.y = self.point.y - other.point.y
        return self


known_points = {}
def find_coordinates(name:str, instructions_list):
    for instruction in instructions_list:
        if "at" in instruction:
            # yay, add to the known locations and return
            x, y = instruction.replace('at ', '').split(',')
            known_points[name] = Location(int(x), int(y))
            # print(f'Found point {name} at {x},{y}')
            return known_points[name]
        elif "from" in instruction:
            coordinates, start_point = instruction.split(" from ")
            x, y = coordinates.replace('+', '').split(',')
            if start_point not in known_points:
                known_points[start_point] = find_coordinates(start_point, instructions[start_point])
            coord = Location.Point(int(x), int(y))
            return Location.from_relative_point(coord, known_points[start_point])
        elif "between" in instruction:
            point_a, point_b = instruction.replace('between ', '').split(' and ')
            if point_a not in known_points:
                known_points[point_a] = find_coordinates(point_a, instructions[point_a])
            if point_b not in known_points:
                known_points[point_b] = find_coordinates(point_b, instructions[point_b])
            return Location.from_point_between(known_points[point_a], known_points[point_b])
    return None


shovel_loc = find_coordinates("SHOVEL", instructions["SHOVEL"])
print(f'Found SHOVEL at {shovel_loc.point.x},{shovel_loc.point.y}' if shovel_loc is not None else 'SHOVEL NOT FOUND')

# second part - separately
class Equation:
    variables: dict[str, Fraction]
    const: tuple[Fraction, Fraction]

    def __init__(self, loc, instruction):
        if "at" in instruction:
            self.variables = {loc : Fraction(1)}
            coordinates = instruction.replace('at ', '').split(',')
            self.const = (Fraction(int(coordinates[0])), Fraction(int(coordinates[1])))
        elif "from" in instruction:
            coord_str, start_point = instruction.split(" from ")
            coordinates = coord_str.replace('+', '').split(',')
            self.const = (Fraction(int(coordinates[0])), Fraction(int(coordinates[1])))
            self.variables = {loc: Fraction(1), start_point : Fraction(-1)}
        elif "between" in instruction:
            point_a, point_b = instruction.replace('between ', '').split(' and ')
            self.variables = {loc:Fraction(2), point_a:Fraction(-1), point_b:Fraction(-1)}
            self.const = (Fraction(0), Fraction(0))

    def __mul__(self, mult :Fraction):
        new = Equation.__new__(Equation)
        new.variables = {v: m * mult for v, m in self.variables.items()}
        new.const = (self.const[0] * mult, self.const[1] * mult)
        return new

    def __itruediv__(self, div: Fraction):
        for variable, multiplier in self.variables.items():
            self.variables[variable] = multiplier / div
        self.const = (self.const[0] / div, self.const[1] / div)
        return self

    def __isub__(self, sub: Equation):
        sub_items = list(sub.variables.items())

        for variable, multiplier in sub_items:
            result = self.variables.get(variable, Fraction(0)) - multiplier
            if result:
                self.variables[variable] = result
            else:
                self.variables.pop(variable, None)
        self.const = (self.const[0] - sub.const[0], self.const[1] - sub.const[1])
        return self

    def get_multiplier(self, name:str):
        return self.variables[name]



def solve_with_gauss(object_name: str) -> Location:
    equations = []
    for loc, instr_list in instructions.items():
        for instruction in instr_list:
            equations.append(Equation(loc, instruction))

    # Gauss elimination
    for eq in equations:
        if not eq.variables:
            continue

        term = next(iter(eq.variables))
        eq /= eq.get_multiplier(term)

        for other_eq in equations:
            if other_eq is not eq and term in other_eq.variables:
                other_eq -= eq * other_eq.get_multiplier(term)

    for eq in equations:
        if next(iter(eq.variables)) is object_name:
            if eq.variables and len(eq.variables) == 1:
                return Location(int(eq.const[0]), int(eq.const[1]))

    return Location(-1, -1)

x_loc = solve_with_gauss("X")
print(f'Found barrel (X) at {x_loc.point.x},{x_loc.point.y}' if x_loc is not None else 'BARREL NOT FOUND')


