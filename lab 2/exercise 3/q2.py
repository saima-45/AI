import heapq

initial = (
    (1, 2, 3),
    (4, 0, 6),
    (7, 5, 8)
)

goal = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0)
)

def heuristic(state):
    distance = 0

    for i in range(3):
        for j in range(3):

            tile = state[i][j]

            if tile != 0:

                goal_x = (tile - 1) // 3
                goal_y = (tile - 1) % 3

                distance += abs(i - goal_x) + abs(j - goal_y)

    return distance


def find_blank(state):

    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j


def neighbors(state):

    x, y = find_blank(state)

    moves = [(-1,0),(1,0),(0,-1),(0,1)]

    result = []

    for dx, dy in moves:

        nx = x + dx
        ny = y + dy

        if 0 <= nx < 3 and 0 <= ny < 3:

            new_state = [list(row) for row in state]

            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]

            result.append(tuple(tuple(row) for row in new_state))

    return result


def astar(initial, goal):

    pq = []

    heapq.heappush(pq, (heuristic(initial), 0, initial))

    visited = {}

    parent = {}

    visited[initial] = 0

    while pq:

        f, g, current = heapq.heappop(pq)

        if current == goal:

            path = []

            while current in parent:
                path.append(current)
                current = parent[current]

            path.append(initial)

            return path[::-1]

        for nxt in neighbors(current):

            new_cost = g + 1

            if nxt not in visited or new_cost < visited[nxt]:

                visited[nxt] = new_cost

                parent[nxt] = current

                heapq.heappush(
                    pq,
                    (new_cost + heuristic(nxt), new_cost, nxt)
                )

    return None


solution = astar(initial, goal)

print("Solution Steps:\n")

for step, state in enumerate(solution):

    print("Step", step)

    for row in state:
        print(row)

    print()

print("Total Moves =", len(solution)-1)
print("Initial Heuristic =", heuristic(initial))