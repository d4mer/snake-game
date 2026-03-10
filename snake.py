#!/usr/bin/env python3
import pygame
import random

pygame.init()

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 229, 0)
DARK_GREEN = (0, 189, 0)

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
CELL_SIZE = 20

def new_game():
    snake = []
    snake.append([SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2])
    score = 0
    level = 1
    speed = 8.0
    direction = pygame.K_RIGHT
    food_x = random.randrange(0, SCREEN_WIDTH, CELL_SIZE)
    food_y = random.randrange(0, SCREEN_HEIGHT, CELL_SIZE)
    while [food_x, food_y] in snake:
        food_x = random.randrange(0, SCREEN_WIDTH, CELL_SIZE)
        food_y = random.randrange(0, SCREEN_HEIGHT, CELL_SIZE)
    return snake, direction, score, food_x, food_y, speed, level

font = pygame.font.Font(None, 36)
clock = pygame.time.Clock()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game - Press R to restart or Q to quit")

running = True
snake, direction, score, food_x, food_y, speed, level = new_game()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT and direction != pygame.K_RIGHT:
                direction = pygame.K_LEFT
            elif event.key == pygame.K_RIGHT and direction != pygame.K_LEFT:
                direction = pygame.K_RIGHT
            elif event.key == pygame.K_UP and direction != pygame.K_DOWN:
                direction = pygame.K_UP
            elif event.key == pygame.K_DOWN and direction != pygame.K_UP:
                direction = pygame.K_DOWN
            elif event.key in (pygame.K_SPACE, pygame.K_r):
                snake, direction, score, food_x, food_y, speed, level = new_game()

    head_x = snake[-1][0]
    head_y = snake[-1][1]

    if direction == pygame.K_LEFT:
        head_x -= CELL_SIZE
    elif direction == pygame.K_RIGHT:
        head_x += CELL_SIZE
    elif direction == pygame.K_UP:
        head_y -= CELL_SIZE
    elif direction == pygame.K_DOWN:
        head_y += CELL_SIZE

    if head_x < 0 or head_x >= SCREEN_WIDTH or head_y < 0 or head_y >= SCREEN_HEIGHT:
        message = font.render("Score: " + str(score) + " - Level: " + str(level) + " - Press R to restart", True, WHITE)
        screen.blit(message, [SCREEN_WIDTH // 2 - message.get_width() // 2, SCREEN_HEIGHT // 2])
        pygame.display.flip()
        pygame.time.wait(2000)
        snake = []
        snake.append([SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2])
        score = 0
        speed = 8.0
        level = 1
        direction = pygame.K_RIGHT
        continue

    if [head_x, head_y] in snake:
        message = font.render("Score: " + str(score) + " - Level: " + str(level) + " - Press R", True, WHITE)
        screen.blit(message, [SCREEN_WIDTH // 2 - message.get_width() // 2, SCREEN_HEIGHT // 2])
        pygame.display.flip()
        pygame.time.wait(2000)
        snake = []
        snake.append([SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2])
        score = 0
        speed = 8.0
        level = 1
        direction = pygame.K_RIGHT
        continue

    if head_x == food_x and head_y == food_y:
        score += 10
        speed += 0.5
        if score % 80 == 0:
            level += 1
        while True:
            food_x = random.randrange(0, SCREEN_WIDTH, CELL_SIZE)
            food_y = random.randrange(0, SCREEN_HEIGHT, CELL_SIZE)
            if [food_x, food_y] not in snake:
                break
    else:
        snake.pop(0)

    snake.append([head_x, head_y])

    screen.fill(BLACK)
    pygame.draw.rect(screen, GREEN, (food_x, food_y, CELL_SIZE, CELL_SIZE))

    for i, segment in enumerate(snake):
        color = DARK_GREEN
        if i == len(snake) - 1:
            color = GREEN
        pygame.draw.rect(screen, color, (segment[0], segment[1], CELL_SIZE, CELL_SIZE))

    score_text = font.render("Score: " + str(score) + " - Level: " + str(level), True, WHITE)
    screen.blit(score_text, [10, 10])

    pygame.display.flip()
    clock.tick(int(speed))

pygame.quit()
