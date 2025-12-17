import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Window
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Arcade Pong")

# Colors
WHITE = (255, 255, 255)
BG = (10, 25, 45)

# Clock
clock = pygame.time.Clock()

# Paddles
paddle_width, paddle_height = 20, 100
paddle_speed = 6

paddle1 = pygame.Rect(10, HEIGHT//2 - 50, paddle_width, paddle_height)
paddle2 = pygame.Rect(WIDTH - 30, HEIGHT//2 - 50, paddle_width, paddle_height)

# Ball
ball = pygame.Rect(WIDTH//2 - 10, HEIGHT//2 - 10, 20, 20)
ball_speed_x = random.choice([-4, 4])
ball_speed_y = random.choice([-4, 4])

# Scores
score1 = 0
score2 = 0
font = pygame.font.SysFont("Arial", 32)

def reset_ball():
    global ball_speed_x, ball_speed_y
    ball.center = (WIDTH//2, HEIGHT//2)
    ball_speed_x = random.choice([-4, 4])
    ball_speed_y = random.choice([-4, 4])

# Game Loop
running = True
while running:
    screen.fill(BG)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and paddle1.top > 0:
        paddle1.y -= paddle_speed
    if keys[pygame.K_s] and paddle1.bottom < HEIGHT:
        paddle1.y += paddle_speed

    if keys[pygame.K_UP] and paddle2.top > 0:
        paddle2.y -= paddle_speed
    if keys[pygame.K_DOWN] and paddle2.bottom < HEIGHT:
        paddle2.y += paddle_speed

    # Ball movement
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # Wall collision
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1

    # Paddle collision
    if ball.colliderect(paddle1) or ball.colliderect(paddle2):
        ball_speed_x *= -1

    # Score check
    if ball.left <= 0:
        score2 += 1
        reset_ball()

    if ball.right >= WIDTH:
        score1 += 1
        reset_ball()

    # Draw objects
    pygame.draw.rect(screen, WHITE, paddle1)
    pygame.draw.rect(screen, WHITE, paddle2)
    pygame.draw.rect(screen, WHITE, ball)
    pygame.draw.line(screen, WHITE, (WIDTH//2, 0), (WIDTH//2, HEIGHT), 2)

    # Draw scores
    s1 = font.render(str(score1), True, WHITE)
    s2 = font.render(str(score2), True, WHITE)
    screen.blit(s1, (WIDTH//2 - 60, 20))
    screen.blit(s2, (WIDTH//2 + 40, 20))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
