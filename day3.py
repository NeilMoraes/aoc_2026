from utils import import_data


def get_coordinates(data) -> list[tuple]:
    """Return points (y, x)"""
    points = []
    for y in range(len(data)):
        for x in range(len(data[0])):
            if data[y][x] == "#":
                points.append((y, x))
    return points


def is_square(points: list[tuple], data) -> bool:
    for point in points:
        y, x = point
        if data[y][x] != "#":
            return False
    return True


def expand_square(start_point: tuple, data):

    counter = 0

    y, x = start_point
    max_y = len(data)
    max_x = len(data[0])

    max_dim = min(max_y - y, max_x - x)

    for i in range(1, max_dim):
        points = [(y, x), (y, x + i), (y + i, x), (y + i, x + i)]
        if is_square(points, data):
            counter += 1
    return counter


def part1():
    # Load the data from the text file
    data = import_data("data/day3.txt")
    total_squares = 0

    points = get_coordinates(data)
    for point in points:
        total_squares += expand_square(start_point=point, data=data)

    print("Part1:", total_squares)


def part2():
    # Load the data from the text file
    data = import_data("data/day3_sample.txt")
    result = 0
    print("Part2:", result)


if __name__ == "__main__":
    part1()
    part2()
