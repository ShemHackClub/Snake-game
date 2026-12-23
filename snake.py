#!/usr/bin/env python3
import os # this let's the OS to intaract with the system 
import random # this lets us pick random coordinates for the food and power ups
import sys  # this gives us acces to standard input (stdin) and output (stdout)
import termios # lets us read and restor terminal settings
import time # lets us mesure time and pause between game ticks 
import tty # lets us switch the terminal into characters by characters ("cbreak") mode
import select # lets us check if a key was pressed without waiting.

WIDTH = 50 # number of colums inside the playable box
HEIGHT = 20 # number of playable rows inside the playable box.

snake = [[10, 7], [9, 7], [8, 7]] # List of [x, y] positions; index 0 is the head 
direction = [1, 0] # Movment step per tick: [dx, dy] ([1, 0] moves right)
food = [20, 7] # Starting [x, y] position of the food pellet
score = 0 # Track how many food items the player has eaten

def read_key(): # This is a function that checks if a key was used
    dr, _, _= select.select([sys.stdin], [], [], 0)
    if dr: 
        return sys.stdin.read(1) # This read and returns a single charater 
    return None # Returns none if no key was pressed on this loop pass

DIRS = {
    "w": [0, -1], # Moves Up
    "s": [0, 1], # Moves down
    "a": [-1, 0], # Moves left
    "d": [1, 0], # Moves right
}

# This updates the direction 
def update_direction(key, current_dir):
    if key in DIRS: 
        dx, dy = DIRS[key]
        if [dx, dy] != [-current_dir[0], -current_dir[1]]:
            return [dx, dy]
    return current_dir

# This pick a valid spot for the food 
def spawn_food(snake):
    while True:
        pos = [random.randrange(WIDTH), random.randrange(HEIGHT)]
        if pos not in snake: 
            return pos 

def step_snake(snake, direction, food, score):
    new_head = [snake[0][0] + direction[0], snake[0][1] + direction[1]]

    hit_wall = not (0 <= new_head[0] < WIDTH and 0 <= new_head[1] < HEIGHT)
    hit_self = new_head in snake [:-1]
    if hit_wall or hit_self: 
        return snake, food, score, True # this returns game over

    #this adds a new head to the snake
    snake.insert(0, new_head)     
    if new_head == food:
        score += 1 # Increase the score by 1
        food = spawn_food(snake) #Spawn a new pieice of food elsewhere
    else:
        snake.pop() # Remove the tail if no food was eaten 
    return snake, food, score, False # Returns update state with game_over = false

# Draws the current game frame to the terminal
def render(snake, food, score): 
    grid = [[" " for _ in range(WIDTH)] for _ in range(HEIGHT)]
    fx, fy = food
    grid[fy][fx] = "*"

    #This loops through each snake segment
    for i, (x, y) in enumerate(snake):
        if i == 0:
            grid[y][x] = "@"
        elif i == len(snake) -1:
            grid[y][x] = "~"
        else:
            grid[y][x] = "o"

     # Top status line with control
    lines = [f"score: {score} (WASD to move, Q to quit)"]
    lines.append("+" + "_" * WIDTH + "+")
    for row in grid:
        lines.append("|" + "".join(row) + "|")
    lines.append("+" + "_" * WIDTH + "+") 

    sys.stdout.write("\033[H\033[J" + "\n".join(lines) + "\n")
    sys.stdout.flush()

def main():
    snake = [[10, 7], [9, 7], [8, 7]] 
    direction = [1, 0]
    food = spawn_food(snake)
    score = 0
    tick_delay = 0.14

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        sys.stdout.write("\033[2j")
        while True:
            key = read_key()
            if key in ("q", "Q"):
                break
            if key:
                direction = update_direction(key.lower(), direction)

            snake, food, score, game_over = step_snake(snake, direction, food, score)
            render(snake, food, score)

            if game_over: 
                print(f"Game Over! Final Score: {score}")
                break 
            time.sleep(tick_delay)
    finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

if __name__ == "__main__":
    main()
