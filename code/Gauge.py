import pygame
import random
from code.Config import BLACK, GREEN, YELLOW

class Gauge:
    def __init__(self, fish):
        self.reset(fish)

    def reset(self, fish = None):
        self.x = 200
        self.dir = 1

        self.target_size = fish.info["size"]
        self.speed = fish.info["speed"]

        self.target_x = random.randint(200, 600 - self.target_size)

    def update(self):
        self.x += self.speed * self.dir

        if self.x <= 200 or self.x >= 600:
            self.dir *= -1

    def hit_target(self):
        return self.target_x <= self.x <= self.target_x + self.target_size

    def draw(self, screen):
        pygame.draw.rect(screen, BLACK, (200, 520, 400, 20))

        pygame.draw.rect(screen, GREEN, (self.target_x, 520, self.target_size, 20))

        pygame.draw.rect(screen, YELLOW, (self.x, 515, 10, 30))