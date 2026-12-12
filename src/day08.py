from math import ceil, sqrt

from aocd import get_data, submit


def parse_data(data: str) -> tuple[str, int, int]:
    seed, start, length = data.splitlines()
    # return the number in each line
    return seed.split()[1], int(start.split()[-1]), int(length.split()[-1])


def part1(seed: str, start: int, length: int) -> str:
    # naive solution: create the password and return the characters in the string
    def recurse(word: str,  step: int):
        if len(word) >= start + length:
            return word[(start-1):(start-1+length)]
        return recurse(word + word[step:(2*step + 1)][::-1], step+1)
    return recurse(seed, 0)


def part2(seed: str, start: int, length: int) -> str:
    # the efficient solution that does not brick your PC (or create a recursion error)
    # we traverse the created string backwards
    # for each index, we calculate the previous index until we arrive at an index in the seed
    def recurse_for_index(i) -> str:
        if i < len(seed):
            # recursion end: we have arrived at the seed
            return seed[i]
        # calculate the step from which this index was created
        # len(seed) + sum_1^K{k} <= index => K = -0.5 + sqrt(0.25 - (2*len(seed) - 2*index)) (resolve sum with gauss and apply binomic formula)
        steps = ceil(-0.5 + sqrt(0.25 - 2*(len(seed) - i - 1))) # big K, this step added K elements from the previous step
        # number of elements in this step (gauss)
        elements = steps * (steps + 1) // 2
        # last index of this block
        endBlock = len(seed) + elements
        # to calculate where this element came from, we reverse the index within the block (first element -> last element and vice versa)
        indexInBlock = endBlock - i - 1
        assert steps > indexInBlock >= 0 # sanity check
        previousFirstIndex = steps - 1 # block that created this character starts at steps-1 (which is why this converges very quickly)
        return recurse_for_index(previousFirstIndex + indexInBlock)
    # create the solution for each necessary index
    return "".join(recurse_for_index(i) for i in range(start-1, start + length - 1)) # zero indexing, so start-1


if __name__ == "__main__":
    data = get_data(day=8, year=2026)
    parsed_data = parse_data(data)
    submit(part1(*parsed_data), part="a", day=8, year=2026)
    seed, start, length = parsed_data
    submit(part2(seed, start + 100000000000000, length), part="b", day=8, year=2026)