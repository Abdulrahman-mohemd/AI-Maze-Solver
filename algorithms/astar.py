from algorithms.search import search


def astar(maze, start, goal):
    path, explored = search(maze, start, goal, "astar")
    return path, len(explored)
