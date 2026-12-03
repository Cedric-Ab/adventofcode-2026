import math
from dataclasses import dataclass

# https://adventofcode.com/2026/day/3

path_input = "input.txt"


@dataclass
class Pair:
    index_1: int
    index_2: int

    def size(self) -> int:
        return self.index_2 - self.index_1


def parse_line(data: str):
    return [c == "#" for c in data.strip()]


def parse_data(data: str):
    lines = data.strip().splitlines()

    return [parse_line(l) for l in lines]


def parse_data_from_file(path_in):
    with open(path_in, "r") as f:
        return [parse_line(line) for line in f.readlines()]


def get_all_pairs(row: list[bool]) -> list[Pair]:
    pairs = list()
    for i, v in enumerate(row):
        if not v:
            continue

        for j, b in enumerate(row):
            if j <= i or not b:
                continue
            pairs.append(Pair(i, j))

    return pairs


def is_valid_index(l: list, i: int):
    return 0 <= i < len(l)


def get_line_to_check(pairs_per_line: list[list[Pair]], pair: Pair, current_line: int):
    upper = current_line + pair.size()

    if is_valid_index(pairs_per_line, upper):
        return upper
    return None


def get_numsquares_for_pair(pairs_per_line: list[list[Pair]], line_index: int, pair_index: int):
    pair: Pair = pairs_per_line[line_index][pair_index]

    line_to_check = line_index + pair.size()

    if not is_valid_index(pairs_per_line, line_to_check):
        return 0
    elif pair in pairs_per_line[line_to_check]:
        return 1
    else:
        return 0


def get_num_squares(data: list[list[bool]]):
    pairs_per_line = [get_all_pairs(l) for l in data]

    counter = 0

    for i in range(len(pairs_per_line)):
        for j in range(len(pairs_per_line[i])):
            counter += get_numsquares_for_pair(pairs_per_line, i, j)

    return counter


def check_examples_part_1():
    example_data = {
        """
    #...#
    .....
    .....
    .....
    #...#
        """: 1,
        """
    .#..#
    .....
    .....
    .#..#
    .....
        """: 1,
        """
    .....
    .....
    .##..
    .##..
    .....
        """: 1,
        """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
        """: 1,
        """
    #..#
    .##.
    .##.
    #..#
        """: 2,
        """
    #...#
    .....
    ..#.#
    .....
    #.#.#
        """: 2,
        """
    #...#..
    .......
    ..#...#
    .......
    #...#..
    .......
    ..#...#
        """: 2,
        """
    .##..
    .##.#
    .....
    #.##.
    ..##.
        """: 2,
        """
    #.#.#
    .....
    #.#.#
    .....
    #.#.#
        """: 5,
        """
    #####
    #####
    #####
    #####
    #####
        """: 30
    }

    for ex_data, expected in example_data.items():
        calculated = get_num_squares(parse_data(ex_data))
        assert calculated == expected, f"Expected {expected} but got {calculated} for input:\n{ex_data}"


def solve_part_1():
    data = parse_data_from_file(path_input)
    return get_num_squares(data)


print(solve_part_1())
