import heapq
from collections import deque
from itertools import count
from math import inf

from aocd import get_data, submit


def parse_data(data: str) -> list[dict[tuple[int, int], str]]:
    return [{(x,y): c for y, line in enumerate(m.splitlines()) for x, c in enumerate(line)} for m in data.split('\n\n')]

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))

def mst(grid: dict[tuple[int, int], str], pos: tuple[int, int]) -> dict[tuple[int, int], int]:
    distances = {pos: 0}
    queue = deque([pos])
    # precompute all moves in the grid
    moves = {
        pos: tuple(
            (pos[0] + dx, pos[1] + dy)
            if grid.get((pos[0] + dx, pos[1] + dy), '#') != '#'
            else pos
            for dx, dy in DIRECTIONS
        )
        for pos, tile in grid.items()
        if tile != '#'
    }
    while queue:
        curr = queue.popleft()
        for direction in range(len(DIRECTIONS)):
            n = moves[curr][direction]
            if grid.get(n, '#') != '#' and n not in distances:
                distances[n] = distances[curr] + 1
                queue.append(n)
    return distances

def nearest_goal(distances: dict[tuple[int, int], int], goals: list[tuple[int, int]]) -> tuple[int, int]:
    # there is only one reachable goal
    return next(g for g in goals if g in distances)

def search(grid: dict[tuple[int, int], str]) -> int:
    # A* algorithm that tracks each position of the robot as a state
    robots = tuple(sorted(pos for pos, tile in grid.items() if tile == '@'))
    goals = [pos for pos, tile in grid.items() if tile == 'S']
    # find the goal for each robot
    goal = tuple(nearest_goal(mst(grid, robot), goals) for robot in robots)
    # dict of distances from each goal state
    goal_distances = tuple(mst(grid, pos) for pos in goal)

    # precompute all moves in the grid
    moves = {
        pos: tuple(
            (pos[0] + dx, pos[1] + dy)
            if grid.get((pos[0] + dx, pos[1] + dy), '#') != '#'
            else pos
            for dx, dy in DIRECTIONS
        )
        for pos, tile in grid.items()
        if tile != '#'
    }

    def heuristic(state: tuple[tuple[int, int], ...]) -> int:
        # heuristic function: the distance from the goal to the current position
        return max(distances[pos] for distances, pos in zip(goal_distances, state))

    # A* algorithm
    best_score = {robots: 0} # keep record of currently best score from the start state to the current state
    queue = [(heuristic(robots), 0, robots)] # f score (estimate of the lowest possible score to the goal from this state), g score, state
    while queue:
        _, score, curr = heapq.heappop(queue)
        if score != best_score.get(curr):
            continue # reject a state that is worse than one we have previously seen
        if curr == goal:
            return score # we have found the goal state
        # for each state we can reach from here
        for direction in range(len(DIRECTIONS)):
            next_state = tuple(moves[pos][direction] for pos in curr)
            next_score = score + 1
            if next_score < best_score.get(next_state, inf):
                # new best score found
                best_score[next_state] = next_score
                # you can try this with setting the heuristic to 0, it will basically lead to a search
                # of the entire search state
                priority = next_score + heuristic(next_state)
                heapq.heappush(
                    queue,
                    (priority, next_score, next_state),
                )
    raise ValueError("No set of moves reaches all goals")

def part1(data: list[dict[tuple[int, int], str]]) -> int:
    res = 1
    for group in data:
        gr_res = 0
        goals = [pos for pos, tile in group.items() if tile == 'S']
        for robot in (pos for pos, tile in group.items() if tile == '@'):
            distances = mst(group, robot)
            gr_res += distances[nearest_goal(distances, goals)]
        res *= gr_res
    return res

def part2(data: list[dict[tuple[int, int], str]]) -> int:
    res = 1
    for group in data:
        res *= search(group)
    return res

if __name__ == '__main__':
    data = get_data(year=2026, day=10)
    submit(part1(parse_data(data)), part = "a", day = 10, year = 2026)
    submit(part2(parse_data(data)), part = "b", day = 10, year = 2026)