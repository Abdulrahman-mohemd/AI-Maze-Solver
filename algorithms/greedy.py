from algorithms.search import search


def greedy(maze, start, goal):
    path, explored = search(maze, start, goal, "greedy")
    return path, len(explored)
