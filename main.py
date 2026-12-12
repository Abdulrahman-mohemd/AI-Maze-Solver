"""Command-line comparison of all algorithms on one random maze."""
from algorithms.search import search
from maze import generate

SIZE = 21

if __name__ == "__main__":
    grid = generate(SIZE)
    for name in ("bfs", "dfs", "greedy", "astar"):
        path, explored = search(grid, (1, 1), (SIZE - 2, SIZE - 2), name)
        print(f"{name:7} path={len(path) - 1:4}  explored={len(explored):4}")
