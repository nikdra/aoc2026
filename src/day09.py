import sys

from aocd import get_data, submit

def parse_data(data: str) -> dict[tuple[int, int], str]:
    return {(x,y): c for y, line in enumerate(data.splitlines()) for x, c in enumerate(line.strip())}

def calculate_time(board: dict[tuple[int, int], str]) -> int:
    base: dict[str, int] = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }
    return sum((1 + x*1000 + y) * base.get(c, 0) for (x,y), c in board.items())

def neighbors(point: tuple[int, int]) -> list[tuple[int, int]]:
    x, y = point
    return [(x+d, y) for d in (-1, 1)] + [(x, y+d) for d in (-1, 1)]

shapeDirections: dict[str, tuple[tuple[int, int], tuple[int, int]]] = {
    '|': ((0,1),(0,-1)),
    '-': ((1,0),(-1,0)),
    'F': ((1,0),(0,1)),
    '7': ((-1,0),(0,1)),
    'L': ((0,-1),(1,0)),
    'J': ((-1,0),(0,-1)),
    '#': ((0,0), (0,0))
}

def print_grid(grid: dict[tuple[int, int], str]) -> None:
    xmax, ymax = max(x for x, _ in grid), max(y for _, y in grid)
    for y in range(ymax):
        print("".join(grid[(x,y)] for x in range(xmax)))

def options(point: tuple[int, int], grid: dict[tuple[int, int], str]):
    px, py = point
    opt: list[str] = []
    # assume out of bounds points are obstructions
    ns = [(x,y) for (x,y) in neighbors(point) if grid.get((x,y), '#') != '.'] # only set neighbors play a role
    ins = [(x,y) for (x,y) in ns if any(point == (x+dx, y+dy) for (dx, dy) in shapeDirections[grid.get((x,y), '#')])]
    if len(ins) > 2:
        return []
    outs = [n for n in ns if n not in ins]
    if len(outs) > 2:
        return []
    # i can't be bothered to do this nicely
    for shape, directions in [(s,d) for (s,d) in shapeDirections.items() if s != '#']:
        d1, d2 = directions
        p1, p2 = (px + d1[0], py + d1[1]), (px + d2[0], py + d2[1])
        if len(ins) == 2:
            if p1 in ins and p2 in ins:
                opt.append(shape)
            else:
                continue
        elif len(outs) == 2:
            if p1 not in outs and p2 not in outs:
                opt.append(shape)
            else:
                continue
        elif (len(ins) == 0 or p1 in ins or p2 in ins) and (p1 not in outs and p2 not in outs):
            opt.append(shape)
    return opt

def get_set_pieces(data: dict[tuple[int, int], str]) -> dict[tuple[int, int], str]:
    new = {k:v for k,v in data.items()}
    prev = {}
    while prev != new:
        prev = new.copy()
        for p in (p for p,c in prev.items() if c == '.'):
            opts = options(p, prev)
            if len(opts) == 1:
                new[p] = opts[0]
    return prev

def fill_grid(data: dict[tuple[int, int], str]) -> dict[tuple[int, int], str]:
    tile_count = sum(c != '#' for c in data.values())
    if tile_count == 0:
        raise ValueError("the grid has no tiles")

    def is_consistent(grid: dict[tuple[int, int], str]) -> bool:
        for (x, y), shape in grid.items():
            if shape in ('.', '#'):
                continue
            for dx, dy in shapeDirections[shape]:
                neighbor = (x + dx, y + dy)
                neighbor_shape = grid.get(neighbor, '#')
                if neighbor_shape == '#' or (
                    neighbor_shape != '.'
                    and (-dx, -dy) not in shapeDirections[neighbor_shape]
                ):
                    return False

        unvisited = {
            point for point, shape in grid.items() if shape not in ('.', '#')
        }
        while unvisited:
            component = set()
            stack = [unvisited.pop()]
            closed = True
            while stack:
                point = stack.pop()
                component.add(point)
                x, y = point
                for dx, dy in shapeDirections[grid[point]]:
                    neighbor = (x + dx, y + dy)
                    if grid.get(neighbor, '#') == '.':
                        closed = False
                    elif neighbor in unvisited:
                        unvisited.remove(neighbor)
                        stack.append(neighbor)
            if closed and len(component) != tile_count:
                return False
        return True

    def search(grid: dict[tuple[int, int], str]) -> dict[tuple[int, int], str] | None:
        grid = get_set_pieces(grid)
        if not is_consistent(grid):
            return None

        choices = []
        for point, shape in grid.items():
            if shape == '.':
                possible = options(point, grid)
                if not possible:
                    return None
                choices.append((len(possible), point, possible))

        if not choices:
            return grid

        _, point, possible = min(choices, key=lambda choice: choice[0])
        for shape in possible:
            candidate = grid.copy()
            candidate[point] = shape
            solution = search(candidate)
            if solution is not None:
                return solution
        return None

    solution = search(data.copy())
    if solution is None:
        raise ValueError("no single loop can fill the grid")
    return solution

def part1(data: dict[tuple[int, int], str]) -> int:
    grid = get_set_pieces(data)
    return calculate_time(grid)


def part2(data: dict[tuple[int, int], str]) -> int:
    grid = fill_grid(data)
    return calculate_time(grid)


if __name__ == "__main__":
    data = get_data(day=9, year=2026)
    submit(part1(parse_data(data)), part="a", day=9, year=2026)
    submit(part2(parse_data(data)), part="b", day=9, year=2026)