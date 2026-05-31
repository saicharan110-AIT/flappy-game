import pygame
import sys
import random

pygame.init()
pygame.mixer.init()

# Screen
WIDTH = 400
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 50)

# Load images
bird_img = pygame.image.load("assets/bird.png.png")
bird_img = pygame.transform.scale(bird_img, (50, 50))

pipe_img = pygame.image.load("assets/pipe.png.png")
pipe_width = 60
pipe_img = pygame.transform.scale(pipe_img, (pipe_width, 400))

bg = pygame.image.load("assets/bg.png.jpg")
bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))


# Sounds
jump_sound = pygame.mixer.Sound("assets/jump.wav.mp3")
hit_sound = pygame.mixer.Sound("assets/hit.wav.mp3")

# Bird
bird_x = 80
bird_y = 250
velocity = 0
gravity = 0.4
jump = -8

# Pipes
pipe_gap = 150
pipe_speed = 3

pipes = []
for i in range(2):
    x = WIDTH + i * 200
    height = random.randint(150, 400)
    pipes.append([x, height])

# Ground
ground_x = 0

# Score
score = 0
game_over = False

def reset_game():
    global bird_y, velocity, pipes, score, game_over
    bird_y = 250
    velocity = 0
    pipes.clear()
    for i in range(2):
        x = WIDTH + i * 200
        height = random.randint(150, 400)
        pipes.append([x, height])
    score = 0
    game_over = False

def get_medal(score):
    if score >= 20:
        return "🥇 GOLD"
    elif score >= 10:
        return "🥈 SILVER"
    elif score >= 5:
        return "🥉 BRONZE"
    else:
        return ""

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                velocity = jump
                jump_sound.play()
            if event.key == pygame.K_r and game_over:
                reset_game()

    if not game_over:
        # Gravity
        velocity += gravity
        bird_y += velocity

    # Background
    screen.blit(bg, (0, 0))

    # Pipes
    for pipe in pipes:
        if not game_over:
            pipe[0] -= pipe_speed

        screen.blit(pipe_img, (pipe[0], pipe[1] - 400))
        screen.blit(pipe_img, (pipe[0], pipe[1] + pipe_gap))

        if pipe[0] < -pipe_width:
            pipe[0] = WIDTH
            pipe[1] = random.randint(150, 400)
            score += 1

    # Bird rotation
    rotated_bird = pygame.transform.rotate(bird_img, -velocity * 3)
    screen.blit(rotated_bird, (bird_x, bird_y))


    # Collision
    bird_rect = pygame.Rect(bird_x, bird_y, 50, 50)

    for pipe in pipes:
        top_rect = pygame.Rect(pipe[0], pipe[1] - 400, pipe_width, 400)
        bottom_rect = pygame.Rect(pipe[0], pipe[1] + pipe_gap, pipe_width, 400)

        if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
            if not game_over:
                hit_sound.play()
            game_over = True

    if bird_y <= 0 or bird_y >= HEIGHT - 100:
        if not game_over:
            hit_sound.play()
        game_over = True

    # Score
    score_text = font.render(str(score), True, (0, 0, 0))
    screen.blit(score_text, (180, 50))

    # Medal
    medal_text = pygame.font.SysFont(None, 40).render(get_medal(score), True, (255, 215, 0))
    screen.blit(medal_text, (140, 100))

    # Game Over screen
    if game_over:
        over_text = font.render("GAME OVER", True, (255, 0, 0))
        restart_text = pygame.font.SysFont(None, 30).render("Press R to Restart", True, (0, 0, 0))
        final_score = pygame.font.SysFont(None, 35).render(f"Score: {score}", True, (0, 0, 0))

        screen.blit(over_text, (90, 250))
        screen.blit(restart_text, (100, 300))
        screen.blit(final_score, (140, 350))

    pygame.display.update()
    clock.tick(60)