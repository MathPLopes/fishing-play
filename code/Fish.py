import random
import pygame
from code.Config import FISH

class Fish:
    def __init__(self):
        self.tipo = random.choice(list(FISH.keys()))
        self.info = FISH[self.tipo]

        self.frames = []
        for img in self.info["imgs"]:
            sprite = pygame.image.load(img).convert_alpha()
            sprite = pygame.transform.scale(sprite, (70, 35))
            self.frames.append(sprite)

        self.frame_index = 0
        self.animation_timer = 0

    def update(self):
        self.animation_timer += 1

        if self.animation_timer >= 15:
            self.animation_timer = 0
            self.frame_index = (self.frame_index + 1) % len(self.frames)

    def draw(self, screen):
        sprite = self.frames[self.frame_index]

        x = 400 - sprite.get_width() // 2
        screen.blit(sprite, (x, 380))