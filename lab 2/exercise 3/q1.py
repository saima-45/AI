import heapq

grid = [
    ['S', '.', '.', '.'],
    ['#', '#', '.', '#'],
    ['.', '.', '.', '.'],
    ['.', '#', '#', 'T']
]

ROWS = len(grid)
COLS = len(grid[0])

for i in range(ROWS):
    for j in range(COLS):
        if grid[i][j] == 'S':
            start = (i, j)
        elif grid[i][j] == 'T':
            goal = (i, j)


def heuristic(pos):
    return abs(goal[0] - pos[0]) + abs(goal[1] - pos[1])


def astar(start, goal):

    priority_queue = []
    heapq.heappush(priority_queue, (0, start))

    came_from = {}
    g_cost = {start: 0}

    while priority_queue:

        _, current = heapq.heappop(priority_queue)

        if current == goal:
            break

        x, y = current

        directions = [(-1,0),(1,0),(0,-1),(0,1)]

        for dx, dy in directions:

            nx, ny = x + dx, y + dy

            if 0 <= nx < ROWS and 0 <= ny < COLS:

                if grid[nx][ny] == '#':
                    continue

                new_cost = g_cost[current] + 1

                if (nx, ny) not in g_cost or new_cost < g_cost[(nx, ny)]:

                    g_cost[(nx, ny)] = new_cost

                    f_cost = new_cost + heuristic((nx, ny))

                    heapq.heappush(priority_queue, (f_cost, (nx, ny)))

                    came_from[(nx, ny)] = current

    path = []
    node = goal

    while node != start:
        path.append(node)
        node = came_from[node]

    path.append(start)
    path.reverse()

    return path


path = astar(start, goal)

print("Shortest Path:")
print(path)

display = [row[:] for row in grid]

for x, y in path:
    if display[x][y] not in ('S', 'T'):
        display[x][y] = '*'

print("\nGrid:")

for row in display:
    print(" ".join(row))