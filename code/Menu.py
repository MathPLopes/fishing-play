import pygame
from code.Config import *

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.options = ["Play", "Exit"]
        self.index = 0
        self.bg = pygame.image.load("assets/menu_screen.png").convert()

    def input(self, event):
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:
                self.index = (self.index - 1) % len(self.options)

            elif event.key == pygame.K_DOWN:
                self.index = (self.index + 1) % len(self.options)

            elif event.key == pygame.K_RETURN:
                return self.options[self.index]

        return None

    def draw(self):
        self.screen.blit(self.bg, (0, 0))

        for i, option in enumerate(self.options):
            color = YELLOW if i == self.index else BLACK

            text = FONT.render(option, True, color)
            self.screen.blit(text, (380, 450 + i * 50))

            if i == self.index:
                cursor = FONT.render(">", True, YELLOW)
                self.screen.blit(cursor, (360, 450 + i * 50))