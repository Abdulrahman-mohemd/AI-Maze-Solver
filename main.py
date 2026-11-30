from algorithms.bfs import bfs
from algorithms.dfs import dfs

maze = [
    ["S", 0, 1, 0, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, "G"]
]

start = None
goal = None

for i in range(len(maze)):
    for j in range(len(maze[i])):

        if maze[i][j] == "S":
            start = (i, j)

        if maze[i][j] == "G":
            goal = (i, j)


bfs_path = bfs(maze, start, goal)
dfs_path = dfs(maze, start, goal)

print("BFS Path:", bfs_path)
print("DFS Path:", dfs_path)

print("BFS Path Length:", len(bfs_path) - 1)
print("DFS Path Length:", len(dfs_path) - 1)

