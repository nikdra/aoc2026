import pytest

from src.day06 import get_grid, orient_grid, parse_data, part1


@pytest.fixture
def example_data():
    return parse_data("7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3")

def test_part1(example_data):
    assert part1(example_data) == '6'

def test_orient_grid(example_data):
    oriented = orient_grid(get_grid(example_data), (11, 20), (10,22), (12,20))
    assert oriented['7'] == (12, 22)