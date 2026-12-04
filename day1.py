import pandas as pd

from utils import import_data


def part1():
    # Load the data from the text file
    data = import_data("data/day1.txt")

    # Count the occurrences of each value in the data
    s = pd.Series(data).astype(int).value_counts()

    # Multiply top 3 most common values
    result = pd.Series(s.index[:3]).prod()

    print("Part1:", result)


def part2():
    # Load the data from the text file
    data = import_data("data/day1.txt")

    # Count the occurrences of each value in the data
    s = pd.Series(data).astype(int).value_counts()

    # Multiply top 3 least common values
    result = pd.Series(s.index[-3:]).prod()

    print("Part2:", result)


if __name__ == "__main__":
    part1()
    part2()
