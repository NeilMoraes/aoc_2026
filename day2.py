from unittest import result

from utils import import_data


def part1():
    # Load the data from the text file
    data = import_data("data/day2.txt")

    waypoints = "roygbv"
    result = 0
    instructions = list(data[0])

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

    # Sort data according to custom order oygbvr
    sorted_data = sorted(instructions, key=lambda x: "oygbvr".index(x))

    print("Sorted data:", sorted_data)

    # print("Part2:", result)


if __name__ == "__main__":
    part1()
    # part2()
