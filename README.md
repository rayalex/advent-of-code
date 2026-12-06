# Advent Of Code

> [!CAUTION]
> Contains Spoilers!

Solutions live in `src/<year>/dayNN/main.py`, with that day's input next to it.
Shared helpers are in `src/utils/`.

## Running

```sh
uv sync                 # create .venv and install deps
uv run aoc 2025 1       # run src/2025/day01/main.py
uv run src/2025/day01/main.py   # same thing, by path
```

## Linting & formatting

[Ruff](https://docs.astral.sh/ruff/) is installed as a dev dependency (config in `pyproject.toml`).

```sh
uv run ruff check           # lint
uv run ruff check --fix     # lint and apply safe fixes
uv run ruff format          # format
```
