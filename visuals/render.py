import pygame
import config

def draw(screen, agents):
    screen.fill(config.BACKGROUND_COLOR)

    for agent in agents:
        pygame.draw.circle(
            screen,
            config.AGENT_COLOR,
            (int(agent.x), int(agent.y)),
            config.AGENT_RADIUS
        )

    pygame.display.flip()