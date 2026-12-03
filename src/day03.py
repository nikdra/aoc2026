from aocd import get_data, submit


def parse_data(data: str) -> dict[tuple[int, int], str]:
    return {(x,y): c for y, line in enumerate(data.splitlines()) for x, c in enumerate(line) if c.strip() and c != '.'}

def part1(data: dict[tuple[int, int], str]) -> int:
    total = 0
    for x, y in data:
        for xc in (xs for xs, ys in data if xs > x and ys == y): # find point to the right of x, y
            s = xc - x # length of the square
            total += 1 if (x, y+s) in data and (x+s, y+s) in data else 0 # check if the other two points exist
    return total


def part2(data: dict[tuple[int, int], str]) -> int:
    total = 0
    for x, y in data:
        for xc, yc in ((xs, ys) for xs, ys in data if xs > x and ys >= y): # find point to the right of x, y
            dx = xc - x # x distance
            dy = yc - y # y distance
            # stupid vector math, i'm sure you're smarter than me
            total += 1 if (x - dy, y + dx) in data and (x - dy + dx, y + dx + dy) in data else 0 # check if the other two points exist
    return total


if __name__ == "__main__":
    data = get_data(day=3, year=2026)
    submit(part1(parse_data(data)), part="a", day=3, year=2026)
    submit(part2(parse_data(data)), part="b", day=3, year=2026)