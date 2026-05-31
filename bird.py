import pygame

class Bird:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vel = 0

    def jump(self):
        self.vel = -10

    def move(self):
        self.vel += 0.5
        self.y += self.vel

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 0), (int(self.x), int(self.y)), 15)