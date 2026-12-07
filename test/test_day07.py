import pytest

from src.day07 import get_solution_for_location_from_model, parse_data, solve_map


@pytest.fixture
def data():
    return "A is at 10606,13707\nB is +17,-161 from A\nC is -91,+60 from D\nE is at 10379,13888\nG is +0,-0 from H\nSHOVEL is between F and C\nF is at 9960,13817\nD is between E and B"


@pytest.fixture
def parsed_data(data):
    return parse_data(data)

@pytest.fixture
def model(parsed_data):
    return solve_map(parsed_data)

def test_get_solution_for_location_from_model(model):
    assert get_solution_for_location_from_model(model, "SHOVEL") == "10185,13797"
