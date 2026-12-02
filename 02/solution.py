# https://adventofcode.com/2026/day/2

pattern = "roygbv"

path_input = "input.txt"


def index_of(location: str):
    return pattern.index(location)


def get_distance_to_end(location: str):
    return len(pattern) - index_of(location) - 1


def get_distance_to(current: str, destination: str):
    if current == destination:
        return len(pattern)

    curr = index_of(current)
    dest = index_of(destination)

    if curr < dest:
        return dest - curr

    return get_distance_to_end(current) + 1 + dest


def calculate_total_distance(route: list[tuple[str, str]]):
    total_distance = 0

    for current, destination in route:
        total_distance += get_distance_to(current, destination)

    return total_distance


def parse_into_route(data: str):
    route = [("r", data[0])]
    for i in range(len(data) - 1):
        route.append((data[i], data[i + 1]))
    return route


def read_file(path_in):
    with open(path_in, "r") as f:
        return [line.strip() for line in f.readlines()]


def solve_part_1():
    program = read_file(path_input)[0]
    route = parse_into_route(program)
    return calculate_total_distance(route)


def make_length_max(program: str):
    color_orders = ["r"] + [c for c in reversed(pattern[1:])]

    new_program = ""

    for color in color_orders:
        new_program += color * program.count(color)

    return new_program


def get_max_length(program: str):
    return calculate_total_distance(parse_into_route(make_length_max(program)))


def solve_part_2():
    program = read_file(path_input)[0]
    return get_max_length(program)


# print(calculate_total_distance(parse_into_route("obbvb")), f"({16})")
# print(calculate_total_distance(parse_into_route("roygbv")), f"({11})")
# print(calculate_total_distance(parse_into_route("vbgyor")), f"({30})")
# print(calculate_total_distance(parse_into_route("vvvvvv")), f"({35})")

# print(make_length_max("vrvbvg"))
# print(get_max_length("vrvbvg"))
# print(get_max_length("groovyyoyo"))
# print(get_max_length("roygbvroygbvroygbv"))

print(solve_part_1())
print(solve_part_2())
