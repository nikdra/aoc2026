from collections import Counter
from functools import reduce

from aocd import get_data, submit


def parse_data(data: str) -> list[int]:
    return [int(line) for line in data.splitlines() if line.strip()]


def part1(data: list[int]) -> int:
    counts = Counter(data)
    return reduce(lambda x,y: x*y, (v for v, _ in counts.most_common(3)))

def part2(data: list[int]) -> int:
    counts = Counter(data)
    return reduce(lambda x,y: x*y, (v for v, _ in counts.most_common()[-3:]))

if __name__ == "__main__":
    data = get_data(day=1, year=2026)
    submit(part1(parse_data(data)), part="a", day=1, year=2026)
    submit(part2(parse_data(data)), part="b", day=1, year=2026)