import random
import math
import config
from utils.vector import limit

class Agent:
    def __init__(self):
        self.x = random.uniform(0, config.WINDOW_WIDTH)
        self.y = random.uniform(0, config.WINDOW_HEIGHT)

        self.vx = random.uniform(-0.02, 0.02)
        self.vy = random.uniform(-0.02, 0.02)

    def update(self):
        # Limit speed AFTER boids forces
        self.vx, self.vy = limit(self.vx, self.vy, config.MAX_SPEED)

        self.x += self.vx
        self.y += self.vy
        # Wrap-around
        if self.x > config.WINDOW_WIDTH:
            self.x = 0
        elif self.x < 0:
            self.x = config.WINDOW_WIDTH

        if self.y > config.WINDOW_HEIGHT:
            self.y = 0
        elif self.y < 0:
            self.y = config.WINDOW_HEIGHT