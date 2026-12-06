from collections import Counter

from utils.io import read_lines_here

input = read_lines_here("input.txt", __file__)[0]
pattern = "roygbv"


def jump_distance(current: str, target: str) -> int:
    return (pattern.index(target) - pattern.index(current) - 1) % 6 + 1


def part1():
    # TODO: maybe a good candidate for pairwise?
    traveled = 0
    current = pattern[0]
    for c in input:
        traveled += jump_distance(current, c)
        current = c

    return traveled


def part2():
    # interestingly, there's no "g" in input. How curious.
    jumps = Counter(input)
    distance = 0
    current = "r"

    # feels like there might be some pure math solution to this?
    for c in "rvbgyo":  # reverse cyclic, same letter always carry the biggest win (6)
        count = jumps[c]

        if count == 0:
            continue

        distance += jump_distance(current, c)
        distance += (count - 1) * 6
        current = c

    return distance


print(part1())
print(part2())
