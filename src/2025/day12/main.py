from utils.io import read_lines_here

# hardcode the shapes so we don't have to parse them from file (it sucks)
shapes = [
    # 0
    """
  ###
  ##.
  #..
  """,
    # 1
    """
  ##.
  .##
  ..#
  """,
    # 2
    """
  ##.
  .##
  ..#
  """,
    # 3
    """
  ###
  .##
  .##
  """,
    # 4
    """
  ###
  #..
  ###
  """,
    # 5
    """
  ###
  .#.
  ###
  """,
]

# get the number of # for shape fill counts
shapes_with_fills = []
for shape in shapes:
    # clean up the shape lines, join into one string without newlines, and count the #
    clean_shape = shape.strip().replace("\n", "")
    fill_count = clean_shape.count("#")
    shapes_with_fills.append((clean_shape, fill_count))

lines = read_lines_here("input.txt", __file__)


def part1() -> int:
    # format of the line 40x42: 30 30 28 31 29 33
    fitting_regions = 0
    for line in lines:
        dims = line.strip().split(":")[0]
        width, height = map(int, dims.split("x"))
        size = width * height
        shape_counts = [int(dim) for dim in line.strip().split(":")[1].strip().split(" ")]

        print("Processing region:", width, "x", height, "with shapes", shape_counts)

        area_with_max = sum(
            shape * 9 for shape in shape_counts
        )  # max area per shape is 9 (# of cells)

        # to check for perfect fit, we match the index of shape_count with shapes_with_fills
        area_with_perfect = sum(
            shape_counts[i] * shapes_with_fills[i][1] for i in range(len(shape_counts))
        )

        print("Shape area", size)
        print("Area with max fills:", area_with_max, "Area with perfect fills:", area_with_perfect)
        if area_with_max <= size and area_with_perfect <= size:
            fitting_regions += 1

    return fitting_regions


def part1_simple() -> int:
    # # simpler version, just count the regions that can fit all shapes at max fills
    answer = 0
    for line in lines:
        for parts in [line.strip().split()]:
            size = [int(x) for x in parts[0][:-1].split("x")]
            area = size[0] * size[1]
            presents = sum(int(x) for x in parts[1:])
            answer += 1 if area >= presents * 9 else 0

    return answer


print("Part 1:", part1())
print("Part 1 Simple:", part1_simple())
