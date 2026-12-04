from aocd import get_data, submit


def parse_data(data: str) -> list[str]:
    return data.splitlines()

def shortest_sequence(barcode: str) -> int:
    # okay, quick explanation of what happens here.
    # assume you have a string like "rgbrgbrgbr", and you want to find the shortest sequence that can be repeated to form the string.
    # so you would try to split the string like this:
    # rgb
    # rgb
    # rgb
    # r
    # then you would compare each column to see if they are all the same (or a wildcard character).
    # and this is what we do below: we create the columns and then check if they only contain one unique character (or a wildcard character).
    # the syntax barcode[j::i] is a slice that takes every i-th character starting from index j, which gives us the columns we want to compare.
    for i in range(1, len(barcode)):
        columns = [barcode[j::i] for j in range(i)]
        if all(1 >= len({c for c in column if c != '?'}) for column in columns):
            return i
    return len(barcode)

def part1(data: list[str]) -> int:
    return sum(shortest_sequence(barcode) for barcode in data)

def part2(data: list[str]) -> int:
    # basically part 1, but we find the shortest sequence of just one really long barcode
    return shortest_sequence("".join(data))

if __name__ == "__main__":
    data = get_data(day=4, year=2026)
    submit(part1(parse_data(data)), part="a", day=4, year=2026)
    submit(part2(parse_data(data)), part="b", day=4, year=2026)