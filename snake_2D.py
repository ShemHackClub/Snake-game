#!/usr/bin/env python3
import random
import sys
import pygame

CELL_SIZE = 24
GRID_WIDTH = 28
GRID_HEIGHT = 18
WIDTH = CELL_SIZE * GRID_WIDTH
HEIGHT = CELL_SIZE * GRID_HEIGHT
FPS = 2

START_LIVES = 3
POINTS_PER_LEVEL = 5
FPS_PER_LEVEL = 1
MAX_FPS = 10

BG_DARK = (18, 22, 28)
GRID_LINE = (28, 34, 42)
HEAD_COLOR = (90, 235, 120)
BODY_COLOR = (45, 185, 85)
TAIL_COLOR = (30, 135, 65)
FOOD_COLOR = (235, 70, 70)
TEXT_COLOR = (235, 240, 245)

DIRS = {
    pygame.K_w: (0, -1),
    pygame.K_UP: (0, -1),
    pygame.K_s: (0, 1),
    pygame.K_DOWN: (0, 1),
    pygame.K_a: (-1, 0),
    pygame.K_LEFT: (-1, 0),
    pygame.K_d: (1, 0),
    pygame.K_RIGHT: (1, 0)
}

def spawn_food(snake):
    while True:
        pos = (random.randint(0, GRID_WIDTH -1), random.randint(0, GRID_HEIGHT - 1))
        if pos not in snake:
            return pos

def draw_board(screen, snake, food, score, level, lives, font, game_over):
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

    hud_surf = font.render(f"Score: {score} Level: {level} Lives: {lives}", True, TEXT_COLOR)
    screen.blit(hud_surf, (10, 8))

    if game_over:
        over_surf = font.render("Game Over! Press R to Reset or Q to Quit", True, TEXT_COLOR)
        over_rect = over_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(over_surf,  over_rect)

    pygame.display.flip()

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake 2D")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 28)

    def respawn_snake():
        snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2), (GRID_WIDTH // 2 - 1, GRID_HEIGHT // 2)]
        direction = (1, 0)
        return snake, direction

    def reset():
        snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2), (GRID_WIDTH // 2 - 1, GRID_HEIGHT // 2)]
        direction = (1, 0)
        food = spawn_food(snake)
        return snake, direction, food, 0, START_LIVES, False

    snake, direction, food, score, lives, game_over = reset()

    while True:
        level = 1 + (score // POINTS_PER_LEVEL)
        current_fps = min(MAX_FPS, FPS + (level -1) * FPS_PER_LEVEL)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()
                if game_over and event.key == pygame.K_r:
                    snake, direction, food, score, lives, game_over = reset()
                elif not game_over and event.key in DIRS:
                    ndx, ndy = DIRS[event.key]
                    if (ndx, ndy) != (-direction[0], -direction[1]):
                        direction = (ndx, ndy)

        if not game_over:
            hx, hy = snake[0]
            dx, dy = direction
            new_head = (hx + dx, hy + dy)

            hit_wall = not (0 <= new_head[0] < GRID_WIDTH and 0 <= new_head[1] < GRID_HEIGHT)
            hit_self = new_head in snake[:-1]

            if hit_wall or hit_self:
                lives -= 1
                if lives <= 0:
                    game_over = True
                else: 
                    snake, direction = respawn_snake()
                    if food in snake:
                        food = spawn_food(snake)    
            else:
                snake.insert(0, new_head)
                if new_head == food:
                    score += 1
                    food = spawn_food(snake)
                else:
                    snake.pop()
        draw_board(screen, snake, food, score, level, lives, font, game_over)
        clock.tick(current_fps)         

if __name__ == "__main__":
    main()