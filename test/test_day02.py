import pytest
from aocd import get_data

from src.day02 import parse_data, part1, part2


def test_parse_data():
    parsed = parse_data("obbvb\n")
    assert parsed == "obbvb"

@pytest.mark.parametrize(
    "data, expected",
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35)
    ]
)
def test_part1(data, expected):
    parsed = parse_data(data)
    assert part1(parsed) == expected

@pytest.mark.parametrize(
    "data, expected",   
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103)
    ]
)
def test_part2(data, expected):
    parsed = parse_data(data)
    assert part2(parsed) == expected