from collections import Counter

from aocd import get_data, submit

WAYPOINTS = "roygbv"
WAYPOINT_INDICES = {c: i for i, c in enumerate(WAYPOINTS)}


def parse_data(data: str) -> str:
    return data.strip()

def distance(a: str, b: str) -> int:
    return (WAYPOINT_INDICES[b] - WAYPOINT_INDICES[a]) % len(WAYPOINTS) if a != b else 6

def part1(data: str) -> int:
    return sum(distance(prev, c) for prev, c in zip("r" + data, data))

def part2(data: str) -> int:
    # treat the data as a set of waypoints we have to hit at some point
    # i don't want to figure out the optimal sorting of all this
    # so we use the good ole counter to do calculations for steps in one go
    instructions = Counter(data)
    curr = "r"
    total = 0
    while instructions:
        # figure out which color is the furthest away from the current color
        nxt = max(instructions, key=lambda c: distance(curr, c))
        # remove color from instructions and add the distance to total
        nxt_count = instructions.pop(nxt)
        total += distance(curr, nxt)
        # if we have more than one of that color, we can add the maximum distance for the remaining ones
        nxt_count -= 1
        total += nxt_count * 6  # each additional visit to the same color is 6 steps
        # update the current color to the next one
        curr = nxt
    return total

if __name__ == "__main__":
    data = get_data(day=2, year=2026)
    submit(part1(parse_data(data)), part="a", day=2, year=2026)
    submit(part2(parse_data(data)), part="b", day=2, year=2026)