
from collections import deque

def shortest_path(start, target, obstacles):

    obstacles = set(obstacles)

    if start in obstacles or target in obstacles:
        return -1, []

    if start == target:
        return 0, [start]

    # Four possible movements
    directions = [
        (0, 1),   # Right
        (0, -1),  # Left
        (1, 0),   # Down
        (-1, 0)   # Up
    ]

    # Create safe search boundaries
    all_points = [start, target] + list(obstacles)

    min_x = min(p[0] for p in all_points) - 1
    max_x = max(p[0] for p in all_points) + 1
    min_y = min(p[1] for p in all_points) - 1
    max_y = max(p[1] for p in all_points) + 1

    queue = deque([(start, 0)])
    visited = {start}

    # Track parents to reconstruct shortest path
    parent = {start: None}

    while queue:

        (x, y), distance = queue.popleft()

        if (x, y) == target:

            path = []
            current = target

            while current is not None:
                path.append(current)
                current = parent[current]

            return distance, path[::-1]

        for dx, dy in directions:

            nx = x + dx
            ny = y + dy

            neighbor = (nx, ny)

            if (min_x <= nx <= max_x and
                min_y <= ny <= max_y and
                neighbor not in obstacles and
                neighbor not in visited):

                visited.add(neighbor)
                parent[neighbor] = (x, y)

                queue.append((neighbor, distance + 1))

    return -1, []


start = (0, 0)
target = (3, 3)

obstacles = {
    (1, 0),
    (1, 1),
    (2, 1)
}

distance, path = shortest_path(
    start, target, obstacles
)

print("Shortest distance:", distance)
print("Shortest path:", path)
