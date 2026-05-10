import pygame
from code.Config import *
from code.Player import Player
from code.Fish import Fish
from code.Gauge import Gauge

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.state = "menu"
        self.reset()
        self.fish_barrel_img = pygame.image.load("assets/Fishbarrel.png")
        self.background = pygame.image.load("assets/bg1.png")
        self.splash_sound = pygame.mixer.Sound("assets/hook-and-release.wav")
        self.splash_sound.set_volume(0.5)

    def reset(self):
        self.player = Player()
        self.fish = Fish()
        self.gauge = Gauge(self.fish)
        self.points = 0
        self.waiting_time = 0

    def new_turn(self):
        self.fish = Fish()
        self.gauge.reset(self.fish)

    def cast_line(self):
        if self.gauge.hit_target():
            self.points += self.fish.info["points"]
        else:
            self.player.lose_line()

        if self.player.lines <= 0:
            self.state = "gameover"
        elif self.points >= 15:
            self.state = "victory"
        else:
            self.splash_sound.play()
            self.waiting_time = pygame.time.get_ticks()
            self.state = "wait"

    def update(self):
        if self.state == "Playing":
            self.gauge.update()
            self.fish.update()

        elif self.state == "wait":
            agora = pygame.time.get_ticks()

            if agora - self.waiting_time > 1500:
                self.new_turn()
                self.state = "Playing"

    def draw(self):
        self.screen.blit(self.background, (0, 0))

        if self.state == "Playing":
            self.player.draw(self.screen)
            self.fish.draw(self.screen)
            self.gauge.draw(self.screen)

            self.screen.blit(self.fish_barrel_img, (10, 10))
            hud = FONT.render(f"{self.points}", True, WHITE)
            self.screen.blit(hud, (40, 10))

            for i in range(self.player.lines):
                self.screen.blit(self.player.img_line, (10 + i * 40, 50))

        elif self.state == "wait":
            self.player.draw(self.screen)
            self.fish.draw(self.screen)
            self.gauge.draw(self.screen)

            draw_center(self.screen, "Casting a line...", BIG_FONT, BLACK, self.screen.get_height() // 2 - 80)

        elif self.state == "gameover":
            draw_center(self.screen, "GAME OVER", BIG_FONT, BLACK, self.screen.get_height() // 2 - 30)
            draw_center(self.screen, "Press R", FONT, BLACK, self.screen.get_height() // 2 + 30)

        elif self.state == "victory":
            draw_center(self.screen, "YOU WON!", BIG_FONT, BLACK, self.screen.get_height() // 2 - 30)
            draw_center(self.screen, "Press R", FONT, BLACK, self.screen.get_height() // 2 + 30)

        pygame.display.flip()

# helper
def draw_center(screen, text, font, color, y):
    render = font.render(text, True, color)
    rect = render.get_rect(center=(screen.get_width() // 2, y))
    screen.blit(render, rect)