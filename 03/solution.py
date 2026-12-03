import math
from dataclasses import dataclass

# https://adventofcode.com/2026/day/3

path_input = "input.txt"


@dataclass(order=True, unsafe_hash=True)
class Vector:
    x: int
    y: int

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def length(self) -> float:
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def angle(self) -> float:
        return math.atan2(self.y, self.x)

    def is_right_angled(self):
        angle = self.angle()
        angle %= math.pi / 2
        return math.isclose(angle, 0, abs_tol=1e-9) or math.isclose(angle, math.pi / 2, abs_tol=1e-9)

    def distance_to(self, other) -> float:
        return (self - other).length()

    def angle_between(self, other) -> float:
        return abs(self.angle() - other.angle())

    def turned_90(self):
        return Vector(-self.y, self.x)


@dataclass
class PotentialSquare:
    corners: list[Vector]

    def __init__(
            self,
            corner_1: Vector,
            corner_2: Vector,
            corner_3: Vector,
            corner_4: Vector
    ):
        # noinspection PyTypeChecker
        self.corners = sorted([corner_1, corner_2, corner_3, corner_4])

    @staticmethod
    def _is_square(corners: list[Vector]) -> bool:
        side_length1: float = corners[0].distance_to(corners[1])
        side_length2: float = corners[1].distance_to(corners[2])
        side_length3: float = corners[2].distance_to(corners[3])
        side_length4: float = corners[3].distance_to(corners[0])

        diagonal_length1: float = corners[0].distance_to(corners[2])
        diagonal_length2: float = corners[1].distance_to(corners[3])

        result = (math.isclose(side_length1, side_length2) and math.isclose(side_length2, side_length3) and
                  math.isclose(side_length3, side_length4) and math.isclose(side_length4, side_length1) and
                  math.isclose(diagonal_length1, diagonal_length2))
        # print(f"Checking if corners {corners} form a square: {result}")
        return result

    @staticmethod
    def _can_be_square(corners: list[Vector]) -> list[Vector] | None:
        if PotentialSquare._is_square(corners):
            return corners
        corners[1], corners[2] = corners[2], corners[1]
        if PotentialSquare._is_square(corners):
            return corners
        corners[2], corners[3] = corners[3], corners[2]
        if PotentialSquare._is_square(corners):
            return corners
        return None

    def is_square(self) -> bool:
        return PotentialSquare._can_be_square(self.corners) is not None

    def is_straight_square(self):
        corners = PotentialSquare._can_be_square(self.corners)
        if corners is None:
            return False
        return (corners[0] - corners[1]).is_right_angled()

    def __hash__(self):
        return hash(tuple(self.corners))


def parse_line(data: str):
    return [c == "#" for c in data.strip()]


def parse_data(data: str) -> list[list[bool]]:
    lines = data.strip().splitlines()

    return [parse_line(l) for l in lines]


def parse_data_from_file(path_in) -> list[list[bool]]:
    with open(path_in, "r") as f:
        return [parse_line(line) for line in f.readlines()]


def convert_data_into_vectors(data: list[list[bool]]) -> list[Vector]:
    vectors = []
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j]:
                vectors.append(Vector(i, j))
    return vectors


def build_all_potential_squares(potential_corners: list[Vector], checker) -> set[PotentialSquare]:
    potential_square_counter = 0

    squares = set()
    for i in range(len(potential_corners)):
        for j in range(i + 1, len(potential_corners)):
            for k in range(j + 1, len(potential_corners)):
                for l in range(k + 1, len(potential_corners)):
                    potential_square_counter += 1
                    potential_square = PotentialSquare(potential_corners[i], potential_corners[j],
                                                       potential_corners[k], potential_corners[l])
                    if checker(potential_square):
                        squares.add(potential_square)

    print(f"Built {len(squares):3} squares from {len(potential_corners):4} corners "
          f"after checking {potential_square_counter:8} combinations.")
    return squares


def build_all_squares(potential_corners: list[Vector]) -> set[PotentialSquare]:
    potential_square_counter = 0
    valid_squares_counter = 0

    print(f"Building all squares...")
    print(f"{len(potential_corners):6} potential corners to check...")

    # squares = set()
    squares = []
    for i in range(len(potential_corners)):
        print(f"Checking corner {i + 1:6} of {len(potential_corners):4}: "
              f"found {valid_squares_counter:6} valid squares so far...")

        corner_i = potential_corners[i]
        for j in range(i + 1, len(potential_corners)):

            corner_j = potential_corners[j]
            side_i_j = corner_j - corner_i
            other_side = side_i_j.turned_90()

            potential_square_counter += 1

            corner_3 = corner_i + other_side
            corner_4 = corner_j + other_side
            if corner_3 in potential_corners and corner_4 in potential_corners:
                squares.append(PotentialSquare(corner_i, corner_j, corner_3, corner_4))
            corner_3 = corner_i - other_side
            corner_4 = corner_j - other_side
            if corner_3 in potential_corners and corner_4 in potential_corners:
                squares.append(PotentialSquare(corner_i, corner_j, corner_3, corner_4))

    valid_squares_counter = len(squares)
    squares = set(squares)

    print(f"{potential_square_counter:6} squares calculated")
    print(f"{valid_squares_counter:6} valid squares")
    print(f"{len(squares):6} unique squares")

    for s in squares:
        if not s.is_square():
            raise Exception(f"Found a square that is not a square: {s}")

    return squares


def build_all_straight_squares(potential_corners: list[Vector]) -> set[PotentialSquare]:
    early_continue_counter = 0
    calculated_corner_counter = 0
    safed_iterations = 0
    potential_square_counter = 0
    valid_squares_counter = 0

    print(f"Building all straight squares...")
    print(f"{len(potential_corners):6} potential corners to check...")

    squares = set()
    for i in range(len(potential_corners)):
        corner_i = potential_corners[i]
        for j in range(i + 1, len(potential_corners)):
            corner_j = potential_corners[j]
            distance_i_j = corner_i.distance_to(corner_j)

            checked_corner_4 = []
            for k in range(j + 1, len(potential_corners)):
                corner_k = potential_corners[k]

                if any([c in checked_corner_4 for c in [corner_i, corner_j, corner_k]]):
                    safed_iterations += 1
                    continue
                checked_corner_4.append(corner_k)

                distance_i_k = corner_i.distance_to(corner_k)
                distance_j_k = corner_j.distance_to(corner_k)

                if math.isclose(distance_i_j, distance_j_k):
                    side1 = corner_i - corner_j
                    side2 = corner_j - corner_k
                elif math.isclose(distance_i_j, distance_i_k):
                    side1 = corner_i - corner_j
                    side2 = corner_i - corner_k
                elif math.isclose(distance_j_k, distance_i_k):
                    side1 = corner_j - corner_i
                    side2 = corner_j - corner_k
                else:
                    early_continue_counter += 1
                    continue

                if not side1.is_right_angled() or not side2.is_right_angled():
                    early_continue_counter += 1
                    continue

                if math.isclose(distance_i_j, distance_j_k):
                    corner_4 = corner_k + side1
                elif math.isclose(distance_i_j, distance_i_k):
                    corner_4 = corner_k - side1
                elif math.isclose(distance_j_k, distance_i_k):
                    corner_4 = corner_i + side2
                else:
                    raise Exception("This should never happen.")

                calculated_corner_counter += 1

                checked_corner_4.append(corner_4)

                if corner_4 in potential_corners:
                    potential_square_counter += 1
                    potential_square = PotentialSquare(corner_i, corner_j, corner_k, corner_4)
                    if potential_square.is_straight_square():
                        valid_squares_counter += 1
                        squares.add(potential_square)

    print(f"{early_continue_counter:8} early continues")
    print(f"{calculated_corner_counter:8} calculated corners")
    print(f"{safed_iterations:8} safed iterations")
    print(f"{potential_square_counter:6} potential squares")
    print(f"{valid_squares_counter:6} valid squares")
    print(f"{len(squares):6} unique squares")

    return squares


def get_num_straight_squares(points: list[Vector]) -> int:
    squares = build_all_straight_squares(points)
    return len(squares)


def get_num_squares(points: list[Vector]) -> int:
    squares = build_all_squares(points)
    return len(squares)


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
        calculated = get_num_straight_squares(convert_data_into_vectors(parse_data(ex_data)))
        assert calculated == expected, f"Expected {expected} but got {calculated} for input:\n{ex_data}"


def check_examples_part_2():
    example_data = {
        """
    #...#
    .....
    .....
    .....
    #...#
        """: 1,
        """
    .#...
    ....#
    .....
    #....
    ...#.
        """: 1,
        """
    ..#..
    .....
    #...#
    .....
    ..#..
        """: 1,
        """
    ....#..
    .......
    #......
    .......
    ......#
    .......
    ..#....
        """: 1,
        """
    #..#..#
    .......
    .......
    #..#..#
    .......
    .......
    #..#..#
        """: 6,
        """
    ..#....
    ....#..
    .#....#
    ...#...
    #....#.
    ..#....
    ....#..
        """: 6,
        """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
        """: 5,
        """
    #######
    #######
    #######
    #######
    #######
    #######
    #######
        """: 196
    }

    for ex_data, expected in example_data.items():
        calculated = get_num_squares(convert_data_into_vectors(parse_data(ex_data)))
        assert calculated == expected, f"Expected {expected} but got {calculated} for input:\n{ex_data}"


def solve_part_1():
    data = parse_data_from_file(path_input)
    points = convert_data_into_vectors(data)
    return get_num_straight_squares(points)


def solve_part_2():
    data = parse_data_from_file(path_input)
    points = convert_data_into_vectors(data)
    return get_num_squares(points)


# check_examples_part_1()
# print(solve_part_1())

# check_examples_part_2()
print(solve_part_2())
