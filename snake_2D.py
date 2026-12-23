import random
import sys
import pygame

CELL_SIZE = 24
GRID_WIDTH = 28
GRID_HEIGHT = 18
WIDTH = CELL_SIZE * GRID_WIDTH
HEIGHT = CELL_SIZE * GRID_HEIGHT
FPS = 10

BG_DARK = (18, 22, 28)
GRID_LINE = (28, 34, 42)
HEAD_COLOR = (90, 235, 120)
BODY_COLOR = (45, 185, 85)
TAIL_COLOR = (30, 135, 65)
FOOD_COLOR = (235, 70, 70)
TEXT_COLOR = (235, 240, 245)

DIRS = {
    pygame.K_W: (0, -1),
    pygame.K_UP: (0, -1),
    pygame.K_s: (0, 1)
    pygame.K_DOWN: (0, 1),
    pygame.k_a: (-1, 0),
    pygame.K_LEFT: (-1, 0),
    pygame.K_d: (1, 0),
    pygame.K_RIGHT: (1, 0)
}

def spawn_food(snake):
    while True:
        pos = (random.randint(0, GRID_WIDTH -1), random.randint(0, GRID_HEIGHT - 1))
        if pos not in snake:
            return pos

def draw_board(screen, snake, food, score, font, game_over):
    screen.fill(BG_DARK)

    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_LINE, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_LINE, (0, y), (WIDTH, y))

    fx, fy = food
    pygame.draw.circle(
        screen,
        FOOD_COLOR,
        (fx * CELL_SIZE + CELL_SIZE // 2, fy * CELL_SIZE + CELL_SIZE // 2),
        CELL_SIZE // 2 - 3,
    )

    for i, (x, y) in enumerate(snake):
        rect = pygame.Rect(
            x * CELL_SIZE + 2,
            y * CELL_SIZE + 2,
            CELL_SIZE - 4,
            CELL_SIZE - 4,
        )
        if i == 0 :
            color = HEAD_COLOR
        elif i == len(snake) - 1 and len(snake) > 1:
            color = TAIL_COLOR
        else:
            color = BODY_COLOR
        pygame.draw.rect(screen, color, rect, border_radius=6)

    score_surf = font.render(f"Score: {score}", True, TEXT_COLOR)
    screen.blit(score_surf, (10, 8))

    if game_over:
        over_surf = font.render("Game Over! Press R to Reset or Q to Quit", True, TEXT_COLOR)
        over_rect = over_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(over_surf, )
