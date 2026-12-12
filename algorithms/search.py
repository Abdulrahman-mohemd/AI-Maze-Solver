"""One search loop shared by BFS, DFS, Greedy and A*."""
from collections import deque
from heapq import heappush, heappop
from itertools import count

DIRECTIONS = ((-1, 0), (0, 1), (1, 0), (0, -1))


def is_valid(maze, row, col):
    return 0 <= row < len(maze) and 0 <= col < len(maze[row]) and maze[row][col] != 1


def search(maze, start, goal, strategy):
    """Return (path, explored), where explored lists cells in expansion order."""
    if not maze or start is None or goal is None:
        return [], []
    if not is_valid(maze, *start) or not is_valid(maze, *goal):
        return [], []

    def h(cell):  # Manhattan distance to the goal
        return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])

    tie = count()
    frontier = deque() if strategy in ("bfs", "dfs") else []

    def push(cell, cost, parent):
        item = (cell, cost, parent)
        if strategy in ("bfs", "dfs"):
            frontier.append(item)
        else:
            priority = h(cell) if strategy == "greedy" else cost + h(cell)
            heappush(frontier, (priority, h(cell), next(tie), item))

    push(start, 0, None)
    parents, explored = {}, []

    while frontier:
        if strategy == "bfs":
            cell, cost, parent = frontier.popleft()
        elif strategy == "dfs":
            cell, cost, parent = frontier.pop()
        else:
            cell, cost, parent = heappop(frontier)[3]

        if cell in parents:
            continue
        parents[cell] = parent
        explored.append(cell)

        if cell == goal:
            path = []
            while cell is not None:
                path.append(cell)
                cell = parents[cell]
            return path[::-1], explored

        for dr, dc in DIRECTIONS:
            nxt = (cell[0] + dr, cell[1] + dc)
            if nxt not in parents and is_valid(maze, *nxt):
                push(nxt, cost + 1, cell)

    return [], explored
