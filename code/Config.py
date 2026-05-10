import pygame

pygame.init()

# Colors
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
BLUE = (50, 150, 255)
GREEN = (50, 255, 100)
RED = (255, 80, 80)
YELLOW = (255, 255, 0)

# Font
FONT = pygame.font.SysFont(None, 36)
BIG_FONT = pygame.font.SysFont(None, 60)

# Fishes
FISH = {
    "small": {"points": 1, "size": 70, "speed": 4, "color": (100,200,255), "imgs": ["assets/Small_fish1.png", "assets/Small_fish2.png"]},
    "medium": {"points": 2, "size": 50, "speed": 5, "color": (100,255,100), "imgs": ["assets/Medium_fish1.png", "assets/Medium_fish2.png"]},
    "big": {"points": 3, "size": 30, "speed": 6, "color": (255,150,100), "imgs": ["assets/Big_fish1.png", "assets/Big_fish2.png"]}
}