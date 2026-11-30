import pygame
import time
from algorithms.dfs import dfs
from algorithms.bfs import bfs

pygame.init()

title_font = pygame.font.SysFont("Arial", 45, bold=True)
stats_title_font = pygame.font.SysFont("Arial", 28, bold=True)
font = pygame.font.SysFont("Arial", 23)
button_font = pygame.font.SysFont("Arial", 25, bold=True)
legend_font = pygame.font.SysFont("Arial", 23, bold=True)
legend_small_font = pygame.font.SysFont("Arial", 20)
message_font = pygame.font.SysFont("Arial", 25, bold=True)

WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))

ROWS = 5
COLS = 5

CELL_SIZE = 600 // COLS
maze = [
    ["S", 0, 1, 0, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, "G"]
]

bfs_path = []
dfs_path = []
bfs_visited = 0
dfs_visited = 0
bfs_time = 0
dfs_time = 0
current_algorithm = ""

def validate_maze(maze):
    if len(maze) != ROWS:
        raise ValueError("Maze rows do not match ROWS")

    for row in maze:
        if len(row) != COLS:
            raise ValueError("Maze columns do not match COLS")


validate_maze(maze)

start = None
goal = None

for row in range(ROWS):
    for col in range(COLS):

        if maze[row][col] == "S":
            start = (row, col)

        elif maze[row][col] == "G":
            goal = (row, col)

pygame.display.set_caption("AI Maze Solver")
bfs_button = pygame.Rect(660, 450, 140, 50)
dfs_button = pygame.Rect(820, 450, 140, 50)

def draw_grid():

    for row in range(ROWS):

        for col in range(COLS):

            x = col * CELL_SIZE
            y = 50 + row * CELL_SIZE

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

def run_bfs():
    global bfs_path, dfs_path, bfs_visited, bfs_time, current_algorithm

    dfs_path = []
    
    start_time = time.perf_counter()
    bfs_path, bfs_visited = bfs(maze, start, goal)
    end_time = time.perf_counter()
    
    execution_time = (end_time - start_time) * 1000
    bfs_time = execution_time
    current_algorithm = "BFS"
    
    print("BFS Execution Time:", execution_time, "ms")
    
    print("BFS Path:", bfs_path)
    print("BFS Visited:", bfs_visited)

def run_dfs():
    global bfs_path, dfs_path, dfs_visited, dfs_time, current_algorithm

    bfs_path = []
    
    start_time = time.perf_counter()
    dfs_path, dfs_visited = dfs(maze, start, goal)
    end_time = time.perf_counter()

    execution_time = (end_time - start_time) * 1000
    dfs_time = execution_time
    current_algorithm = "DFS"
    
    print("DFS Execution Time:", execution_time, "ms")
    
    print("DFS Path:", dfs_path)
    print("DFS Visited:", dfs_visited)

def draw_button():

    mouse_pos = pygame.mouse.get_pos()

    if bfs_button.collidepoint(mouse_pos):
        button_color = (59, 130, 246)
    else:
        button_color = (37, 99, 235)

    pygame.draw.rect(
        screen,
        button_color,
        bfs_button,
        border_radius=12
    )

    text = button_font.render("Run BFS", True, (255, 255, 255))

    text_rect = text.get_rect(center=bfs_button.center)

    screen.blit(text, text_rect)

def draw_dfs_button():

    mouse_pos = pygame.mouse.get_pos()

    if dfs_button.collidepoint(mouse_pos):
        button_color = (251, 146, 60)
    else:
        button_color = (234, 88, 12)

    pygame.draw.rect(
        screen,
        button_color,
        dfs_button,
        border_radius=12
    )

    text = button_font.render("Run DFS", True, (255, 255, 255))

    text_rect = text.get_rect(center=dfs_button.center)

    screen.blit(text, text_rect)

def draw_statistics():

    title = stats_title_font.render("ALGORITHM STATISTICS", True, (56, 189, 248))
    screen.blit(title, (665, 175))
    
    if current_algorithm == "BFS":
        algorithm_time = bfs_time
        visited = bfs_visited
        path_length = len(bfs_path) - 1 if bfs_path else 0

    elif current_algorithm == "DFS":
        algorithm_time = dfs_time
        visited = dfs_visited
        path_length = len(dfs_path) - 1 if dfs_path else 0

    else:
        return
    
    if (current_algorithm == "BFS" and not bfs_path) or (current_algorithm == "DFS" and not dfs_path):

        message = message_font.render (
            "No Path Found!",
            True,
            (239, 68, 68)
        )

        screen.blit(message, (665, 235))
        return
    
    
        
    status_color = (
            (34, 197, 94) if current_algorithm == "BFS"
            else (249, 115, 22) if current_algorithm == "DFS"
            else (148, 163, 184)
            )
    
    pygame.draw.circle (
            screen,
            status_color,
            (960, 190),
            7
        )
    
    stats = [
        f"Algorithm: {current_algorithm}",
        f"Path Length: {path_length}",
        f"Visited Nodes: {visited}",
        f"Execution Time: {algorithm_time:.4f} ms"
    ]

    colors = [
    (56, 189, 248),
    (34, 197, 94),
    (251, 191, 36),
    (226, 232, 240)
]

    for i, line in enumerate(stats):

        card = pygame.Rect(660, 225 + i * 55, 300, 45)

        pygame.draw.rect(
            screen,
            (51, 65, 85),
            card,
            border_radius=10
        )

        text = font.render(line, True, colors[i])
        screen.blit(text, (675, 235 + i * 55))

def draw_title():

    title = title_font.render("AI MAZE SOLVER", True, (248, 250, 252))

    screen.blit(title, (650, 100))

def draw_legend():

    title = legend_font.render("COLOR LEGEND", True, (248, 250, 252))
    screen.blit(title, (650, 520))

    legend_items = [
        ("Start", (0, 255, 0)),
        ("Goal", (255, 0, 0)),
        ("Wall", (0, 0, 0)),
        ("BFS Path", (0, 0, 255)),
        ("DFS Path", (255, 140, 0))
    ]

    positions = [
        (650, 555),
        (820, 555),
        (650, 590),
        (820, 590),
        (650, 625)
    ]

    for i, item in enumerate(legend_items):

        name, color = item
        x, y = positions[i]

        pygame.draw.rect(screen, color, (x, y, 20, 20))

        text = legend_small_font.render(name, True, (226, 232, 240))

        screen.blit(text, (x + 30, y))

def draw_panel():

    pygame.draw.rect(
        screen,
        (30, 41, 59),
        (640, 50, 340, 620),
        border_radius=20
    )

clock = pygame.time.Clock()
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
                
    screen.fill((15, 23, 42))
    
    draw_panel()
    draw_grid()
    draw_button()
    draw_dfs_button()
    draw_statistics()
    draw_title()
    draw_legend()
    pygame.display.update()
    clock.tick(60)
    
pygame.quit()