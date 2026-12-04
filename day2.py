from unittest import result

from utils import import_data


def part1():
    # Load the data from the text file
    data = import_data("data/day2.txt")
    instructions = list(data[0])

    waypoints = "roygbv"
    result = 0

    for instruction in instructions:

        distance = waypoints.index(instruction)

        if distance > 0:
            waypoints = waypoints[distance:] + waypoints[:distance]
        else:
            distance = 6

        result += distance

    print("Part1:", result)


def part2():
    # Load the data from the text file
    data = import_data("data/day2.txt")
    instructions = list(data[0])

    # Sort instructions according to custom order oygbvr
    instructions = sorted(instructions, key=lambda x: "rvbgyo".index(x))

    # Reuse part 1
    waypoints = "roygbv"
    result = 0

    for instruction in instructions:

        distance = waypoints.index(instruction)

        if distance > 0:
            waypoints = waypoints[distance:] + waypoints[:distance]
        else:
            distance = 6

        result += distance

    print("Part2:", result)


if __name__ == "__main__":
    part1()
    part2()
