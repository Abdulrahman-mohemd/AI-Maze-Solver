import random


def generate(size, loops=0.08, rng=random):
    """Recursive-backtracker maze (size must be odd), plus a few loops."""
    grid = [[1] * size for _ in range(size)]
    grid[1][1] = 0
    stack = [(1, 1)]
    while stack:
        r, c = stack[-1]
        options = [(dr, dc) for dr, dc in ((2, 0), (-2, 0), (0, 2), (0, -2))
                   if 0 < r + dr < size - 1 and 0 < c + dc < size - 1
                   and grid[r + dr][c + dc] == 1]
        if not options:
            stack.pop()
            continue
        dr, dc = rng.choice(options)
        grid[r + dr // 2][c + dc // 2] = 0
        grid[r + dr][c + dc] = 0
        stack.append((r + dr, c + dc))

    # Knock out some walls so there is more than one route to compare.
    for r in range(1, size - 1):
        for c in range(1, size - 1):
            if (r + c) % 2 == 1 and grid[r][c] == 1 and rng.random() < loops:
                grid[r][c] = 0
    return grid
