from heapq import heappush, heappop

maze = [
    "#########",
    "#S....K.#",
    "###D#####",
    "#......G#",
    "#########"
]

ROWS = len(maze)
COLS = len(maze[0])

directions = [(-1,0),(1,0),(0,-1),(0,1)]

start = key = goal = None

for i in range(ROWS):
    for j in range(COLS):
        if maze[i][j] == 'S':
            start = (i, j)
        elif maze[i][j] == 'K':
            key = (i, j)
        elif maze[i][j] == 'G':
            goal = (i, j)

def distance(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def heuristic(position, has_key):
    if has_key:
        return distance(position, goal)
    return distance(position, key) + distance(key, goal)

def astar():
    start_state = (start, False)

    pq = []
    heappush(pq, (
        heuristic(start, False),
        0,
        start_state,
        []
    ))

    visited = set()

    while pq:
        f, g, (pos, has_key), path = heappop(pq)

        if (pos, has_key) in visited:
            continue

        visited.add((pos, has_key))

        if pos == goal and has_key:
            return path + [pos], g

        for dx, dy in directions:
            nx = pos[0] + dx
            ny = pos[1] + dy

            if not (0 <= nx < ROWS and 0 <= ny < COLS):
                continue

            cell = maze[nx][ny]

            if cell == '#':
                continue

            if cell == 'D' and not has_key:
                continue

            new_has_key = has_key or (cell == 'K')
            new_pos = (nx, ny)

            new_g = g + 1
            new_f = new_g + heuristic(new_pos, new_has_key)

            heappush(pq, (
                new_f,
                new_g,
                (new_pos, new_has_key),
                path + [pos]
            ))

    return None

result = astar()

if result:
    path, cost = result
    print("Path:")
    for step in path:
        print(step)
    print("\nTotal Steps =", cost)
else:
    print("No path found.")