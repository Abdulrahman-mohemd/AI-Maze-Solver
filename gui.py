import time

import pygame

from algorithms.search import search
from maze import generate

WIDTH, HEIGHT, BOARD = 1000, 700, 600
SIZES = [11, 21, 31, 41]
SPEEDS = [1, 3, 8, 20]  # explored cells per frame
ALGORITHMS = [("bfs", "BFS", (37, 99, 235)), ("dfs", "DFS", (234, 88, 12)),
              ("greedy", "Greedy", (147, 51, 234)), ("astar", "A*", (13, 148, 136))]
TEXT, MUTED, GOLD = (241, 245, 249), (148, 163, 184), (250, 204, 21)


class App:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("AI Maze Solver")
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.big = pygame.font.SysFont("Arial", 38, bold=True)
        self.font = pygame.font.SysFont("Arial", 20)
        self.buttons = [(pygame.Rect(660 + (i % 2) * 160, 120 + (i // 2) * 55, 140, 45), a)
                        for i, a in enumerate(ALGORITHMS)]
        self.size_index, self.speed_index = 1, 1
        self.painting = None
        self.new_maze()

    def new_maze(self):
        self.size = SIZES[self.size_index]
        self.grid = generate(self.size)
        self.start, self.goal = (1, 1), (self.size - 2, self.size - 2)
        self.clear()

    def clear(self):
        """Forget results; needed whenever the maze changes."""
        self.results = {}
        self.current = None
        self.path, self.explored = [], []
        self.shown, self.walker = 0, 0.0

    def run(self, key):
        began = time.perf_counter()
        self.path, self.explored = search(self.grid, self.start, self.goal, key)
        ms = (time.perf_counter() - began) * 1000
        self.results[key] = (len(self.path) - 1 if self.path else None,
                             len(self.explored), ms)
        self.current, self.shown, self.walker = key, 0, 0.0

    def cell_at(self, pos):
        step = BOARD / self.size
        col, row = int(pos[0] // step), int((pos[1] - 50) // step)
        if 0 <= row < self.size and 0 <= col < self.size:
            return row, col
        return None

    def paint(self, pos):
        cell = self.cell_at(pos)
        if cell and cell not in (self.start, self.goal):
            r, c = cell
            if self.grid[r][c] != self.painting:
                self.grid[r][c] = self.painting
                self.clear()

    def handle(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for rect, (key, _, _) in self.buttons:
                if rect.collidepoint(event.pos):
                    self.run(key)
                    return
            cell = self.cell_at(event.pos)
            if cell:
                self.painting = 0 if self.grid[cell[0]][cell[1]] == 1 else 1
                self.paint(event.pos)
        elif event.type == pygame.MOUSEBUTTONUP:
            self.painting = None
        elif event.type == pygame.MOUSEMOTION and self.painting is not None:
            self.paint(event.pos)
        elif event.type == pygame.KEYDOWN:
            self.key(event.key)

    def key(self, key):
        cell = self.cell_at(pygame.mouse.get_pos())
        if key == pygame.K_r:
            self.new_maze()
        elif key in (pygame.K_LEFTBRACKET, pygame.K_RIGHTBRACKET):
            change = 1 if key == pygame.K_RIGHTBRACKET else -1
            self.size_index = max(0, min(len(SIZES) - 1, self.size_index + change))
            self.new_maze()
        elif key in (pygame.K_UP, pygame.K_DOWN):
            change = 1 if key == pygame.K_UP else -1
            self.speed_index = max(0, min(len(SPEEDS) - 1, self.speed_index + change))
        elif key == pygame.K_c:
            for name, _, _ in ALGORITHMS:
                self.run(name)
        elif key == pygame.K_s and cell and cell != self.goal:
            self.start = cell
            self.grid[cell[0]][cell[1]] = 0
            self.clear()
        elif key == pygame.K_g and cell and cell != self.start:
            self.goal = cell
            self.grid[cell[0]][cell[1]] = 0
            self.clear()

    def update(self):
        if self.shown < len(self.explored):
            self.shown = min(len(self.explored), self.shown + SPEEDS[self.speed_index])
        elif self.path:
            self.walker = min(len(self.path) - 1, self.walker + 0.25)

    def text(self, value, pos, color=TEXT, font=None):
        self.screen.blit((font or self.font).render(value, True, color), pos)

    def rect_for(self, cell):
        step = BOARD / self.size
        r, c = cell
        x, y = round(c * step), round(r * step)
        return pygame.Rect(x, 50 + y, round((c + 1) * step) - x, round((r + 1) * step) - y)

    def draw(self):
        self.screen.fill((15, 23, 42))
        seen = set(self.explored[:self.shown])
        done = self.shown == len(self.explored)
        route = set(self.path) if done else set()
        for r in range(self.size):
            for c in range(self.size):
                cell = (r, c)
                color = (30, 41, 59) if self.grid[r][c] == 1 else (241, 245, 249)
                if cell in seen:
                    color = (186, 230, 253)
                if cell in route:
                    color = GOLD
                if cell == self.start:
                    color = (34, 197, 94)
                if cell == self.goal:
                    color = (239, 68, 68)
                pygame.draw.rect(self.screen, color, self.rect_for(cell))

        if done and self.path:  # the character, sliding between cells
            i = int(self.walker)
            a = self.rect_for(self.path[i]).center
            b = self.rect_for(self.path[min(i + 1, len(self.path) - 1)]).center
            t = self.walker - i
            pos = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            pygame.draw.circle(self.screen, (124, 58, 237), pos, BOARD / self.size * 0.4)

        self.text("AI MAZE SOLVER", (640, 55), font=self.big)
        for rect, (key, label, color) in self.buttons:
            pygame.draw.rect(self.screen, color, rect, border_radius=10)
            if key == self.current:
                pygame.draw.rect(self.screen, TEXT, rect, 3, border_radius=10)
            image = self.font.render("Run " + label, True, TEXT)
            self.screen.blit(image, image.get_rect(center=rect.center))

        for x, head in zip((650, 740, 820, 910), ("Algo", "Path", "Explored", "ms")):
            self.text(head, (x, 250), MUTED)
        for i, (key, label, _) in enumerate(ALGORITHMS):
            y = 282 + i * 30
            self.text(label, (650, y), GOLD if key == self.current else TEXT)
            if key in self.results:
                length, explored, ms = self.results[key]
                self.text("none" if length is None else str(length), (740, y))
                self.text(str(explored), (820, y))
                self.text(f"{ms:.2f}", (910, y))
        if self.current and done and not self.path:
            self.text("No path found!", (650, 410), (248, 113, 113))

        help_lines = ["Click / drag: draw or erase walls",
                      "S / G: move start / goal to mouse",
                      "C: compare all    R: new maze",
                      f"[ ]: maze size ({self.size} x {self.size})",
                      f"Up / Down: speed ({self.speed_index + 1} of {len(SPEEDS)})"]
        for i, line in enumerate(help_lines):
            self.text(line, (650, 470 + i * 32), MUTED)
        pygame.display.flip()

    def loop(self):
        clock = pygame.time.Clock()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                self.handle(event)
            self.update()
            self.draw()
            clock.tick(60)


if __name__ == "__main__":
    App().loop()
