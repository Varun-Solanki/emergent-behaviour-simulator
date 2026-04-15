import pygame
import config
from core.simulation import Simulation
from visuals.render import draw

def main():
    pygame.init()
    screen = pygame.display.set_mode(
        (config.WINDOW_WIDTH, config.WINDOW_HEIGHT)
    )
    clock = pygame.time.Clock()

    sim = Simulation()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        sim.update()
        draw(screen, sim.get_agents())

        clock.tick(config.FPS)

    pygame.quit()

if __name__ == "__main__":
    main()