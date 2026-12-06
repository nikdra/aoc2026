from collections import deque
from collections.abc import Callable
from math import sqrt

from aocd import get_data, submit


def parse_data(data: str) -> dict[str, set[str]]:
    # parse the data into a dict with node: edges
    ret: dict[str, set[str]] = {}
    for line in data.splitlines():
        node_id, conns = line.split("-")
        ret[node_id] = set(conns.split(","))
    # while all edges are in the input, they are not complete
    # add missing edge information to the grid
    full: dict[str, set[str]] = {k: v for k, v in ret.items()}
    for v, conn in ret.items():
        for w in conn:
            full[w] = full.get(w, set()).union({v})
    return full


def get_grid(data: dict[str, set[str]]) -> dict[tuple[int, int], str]:
    side_length = int(sqrt(len(data)))
    corners = {id for id, conns in data.items() if len(conns) == 2}

    # manhattan distance from a given node
    def distances_from(start: str) -> dict[str, int]:
        dist = {start: 0}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbor in data[node]:
                if neighbor not in dist:
                    dist[neighbor] = dist[node] + 1
                    queue.append(neighbor)
        return dist

    # select a corner and calculate distances
    corner_a = next(iter(corners))
    dist_a = distances_from(corner_a)
    # adjacent corners have distance of side length - 1
    adjacent_corners = [
        corner
        for corner in corners
        if corner != corner_a and dist_a[corner] == side_length - 1
    ]
    # run the distances from the opposing corners
    corner_b, corner_c = adjacent_corners
    dist_b = distances_from(corner_b)
    dist_c = distances_from(corner_c)
    # each coordinate can be calculated from the distance between the corners (assume A is top left, B is top right and C is bottom left)
    return {
        (
            (dist_a[node] - dist_b[node] + side_length - 1) // 2,
            (dist_a[node] - dist_c[node] + side_length - 1) // 2,
        ): node
        for node in data
    }


def part1(data: dict[str, set[str]]) -> str:
    # find the center of the grid
    grid = get_grid(data)
    mid: int = int(sqrt(len(grid))) // 2  # side length divided by two
    return grid[mid, mid]


def transform_hinge(
    hinge: tuple[int, int],
    transformation: Callable[[int, int], tuple[int, int]],
    point: tuple[int, int],
) -> tuple[int, int]:
    # function to rotate and reflect a point around a hinge point
    (hx, hy), (px, py) = hinge, point
    ox, oy = px - hx, py - hy
    rotx, roty = transformation(ox, oy)
    return hx + rotx, hy + roty


# all possible transformations (some combinations are symmetric)
transformations = [
    lambda x, y: (x, y),  # identity
    lambda x, y: (y, -x),  # 90° rotation
    lambda x, y: (-x, -y),  # 180° rotation
    lambda x, y: (-y, x),  # 270° rotation
    lambda x, y: (x, -y),  # reflection
    lambda x, y: (-y, -x),  # reflection + rotation
    lambda x, y: (-x, y),  # reflection + rotation
    lambda x, y: (y, x),  # reflection + rotation
]


def orient_grid(
    grid: dict[tuple[int, int], str],
    coord1: tuple[int, int],
    coord2: tuple[int, int],
    coord3: tuple[int, int],
) -> dict[str, tuple[int, int]]:
    # for easier management, put the ids as keys and the coordinates as the values
    nodes: dict[str, tuple[int, int]] = {v: k for k, v in grid.items()}
    # get first coordinate
    id1 = nodes["1"]
    # first, translate the grid to the first point
    dx, dy = coord1[0] - id1[0], coord1[1] - id1[1]
    translated: dict[str, tuple[int, int]] = {
        v: (x + dx, y + dy) for v, (x, y) in nodes.items()
    }
    # get the two other points from the translated grid
    id2, id3 = translated["2"], translated["3"]
    # second, rotate and mirror in one go
    # just rotating won't be enough if a mirror is needed
    # find the correct rotation + mirror combination
    transformation = next(
        (
            t
            for t in transformations
            if transform_hinge(coord1, t, id2) == coord2
            and transform_hinge(coord1, t, id3) == coord3
        ),
        None,
    )
    if transformation is None:
        raise ValueError("No rotation or reflection aligns points 1, 2, and 3")
    # apply the transformation to all points
    oriented = {
        node: transform_hinge(coord1, transformation, point)
        for node, point in translated.items()
    }
    # return the node id as the key - for lookup of the result
    return oriented


def part2(data: dict[str, set[str]]) -> str:
    # get the position of node with id 2026 on the oriented grid
    oriented_grid = orient_grid(get_grid(data), (47, 30), (29, 59), (56, 35))
    return ",".join(str(c) for c in oriented_grid["2026"])


if __name__ == "__main__":
    data = get_data(day=6, year=2026)
    submit(part1(parse_data(data)), part="a", day=6, year=2026)
    submit(part2(parse_data(data)), part="b", day=6, year=2026)
