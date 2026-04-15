from core.agent import Agent
import config
from systems.boids import apply_boids

class Simulation:
    def __init__(self):
        self.agents = [Agent() for _ in range(config.NUM_AGENTS)]

    def update(self):
        # Apply boids rules FIRST
        for agent in self.agents:
            apply_boids(agent, self.agents)

        # Then update movement
        for agent in self.agents:
            agent.update()

    def get_agents(self):
        return self.agents