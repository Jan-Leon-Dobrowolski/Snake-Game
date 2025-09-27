import pygame
import random
import sys

pygame.init()

# --- Stałe ---
CUBE_SIZE = 25
GRID_SIZE = 20
WIDTH = CUBE_SIZE * GRID_SIZE

WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

# --- Okno gry ---
screen = pygame.display.set_mode((WIDTH, WIDTH))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()

# --- Czcionki ---
font = pygame.font.SysFont("Arial", 24)
big_font = pygame.font.SysFont("Arial", 36)

# --- Dźwięki ---
try:
    eat_sound = pygame.mixer.Sound("eat.wav")
    gameover_sound = pygame.mixer.Sound("gameover.wav")
except pygame.error:
    print("⚠️ Brak plików dźwiękowych eat.wav lub gameover.wav – gra działa bez dźwięku.")
    eat_sound = None
    gameover_sound = None

# --- Funkcje pomocnicze ---
def draw_snake(snake):
    for x, y in snake:
        rect = (x * CUBE_SIZE, y * CUBE_SIZE, CUBE_SIZE, CUBE_SIZE)
        pygame.draw.rect(screen, GREEN, rect)

def draw_food(food):
    cx = food[0] * CUBE_SIZE + CUBE_SIZE // 2
    cy = food[1] * CUBE_SIZE + CUBE_SIZE // 2
    pygame.draw.circle(screen, BLUE, (cx, cy), CUBE_SIZE // 2)

def draw_score(score, speed_level):
    text = font.render(f"Wynik: {score}  |  Poziom prędkości: {speed_level}", True, BLACK)
    screen.blit(text, (10, 10))

def generate_food(snake):
    while True:
        food = (random.randrange(GRID_SIZE), random.randrange(GRID_SIZE))
        if food not in snake:
            return food

def game_loop(base_fps):
    snake = [(2, 2), (3, 2), (4, 2)]
    direction = (1, 0)
    food = generate_food(snake)
    score = 0
    running = True
    speed_level = 1
    fps = base_fps

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0, 1):
                    direction = (0, -1)
                elif event.key == pygame.K_DOWN and direction != (0, -1):
                    direction = (0, 1)
                elif event.key == pygame.K_LEFT and direction != (1, 0):
                    direction = (-1, 0)
                elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                    direction = (1, 0)

        head_x, head_y = snake[-1]
        dx, dy = direction
        new_head = (head_x + dx, head_y + dy)

        if (new_head in snake or
            new_head[0] < 0 or new_head[0] >= GRID_SIZE or
            new_head[1] < 0 or new_head[1] >= GRID_SIZE):
            if gameover_sound:
                gameover_sound.play()
            return score

        snake.append(new_head)

        if new_head == food:
            score += 1
            food = generate_food(snake)
            if eat_sound:
                eat_sound.play()
            if score % 5 == 0 and fps < 20:
                fps += 1
                speed_level += 1
        else:
            snake.pop(0)

        screen.fill(WHITE)
        draw_snake(snake)
        draw_food(food)
        draw_score(score, speed_level)
        pygame.display.flip()
        clock.tick(fps)

def show_game_over(score):
    screen.fill(WHITE)
    text1 = big_font.render("GAME OVER", True, BLACK)
    text2 = font.render(f"Wynik: {score}", True, BLACK)
    text3 = font.render("ENTER = nowa gra   ESC = wyjście", True, BLACK)

    screen.blit(text1, (WIDTH//2 - text1.get_width()//2, WIDTH//3))
    screen.blit(text2, (WIDTH//2 - text2.get_width()//2, WIDTH//2))
    screen.blit(text3, (WIDTH//2 - text3.get_width()//2, WIDTH//1.5))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return True
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

def choose_difficulty():
    screen.fill(WHITE)
    title = big_font.render("Wybierz poziom trudności", True, BLACK)
    easy = font.render("1 - Łatwy (wolny)", True, BLACK)
    medium = font.render("2 - Średni", True, BLACK)
    hard = font.render("3 - Trudny (szybki)", True, BLACK)

    screen.blit(title, (WIDTH//2 - title.get_width()//2, WIDTH//3))
    screen.blit(easy, (WIDTH//2 - easy.get_width()//2, WIDTH//2))
    screen.blit(medium, (WIDTH//2 - medium.get_width()//2, WIDTH//2 + 40))
    screen.blit(hard, (WIDTH//2 - hard.get_width()//2, WIDTH//2 + 80))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return 6
                elif event.key == pygame.K_2:
                    return 8
                elif event.key == pygame.K_3:
                    return 12

while True:
    base_fps = choose_difficulty()
    score = game_loop(base_fps)
    restart = show_game_over(score)
    if not restart:
        break
