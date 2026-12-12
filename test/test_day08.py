import pytest

from src.day08 import parse_data, part1, part2


@pytest.fixture
def data():
    return "Seed: abcde\nPassword start: 60\nPassword length: 8"

def test_parse_data(data):
    seed, start, length = parse_data(data)
    assert seed == "abcde"
    assert start == 60
    assert length == 8

@pytest.fixture
def parsed_data(data):
    return parse_data(data)

def test_part1(parsed_data):
    assert part1(*parsed_data) == 'dceacbed'

def test_part2_original_steps(parsed_data):
    assert part2(*parsed_data) == 'dceacbed'

def test_part2(parsed_data):
    seed, start, length = parsed_data
    assert part2(seed, start + 100000000000000, length) == "edebcaac"