from algorithms.search import search


def dfs(maze, start, goal):
    path, explored = search(maze, start, goal, "dfs")
    return path, len(explored)
