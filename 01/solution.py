# https://adventofcode.com/2026/day/1

path_input = "input.txt"


def parse_input(path_in):
    with open(path_in, "r") as f:
        return [int(line.strip()) for line in f.readlines()]


def get_most_often(data: list[int]):
    data_counter = dict()

    for nr in data:
        if nr not in data_counter:
            data_counter[nr] = 0
        data_counter[nr] += 1

    sorted_data = sorted(data_counter.items(), key=lambda x: x[1], reverse=True)

    return [item[0] for item in sorted_data]


def multiply_first_3(data: list[int]):
    return data[0] * data[1] * data[2]


def solve_part_1():
    data = parse_input(path_input)
    most_often = get_most_often(data)
    return multiply_first_3(most_often)


def solve_part_2():
    data = parse_input(path_input)
    least_often = list(reversed(get_most_often(data)))
    return multiply_first_3(least_often)


# print(parse_input(path_input))
# print(get_most_often(parse_input(path_input)))
print(solve_part_1())
print(solve_part_2())
