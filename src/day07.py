import re
from fractions import Fraction

from aocd import get_data, submit
from z3 import ArithRef, ModelRef, Real, Solver, sat

PATTERN_EXACT = re.compile(r"\w+ is at (\d+),(\d+)")
PATTERN_FROM = re.compile(r"\w+ is (\+|-)(\d+),(\+|-)(\d+) from (\w+)")
PATTERN_BETWEEN = re.compile(r"\w+ is between (\w+) and (\w+)")


def parse_data(data: str) -> list[str]:
    # basically we have to go through all instructions one at a time
    # for part 1, you can do a naive thing where you recurse through the input starting at the line with SHOVEL
    # for part 2 however, it can be that a location appears multiple times on the lhs of an instruction
    return data.splitlines()


def get_variables_for_name(name: str) -> tuple[ArithRef, ArithRef]:
    # helper function to create variables for z3 solver
    # to get the correct solution, we actually have to use real here
    # even if the solutions to the puzzles are integers
    # the intermediate points are real numbers, not integers
    return Real(f"{name}_x"), Real(f"{name}_y")


def solve_map(data: list[str]) -> ModelRef:
    # solve a bunch of linear equations with z3
    s = Solver()

    for line in data:
        current = line.split(" ")[0]
        cx, cy = get_variables_for_name(current)
        match = PATTERN_EXACT.match(line)
        if match:
            # exact location given in input
            x, y = match.groups()
            s.add(cx == x, cy == y)
            continue
        match = PATTERN_FROM.match(line)
        if match:
            # location given from another location
            sx, dx, sy, dy, target = match.groups()
            dx, dy = int(sx + dx), int(sy + dy)
            tx, ty = get_variables_for_name(target)
            s.add(tx + dx == cx, ty + dy == cy)
            continue
        match = PATTERN_BETWEEN.match(line)
        if match:
            # location is in the middle of two points
            refA, refB = match.groups()
            rax, ray = get_variables_for_name(refA)
            rbx, rby = get_variables_for_name(refB)
            s.add(cx * 2 == (rax + rbx), cy * 2 == (ray + rby))
            continue
        raise ValueError(f"Unknown instruction: {line}")

    # find a model (check for satisfiability)
    if s.check() != sat:
        raise RuntimeError("No solution found for equations!")

    # return the model
    return s.model()


def get_solution_for_location_from_model(model: ModelRef, solutionFor: str) -> str:
    # get the solution for a location from a model
    # assumes model uses the same convention as we defined in get_variables_for_name
    sfx, sfy = get_variables_for_name(solutionFor)
    return (
        str(int(Fraction(str(model.eval(sfx, model_completion=True)))))
        + ","
        + str(int(Fraction(str(model.eval(sfy, model_completion=True)))))
    )


def part1(model: ModelRef) -> str:
    # refactored version since part2 is the general solution
    return get_solution_for_location_from_model(model, "SHOVEL")


def part2(model: ModelRef) -> str:
    return get_solution_for_location_from_model(model, "X")


if __name__ == "__main__":
    data = get_data(day=7, year=2026)
    model = solve_map(parse_data(data))
    submit(part1(model), part="a", day=7, year=2026)
    submit(part2(model), part="b", day=7, year=2026)
