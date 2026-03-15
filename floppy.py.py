import pygame
import random
import sys

# Initialize
pygame.init()
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)

# Colors
WHITE = (255, 255, 255)
BLUE = (135, 206, 250)
GREEN = (0, 200, 0)
RED = (255, 0, 0)

# Bird
bird = pygame.Rect(100, 250, 30, 30)
gravity = 0.25
bird_movement = 0

# Pipes
pipe_gap = 150
pipe_width = 60
pipe_height = random.randint(150, 400)
pipe_x = WIDTH
score = 0

def draw_pipes(x, height):
    top = pygame.Rect(x, 0, pipe_width, height)
    bottom = pygame.Rect(x, height + pipe_gap, pipe_width, HEIGHT - height - pipe_gap)
    pygame.draw.rect(screen, GREEN, top)
    pygame.draw.rect(screen, GREEN, bottom)
    return top, bottom

def check_collision(pipes):
    for pipe in pipes:
        if bird.colliderect(pipe):
            return True
    if bird.top <= 0 or bird.bottom >= HEIGHT:
        return True
    return False

# Game loop

running = True
while running:
    screen.fill(BLUE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_movement = -6

    # Bird physics
    bird_movement += gravity
    bird.y += int(bird_movement)
    pygame.draw.ellipse(screen, RED, bird)

    # Pipe movement
    pipe_x -= 4
    if pipe_x + pipe_width < 0:
        pipe_x = WIDTH
        pipe_height = random.randint(150, 400)
        score += 1

    top_pipe, bottom_pipe = draw_pipes(pipe_x, pipe_height)

    # Score
    score_text = font.render(str(score), True, WHITE)
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 20))

    # Collision
    if check_collision([top_pipe, bottom_pipe]):
        game_over = font.render("Game OVER")
        screen.blit(game_over, (WIDTH // 2 - 100, HEIGHT // 2))
        pygame.display.update()
        pygame.time.wait()
        pygame.quit()
        sys.exit()

    pygame.display.update()
    clock.tick()