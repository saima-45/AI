from heapq import heappush, heappop

grid = [
    ['R', '.', 'D'],
    ['D', '#', '.'],
    ['.', 'D', '.']
]

ROWS = len(grid)
COLS = len(grid[0])

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

robot = None
dirt = set()

for i in range(ROWS):
    for j in range(COLS):
        if grid[i][j] == 'R':
            robot = (i, j)
        elif grid[i][j] == 'D':
            dirt.add((i, j))

def distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def heuristic(position, dirt_left):
    if not dirt_left:
        return 0
    nearest = min(distance(position, d) for d in dirt_left)
    return nearest + len(dirt_left)

def astar():
    start = (robot, frozenset(dirt))
    pq = []

    heappush(pq, (
        heuristic(robot, dirt),
        0,
        start,
        []
    ))

    visited = set()

    while pq:
        f, g, (pos, dirt_left), path = heappop(pq)

        if (pos, dirt_left) in visited:
            continue

        visited.add((pos, dirt_left))

        if len(dirt_left) == 0:
            return path + [pos]

        for dx, dy in directions:
            nx = pos[0] + dx
            ny = pos[1] + dy

            if not (0 <= nx < ROWS and 0 <= ny < COLS):
                continue

            if grid[nx][ny] == '#':
                continue

            new_pos = (nx, ny)
            new_dirt = set(dirt_left)

            if new_pos in new_dirt:
                new_dirt.remove(new_pos)

            new_state = (new_pos, frozenset(new_dirt))
            new_g = g + 1
            new_f = new_g + heuristic(new_pos, new_dirt)

            heappush(pq, (
                new_f,
                new_g,
                new_state,
                path + [pos]
            ))

    return None

solution = astar()

print("Optimal Path:")

for step in solution:
    print(step)

print("\nTotal Steps =", len(solution) - 1)