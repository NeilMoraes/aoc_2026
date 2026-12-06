from utils import import_data


def is_square(points: list[tuple], data) -> bool:
    for point in points:
        y, x = point
        if data[y][x] != "#":
            return False
    return True


def part1():

    # Problem data
    data = import_data("data/day3.txt")
    counter = 0

    # Grid dimensions
    rows = len(data)
    cols = len(data[0])

    for y in range(rows):
        for x in range(cols):
            distance_to_edge = min(rows - y, cols - x)
            if data[y][x] == "#":
                for i in range(1, distance_to_edge):
                    points = [(y, x), (y, x + i), (y + i, x), (y + i, x + i)]
                    if is_square(points, data):
                        counter += 1
    print("Part1:", counter)


def part2():

    # Problem data
    data = import_data("data/day3.txt")
    counter = 0

    # Grid dimensions
    rows = len(data)
    cols = len(data[0])

    for y in range(rows):
        for x in range(cols):
            distance_to_edge = min(rows - y, cols - x)

            if distance_to_edge == 0:
                break

            if data[y][x] == "#":
                for i in range(1, distance_to_edge):
                    points = [(y, x), (y, x + i), (y + i, x), (y + i, x + i)]
                    if is_square(points, data):
                        counter += 1
                    if i > 1:
                        for offset in range(1, i):
                            points = [
                                (y + offset, x),
                                (y, x + i - offset),
                                (y + i, x + offset),
                                (y + i - offset, x + i),
                            ]
                            if is_square(points, data):
                                counter += 1
            else:
                for i in range(1, distance_to_edge):
                    if i > 1:
                        for offset in range(1, i):
                            points = [
                                (y + offset, x),
                                (y, x + i - offset),
                                (y + i, x + offset),
                                (y + i - offset, x + i),
                            ]
                            if is_square(points, data):
                                counter += 1

    print("Part2:", counter)


if __name__ == "__main__":
    part1()
    part2()
