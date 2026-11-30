from algorithms.bfs import bfs
from algorithms.dfs import dfs

maze = [
    ["S", 0, 1, 0, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, "G"]
]

def find_marker(maze, marker):
    for i, row in enumerate(maze):
        for j, value in enumerate(row):
            if value == marker:
                return i, j

    return None


start = find_marker(maze, "S")
goal = find_marker(maze, "G")

if start is None or goal is None:
    raise ValueError("Maze must contain both Start (S) and Goal (G)")

bfs_path, bfs_visited = bfs(maze, start, goal)
dfs_path, dfs_visited = dfs(maze, start, goal)

print("BFS Path:", bfs_path)
print("DFS Path:", dfs_path)

print("BFS Path Length:", len(bfs_path) - 1)
print("DFS Path Length:", len(dfs_path) - 1)

