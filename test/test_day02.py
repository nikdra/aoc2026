import pytest
from aocd import get_data

from src.day02 import parse_data, part1, part2


@pytest.fixture()
def example_data():
    return "obbvb\n"


def test_parse_data(example_data):
    parsed = parse_data(example_data)
    assert parsed == "obbvb"

def test_part1(example_data):
    parsed = parse_data(example_data)
    # Example test for part 1
    assert part1(parsed) == 16
    assert part1("roygbv") == 11
    assert part1("vbgyor") == 30
    assert part1("vvvvvv") == 35

def test_part2():
    # Example test for part 2
    assert part2("rybryb") == 32
    assert part2("vrvbvg") == 33
    assert part2("groovyyoyo") == 55
    assert part2("roygbvroygbvroygbv") == 103