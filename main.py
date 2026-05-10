import pygame
from code.Game import Game
from code.Menu import Menu

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

game = Game(screen)
menu = Menu(screen)

while True:
    clock.tick(60)

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit()

        if game.state == "menu":
            action = menu.input(e)

            if action == "Play":
                game.reset()
                game.state = "Playing"

            elif action == "Exit":
                pygame.quit()
                exit()

        elif game.state == "Playing":
            if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                game.cast_line()

        elif game.state in ["gameover", "victory"]:
            if e.type == pygame.KEYDOWN and e.key == pygame.K_r:
                game.reset()
                game.state = "menu"

    game.update()

    if game.state == "menu":
        menu.draw()
    else:
        game.draw()

    pygame.display.flip()