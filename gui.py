import pygame
import time
from algorithms.dfs import dfs
from algorithms.bfs import bfs

pygame.init()

WIDTH = 600
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))

ROWS = 5
COLS = 5

CELL_SIZE = WIDTH // COLS
maze = [
    ["S", 0, 1, 0, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, "G"]
]

start = None
goal = None

for row in range(ROWS):
    for col in range(COLS):

        if maze[row][col] == "S":
            start = (row, col)

        elif maze[row][col] == "G":
            goal = (row, col)

pygame.display.set_caption("AI Maze Solver")
bfs_button = pygame.Rect(70, 610, 200, 50)
dfs_button = pygame.Rect(330, 610, 200, 50)

def draw_grid():

    for row in range(ROWS):

        for col in range(COLS):

            x = col * CELL_SIZE
            y = row * CELL_SIZE

            cell = maze[row][col]

            if cell == 1:
                color = (0, 0, 0)

            elif cell == "S":
                color = (0, 255, 0)

            elif cell == "G":
                color = (255, 0, 0)

            elif (row, col) in bfs_path:
                color = (0, 0, 255)
            
            elif (row, col) in dfs_path:
                color = (255, 140, 0)
            
            else:
                color = (255, 255, 255)

            pygame.draw.rect(
                screen,
                color,
                (x, y, CELL_SIZE, CELL_SIZE)
            )

            pygame.draw.rect(
                screen,
                (100, 100, 100),
                (x, y, CELL_SIZE, CELL_SIZE),
                1
            )

bfs_path = []

def run_bfs():
    global bfs_path, dfs_path, bfs_visited

    dfs_path = []
    
    start_time = time.perf_counter()
    bfs_path, bfs_visited = bfs(maze, start, goal)
    end_time = time.perf_counter()
    
    execution_time = (end_time - start_time) * 1000

    print("BFS Execution Time:", execution_time, "ms")
    
    print("BFS Path:", bfs_path)
    print("BFS Visited:", bfs_visited)

dfs_path = []
bfs_visited = 0
dfs_visited = 0
bfs_time = 0
dfs_time = 0
current_algorithm = ""


def run_dfs():
    global bfs_path, dfs_path, dfs_visited

    bfs_path = []
    
    start_time = time.perf_counter()
    dfs_path, dfs_visited = dfs(maze, start, goal)
    end_time = time.perf_counter()

    execution_time = (end_time - start_time) * 1000
    print("DFS Execution Time:", execution_time, "ms")
    
    print("DFS Path:", dfs_path)
    print("DFS Visited:", dfs_visited)

def draw_button():

    pygame.draw.rect(
        screen,
        (40, 120, 220),
        bfs_button
    )

    font = pygame.font.SysFont(None, 35)

    text = font.render("Run BFS", True, (255, 255, 255))

    text_rect = text.get_rect(center=bfs_button.center)

    screen.blit(text, text_rect)

def draw_dfs_button():

    pygame.draw.rect(
        screen,
        (220, 120, 40),
        dfs_button
    )

    font = pygame.font.SysFont(None, 35)

    text = font.render("Run DFS", True, (255, 255, 255))

    text_rect = text.get_rect(center=dfs_button.center)

    screen.blit(text, text_rect)

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            if bfs_button.collidepoint(event.pos):
                run_bfs()
            
            elif dfs_button.collidepoint(event.pos):
                run_dfs()    
                
    screen.fill((255, 255, 255))
    draw_grid()
    draw_button()
    draw_dfs_button()
    pygame.display.update()

pygame.quit()