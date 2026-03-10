#!/usr/bin/env python3
import pygame
import random
import logging
import sys
import os
import json

SCORES_FILE = '/home/maverick/snake_game/scores.json'

def load_scores():
    if os.path.exists(SCORES_FILE):
        with open(SCORES_FILE, 'r') as f:
            return json.load(f)
    return []

def save_score(score, level, name):
    scores = load_scores()
    scores.append({'score': score, 'level': level, 'name': name})
    scores.sort(key=lambda x: x['score'], reverse=True)
    scores = scores[:10]
    with open(SCORES_FILE, 'w') as f:
        json.dump(scores, f)

def get_top_score():
    scores = load_scores()
    return scores[0]['score'] if scores else 0

def draw_leaderboard():
    scores = load_scores()
    screen.fill(BLACK)
    title = font.render("LEADERBOARD", True, WHITE)
    screen.blit(title, [SCREEN_WIDTH // 2 - title.get_width() // 2, 50])
    for i, entry in enumerate(scores[:10]):
        name = entry.get('name', 'Unknown')
        text = font.render(f"{i+1}. {name}: {entry['score']} (Level {entry['level']})", True, WHITE)
        screen.blit(text, [SCREEN_WIDTH // 2 - text.get_width() // 2, 100 + i * 40])
    prompt = font.render("Press L to close", True, WHITE)
    screen.blit(prompt, [SCREEN_WIDTH // 2 - prompt.get_width() // 2, SCREEN_HEIGHT - 50])
    pygame.display.flip()

def get_player_name():
    name = ""
    screen.fill(BLACK)
    prompt = font.render("Enter your name:", True, WHITE)
    screen.blit(prompt, [SCREEN_WIDTH // 2 - prompt.get_width() // 2, SCREEN_HEIGHT // 2 - 50])
    pygame.display.flip()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "Player"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and name:
                    waiting = False
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                elif event.unicode.isalnum() or event.unicode in ('_', '-'):
                    if len(name) < 15:
                        name += event.unicode
        screen.fill(BLACK)
        prompt = font.render("Enter your name:", True, WHITE)
        screen.blit(prompt, [SCREEN_WIDTH // 2 - prompt.get_width() // 2, SCREEN_HEIGHT // 2 - 50])
        name_text = font.render(name + "_", True, WHITE)
        screen.blit(name_text, [SCREEN_WIDTH // 2 - name_text.get_width() // 2, SCREEN_HEIGHT // 2 + 10])
        pygame.display.flip()
    
    return name if name else "Player"

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/home/maverick/snake_game/snake.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

pygame.init()

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 229, 0)
DARK_GREEN = (0, 189, 0)

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
CELL_SIZE = 20

def new_game():
    logger.info("Starting new game")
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
    logger.info(f"Game initialized - Speed: {speed}, Level: {level}")
    return snake, direction, score, food_x, food_y, speed, level

font = pygame.font.Font(None, 36)
clock = pygame.time.Clock()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game - Press R to restart or Q to quit")

running = True
show_leaderboard = False
snake, direction, score, food_x, food_y, speed, level = new_game()
player_name = get_player_name()

try:
    while running:
        if show_leaderboard:
            draw_leaderboard()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN and event.key == pygame.K_l:
                    show_leaderboard = False
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    snake, direction, score, food_x, food_y, speed, level = new_game()
                    show_leaderboard = False
            continue
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_l:
                show_leaderboard = True
            if event.type == pygame.KEYDOWN and event.key == pygame.K_n:
                player_name = get_player_name()
                snake, direction, score, food_x, food_y, speed, level = new_game()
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
            logger.warning(f"Game over - Wall collision! Score: {score}, Level: {level}")
            save_score(score, level, player_name)
            top_score = get_top_score()
            message = font.render("Score: " + str(score) + " - Level: " + str(level) + " - Top: " + str(top_score), True, WHITE)
            screen.blit(message, [SCREEN_WIDTH // 2 - message.get_width() // 2, SCREEN_HEIGHT // 2])
            prompt2 = font.render("Press N for new player", True, WHITE)
            screen.blit(prompt2, [SCREEN_WIDTH // 2 - prompt2.get_width() // 2, SCREEN_HEIGHT // 2 + 30])
            pygame.display.flip()
            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                        waiting = False
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                        snake, direction, score, food_x, food_y, speed, level = new_game()
                        waiting = False
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_n:
                        player_name = get_player_name()
                        snake, direction, score, food_x, food_y, speed, level = new_game()
                        waiting = False
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_l:
                        show_leaderboard = True
                        waiting = False
            if not running:
                break
            continue

        if [head_x, head_y] in snake:
            logger.warning(f"Game over - Self collision! Score: {score}, Level: {level}")
            save_score(score, level, player_name)
            top_score = get_top_score()
            message = font.render("Score: " + str(score) + " - Level: " + str(level) + " - Top: " + str(top_score), True, WHITE)
            screen.blit(message, [SCREEN_WIDTH // 2 - message.get_width() // 2, SCREEN_HEIGHT // 2])
            prompt2 = font.render("Press N for new player", True, WHITE)
            screen.blit(prompt2, [SCREEN_WIDTH // 2 - prompt2.get_width() // 2, SCREEN_HEIGHT // 2 + 30])
            pygame.display.flip()
            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                        waiting = False
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                        snake, direction, score, food_x, food_y, speed, level = new_game()
                        waiting = False
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_n:
                        player_name = get_player_name()
                        snake, direction, score, food_x, food_y, speed, level = new_game()
                        waiting = False
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_l:
                        show_leaderboard = True
                        waiting = False
            if not running:
                break
            continue

        if [head_x, head_y] in snake:
            logger.warning(f"Game over - Self collision! Score: {score}, Level: {level}")
            save_score(score, level, player_name)
            top_score = get_top_score()
            message = font.render("Score: " + str(score) + " - Level: " + str(level) + " - Top: " + str(top_score), True, WHITE)
            screen.blit(message, [SCREEN_WIDTH // 2 - message.get_width() // 2, SCREEN_HEIGHT // 2])
            pygame.display.flip()
            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                        waiting = False
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                        snake, direction, score, food_x, food_y, speed, level = new_game()
                        waiting = False
            if not running:
                break
            continue

        if head_x == food_x and head_y == food_y:
            score += 10
            speed += 0.5
            if score % 80 == 0:
                level += 1
                logger.info(f"Level up! Now level {level}")
            logger.info(f"Ate food! Score: {score}, Speed: {speed}, Level: {level}")
            while True:
                food_x = random.randrange(0, SCREEN_WIDTH, CELL_SIZE)
                food_y = random.randrange(0, SCREEN_HEIGHT, CELL_SIZE)
                if [food_x, food_y] not in snake:
                    logger.debug(f"New food spawned at ({food_x}, {food_y})")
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

except Exception as e:
    logger.exception(f"Game crashed: {e}")
finally:
    logger.info("Game closed")
    pygame.quit()
