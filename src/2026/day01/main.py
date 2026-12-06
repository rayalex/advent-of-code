from collections import Counter
from math import prod

from utils.io import read_lines_here

lines = read_lines_here("input.txt", __file__)
counted = Counter(lines)

print("Most common: ", prod(int(value) for value, _ in counted.most_common(3)))
print("Least common: ", prod(int(value) for value, _ in counted.most_common()[-3:]))
