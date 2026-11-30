from collections import deque


def is_valid(maze, row, col):

    if row < 0 or row >= len(maze):
        return False

    if col < 0 or col >= len(maze[0]):
        return False

    if maze[row][col] == 1:
        return False

    return True


def bfs(maze, start, goal):

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    queue = deque()
    queue.append(start)

    visited = set()
    visited.add(start)

    parent = {}

    found = False

    while queue:

        current = queue.popleft()

        if current == goal:
            found = True
            break

        for direction in directions:

            new_row = current[0] + direction[0]
            new_col = current[1] + direction[1]

            if is_valid(maze, new_row, new_col):

                if (new_row, new_col) not in visited:

                    queue.append((new_row, new_col))
                    visited.add((new_row, new_col))

                    parent[(new_row, new_col)] = current

    path = []

    if found:

        current = goal

        while current != start:

            path.append(current)
            current = parent[current]

        path.append(start)
        path.reverse()

    return path, len(visited)