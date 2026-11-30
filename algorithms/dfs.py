def is_valid(maze, row, col):

    if not maze or not maze[0]:
        return False

    if row < 0 or row >= len(maze):
        return False

    if col < 0 or col >= len(maze[row]):
        return False

    if maze[row][col] == 1:
        return False

    return True


def dfs(maze, start, goal):

    if not maze or not maze[0]:
        return [], 0

    if start is None or goal is None:
        return [], 0

    if not is_valid(maze, start[0], start[1]):
        return [], 0

    if not is_valid(maze, goal[0], goal[1]):
        return [], 0
    
    
    directions = [
        (0, 1),
        (1, 0),
        (0, -1),
        (-1, 0)
    ]

    stack = [start]

    visited = set()
    visited.add(start)

    parent = {}

    found = False

    while stack:

        current = stack.pop()

        if current == goal:
            found = True
            break

        for direction in directions:

            new_row = current[0] + direction[0]
            new_col = current[1] + direction[1]

            if is_valid(maze, new_row, new_col):

                if (new_row, new_col) not in visited:

                    stack.append((new_row, new_col))
                    visited.add((new_row, new_col))

                    parent[(new_row, new_col)] = current

    path = []

    if found:

        current = goal

        while current is not None:

            path.append(current)

            if current == start:
                break

            current = parent.get(current)

    path.reverse()

    return path, len(visited)