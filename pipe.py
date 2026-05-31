import pygame
import random

class Pipe:
    def __init__(self, x):
        self.x = x
        self.height = random.randint(100, 400)
        self.gap = 150

    def move(self):
        self.x -= 5

    def draw(self, screen):
        # Top pipe
        pygame.draw.rect(screen, (0, 255, 0), (self.x, 0, 50, self.height))

        # Bottom pipe
        pygame.draw.rect(
            screen,
            (0, 255, 0),
            (self.x, self.height + self.gap, 50, 600),
        )