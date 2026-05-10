import pygame

class Player:
    def __init__(self):
        self.lines = 3

        self.img_line = pygame.image.load("assets/line.png").convert_alpha()
        self.img_boat = pygame.image.load("assets/Fisher_Boat.png").convert_alpha()
        self.img_boat = pygame.transform.scale(self.img_boat, (162, 82))

    def lose_line(self):
        self.lines -= 1

    def draw(self, screen):
        x = screen.get_width() // 2 - self.img_boat.get_width() // 2
        screen.blit(self.img_boat, (x, 250))
