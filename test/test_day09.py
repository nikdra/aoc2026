import pytest

from src.day09 import (
    calculate_time,
    fill_grid,
    parse_data,
    part1,
    part2,
    shapeDirections,
)

def test_calculate_time():
    board = "F-7\n|#|\nL-J"
    assert calculate_time(parse_data(board)) == 50104


@pytest.mark.parametrize(
        "board, expected",
        [
            ("...#..\n......\nF...F.\nL..7..\n......\n...#..", 290521),
            ("..........\n.|.F..|...\n..|....-..\n...L.F-..J\nL...#...-.\n.....-...|\n..7#L..|..\n|.........\n..||..-.-.\n..........", 1853455)
        ]
)
def test_part1(board, expected):
    assert part1(parse_data(board)) == expected

@pytest.mark.parametrize(
        "board, expected",
        [
            ("...#..\n......\nF...F.\nL..7..\n......\n...#..", 662985),
            ("..........\n.|.F..|...\n..|....-..\n...L.F-..J\nL...#...-.\n.....-...|\n..7#L..|..\n|.........\n..||..-.-.\n..........", 2663193)
        ]
)
def test_part2(board, expected):
    assert part2(parse_data(board)) == expected
