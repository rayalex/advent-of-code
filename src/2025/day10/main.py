import re as regex
from dataclasses import dataclass
from itertools import combinations

from utils.io import read_lines_here


@dataclass(frozen=True)
class Machine:
    lights: list[bool]
    buttons: set[
        tuple
    ]  # set of sets? list of sets? list of tuples? so many endless possibilities!!!
    joltages: list[int]  # but why not megajolts? Hm?

    def __repr__(self) -> str:
        return (
            f"[{''.join(['#' if l else '.' for l in self.lights])}] {self.buttons} {self.joltages}"
        )


lines = read_lines_here("input.txt", __file__)
machines: list[Machine] = []


def parse_input():
    for line in lines:
        # extract [#..#] pattern and fill the lights array
        # pattern match is not really needed here, but being pedantic
        lights_str = regex.findall(r"\[([\.|#]+)\]", line)[0]
        lights = [c == "#" for c in lights_str]

        buttons_str = regex.findall(r"\(.+?\)", line)
        buttons = {tuple(map(int, b.strip("()").split(","))) for b in buttons_str}

        joltages_strs = regex.findall(r"\{([^}]*)\}", line)[0]
        joltages = [int(joltage) for joltage in joltages_strs.split(",")]

        machine = Machine(lights=lights, buttons=buttons, joltages=joltages)
        machines.append(machine)


def min_presses(machine: Machine) -> int:
    # pressing the button twice is the same as not pressing it at all (cancels out)
    # so for part1, it's sufficient to evaluate all combinations of buttons
    # and find the minimal one, as search space is very small
    target = machine.lights
    n_lights = len(target)
    n_buttons = len(machine.buttons)

    # try combinations of increasing button lenghts
    for combo_size in range(1, n_buttons + 1):
        for buttons_combo in combinations(machine.buttons, combo_size):
            lights = [False] * n_lights

            # push the button, push, push the button...
            for button_to_push in buttons_combo:
                # flip the light where button indicates
                for light in button_to_push:
                    lights[light] = not lights[light]

            # as we're "counting up", return on first match
            if lights == target:
                return combo_size


def part1():
    return sum(min_presses(machine) for machine in machines)


def min_presses_for_joltage_z3(machine: Machine) -> int:
    from z3 import Int, Optimize, Sum, sat

    target = machine.joltages
    n = len(target)

    buttons = list(machine.buttons)
    m = len(buttons)

    opt = Optimize()

    # press counts (>=0 integers)
    x = [Int(f"x_{i}") for i in range(m)]
    for xi in x:
        opt.add(xi >= 0)

    # For each counter k: sum of presses of buttons that affect k equals target[k]
    for k in range(n):
        opt.add(Sum([x[i] for i, b in enumerate(buttons) if k in b]) == target[k])

    # minimize total presses
    total = Sum(x)
    opt.minimize(total)

    if opt.check() != sat:
        raise ValueError("No solution found")

    model = opt.model()
    return model.eval(total).as_long()


def part2():
    return sum(min_presses_for_joltage_z3(machine) for machine in machines)


parse_input()
print("Part 1:", part1())
print("Part 2:", part2())
