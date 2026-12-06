import sys
from pathlib import Path

from utils.matrix import Matrix


def read_lines_from_stdin() -> list[str]:
    return [line.rstrip("\n") for line in sys.stdin]


def read_lines_relative(name: str) -> list[str]:
    return Path(__file__).with_name(name).read_text().splitlines()


def read_lines(filename: str | Path) -> list[str]:
    return Path(filename).read_text().splitlines()


def read_lines_here(filename: str, here: str) -> list[str]:
    return (Path(here).with_name(filename)).read_text().splitlines()


def read_matrix(filename: str | Path) -> Matrix[str]:
    lines = read_lines(filename)
    return Matrix.from_lines(lines)


def read_csv_lines_here(filename: str, here: str) -> list[list[str]]:
    return [line.split(",") for line in read_lines_here(filename, here)]
