from collections.abc import Callable
from typing import Generic, TypeVar

T = TypeVar('T')

class Matrix(Generic[T]):
    def __init__(self, data: list[list[T]]):
        self.data = data
        self.rows = len(data)
        self.cols = len(data[0]) if self.rows > 0 else 0

    @staticmethod
    def from_lines(lines: list[str], transform: Callable[[str], T] = lambda x: x) -> 'Matrix[T]':
        data = [[transform(char) for char in line] for line in lines]
        return Matrix(data)
    
    @staticmethod
    def empty(rows: int, cols: int, default: T) -> 'Matrix[T]':
        data = [[default for _ in range(cols)] for _ in range(rows)]
        return Matrix(data)
    
    @staticmethod
    def from_lines_col(lines: list[str], col_transform: Callable[[str], list[T]]) -> 'Matrix[T]':
        data = [col_transform(line) for line in lines]
        return Matrix(data)

    def get(self, row: int, col: int) -> T:
        return self.data[row][col]
    
    def get_row(self, row: int) -> list[T]:
        return self.data[row]
    
    def rows_iter(self):
        for row in self.data:
            yield row

    def cols_iter(self):
        for col in range(self.cols):
            yield [self.data[row][col] for row in range(self.rows)]

    def set(self, row: int, col: int, value: T) -> None:
        self.data[row][col] = value

    def transpose(self) -> 'Matrix[T]':
        transposed_data = [[self.data[j][i] for j in range(self.rows)] for i in range(self.cols)]
        return Matrix(transposed_data)
    
    def submatrix(self, row_start: int, row_end: int, col_start: int, col_end: int) -> 'Matrix[T]':
        sub_data = [row[col_start:col_end] for row in self.data[row_start:row_end]]
        return Matrix(sub_data)

    def in_bounds(self, row: int, col: int) -> bool:
        return 0 <= row < self.rows and 0 <= col < self.cols

    def cells_iter(self):
        for r, row in enumerate(self.data):
            for c, value in enumerate(row):
                yield r, c, value

    def neighbors(self, row: int, col: int, diagonal: bool = False):
        directions = [
            (-1, 0), (1, 0),
            (0, -1), (0, 1)
        ]

        if diagonal:
            directions += [
                (-1, -1), (-1, 1),
                (1, -1), (1, 1)
            ]

        for dr, dc in directions:
            r, c = row + dr, col + dc

            if self.in_bounds(r, c):
                yield r, c
    
    def __repr__(self, sep = '') -> str:
        return '\n'.join([sep.join([str(item) for item in row]) for row in self.data])