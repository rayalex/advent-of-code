from pathlib import Path
import runpy
import sys
import os

SRC = Path(__file__).resolve().parents[1]

def main() -> None:
    if len(sys.argv) != 3:
        sys.exit("usage: aoc <year> <day>")
    year, day = sys.argv[1], int(sys.argv[2])
    script = SRC / year / f"day{day:02d}" / "main.py"
    if not script.exists():
        sys.exit(f"no solution at {script.relative_to(SRC.parent)}")
    
    os.chdir(script.parent)
    runpy.run_path(str(script), run_name="__main__")
