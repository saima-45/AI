from heapq import heappush, heappop

locations = {
    'Warehouse': (0, 0),
    'A': (2, 1),
    'B': (4, 3),
    'C': (1, 5)
}

start = 'Warehouse'
houses = {'A', 'B', 'C'}

def distance(a, b):
    x1, y1 = locations[a]
    x2, y2 = locations[b]
    return abs(x1 - x2) + abs(y1 - y2)

def heuristic(current, remaining):
    if not remaining:
        return 0
    nearest = min(distance(current, house) for house in remaining)
    return nearest + len(remaining)

def astar():
    start_state = (start, frozenset(houses))
    pq = []

    heappush(pq, (
        heuristic(start, houses),
        0,
        start_state,
        []
    ))

    visited = set()

    while pq:
        f, g, (current, remaining), path = heappop(pq)

        if (current, remaining) in visited:
            continue

        visited.add((current, remaining))

        if len(remaining) == 0:
            return path + [current], g

        for house in remaining:
            new_remaining = set(remaining)
            new_remaining.remove(house)

            new_g = g + distance(current, house)
            new_f = new_g + heuristic(house, new_remaining)

            heappush(pq, (
                new_f,
                new_g,
                (house, frozenset(new_remaining)),
                path + [current]
            ))

path, cost = astar()

print("Delivery Order:")
for place in path:
    print(place)

print("\nTotal Distance =", cost)