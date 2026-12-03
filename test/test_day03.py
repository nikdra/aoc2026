import pytest

from src.day03 import parse_data, part1, part2


@pytest.mark.parametrize(
    "data, expected",
    [
        ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 1),
        (".##..\n.##.#\n.....\n#.##.\n..##.", 2),
        ("#.#.#\n.....\n#.#.#\n.....\n#.#.#", 5),
        ("#####\n#####\n#####\n#####\n#####", 30)
    ]
)
def test_part1(data, expected):
    data = parse_data(data)
    assert part1(data) == expected

@pytest.mark.parametrize(
    "data, expected",
    [
        ("#...#\n.....\n.....\n.....\n#...#", 1),
        (".#...\n....#\n.....\n#....\n...#.", 1),
        ("#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#", 6),
        ("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..", 6),
        ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 5),
        ("#######\n#######\n#######\n#######\n#######\n#######\n#######", 196)
    ]
)
def test_part2(data, expected):
    data = parse_data(data)
    assert part2(data) == expected