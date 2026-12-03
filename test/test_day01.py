import pytest
from aocd import get_data

from src.day01 import parse_data, part1, part2


@pytest.fixture()
def example_data():
    return "57\n57\n55\n57\n76\n78\n57\n45\n43\n78\n43\n76\n43\n78\n57\n45\n57\n76\n43\n43\n76"


def test_parse_data(example_data):
    parsed = parse_data(example_data)
    assert parsed == [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]

def test_part1(example_data):
    parsed = parse_data(example_data)
    # Example test for part 1
    assert part1(parsed) == 186276

def test_part2(example_data):
    parsed = parse_data(example_data)
    # Example test for part 2
    assert part2(parsed) == 193050