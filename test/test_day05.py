import pytest

from src.day05 import (
    Instruction,
    parse_data,
    part1,
    part2,
)


@pytest.fixture
def example_data() -> list[Instruction]:
    return parse_data("[9] [*9] [/2] [1->9] [oct] [bksp]")

def test_part1(example_data):
    assert part1(example_data) == 4268

def test_part2(example_data):
    assert part2(example_data) == 35332647