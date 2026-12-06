from utils.io import read_matrix
from utils.vector import Vector2
from itertools import combinations

matrix = read_matrix("input.txt")

def part1():
  # count the 'squares' (not rectangles?) by going through the entire
  # forest and checking if there's tree at every corner
  squares = 0
  for r, c, value in matrix.cells_iter():
    if value != '#':
      continue

    max_size = min(matrix.rows - r, matrix.cols - c)

    # we could also store diagonal corners in a set and use that to iterate/check
    # since we are only considering squares, but this is more readable
    for offset in range(1, max_size):
      tr = matrix[r, c + offset]
      bl = matrix[r + offset, c]
      br = matrix[r + offset, c + offset]

      if tr == bl == br == '#':
        squares += 1

  return squares

def part2():
  # rotated squares yey :) 
  # easier to work with points directly in this one
  squares = 0
  points = {
    Vector2(r, c)
    for r, c, value in matrix.cells_iter()
    if value == "#"
  }

  # we check for squares by considering every pair a diagonal of a potential square
  # and check against the other diagonal if it exists
  for a, c in combinations(points, 2):
    midpoint = (a + c) / 2
    half_diagonal = (c - a) / 2
    perpendicular = half_diagonal.perpendicular()

    b = midpoint + perpendicular
    d = midpoint - perpendicular

    if b in points and d in points:
        squares += 1

  return squares // 2 # as we count each diagonal twice

print("Part 1:", part1())
print("Part 2:", part2())
