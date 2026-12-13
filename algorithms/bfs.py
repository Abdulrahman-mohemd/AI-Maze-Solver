from algorithms.search import search


def bfs(maze, start, goal):
    path, explored = search(maze, start, goal, "bfs")
    return path, len(explored)
