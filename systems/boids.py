import config
from core import agent
from utils.vector import distance

def apply_boids(agent, agents):
    neighbors = []

    # Find neighbors
    for other in agents:
        if other is agent:
            continue

        d = distance(agent.x, agent.y, other.x, other.y)
        if d < config.NEIGHBOR_RADIUS:
            neighbors.append(other)

    if not neighbors:
        return

    # --- Separation ---
    sep_x, sep_y = 0, 0
    for n in neighbors:
        dx = agent.x - n.x
        dy = agent.y - n.y
        dist = distance(agent.x, agent.y, n.x, n.y)
        if dist > 0:
            sep_x += dx / (dist)    
            sep_y += dy / (dist)

    # --- Alignment ---
    align_x, align_y = 0, 0
    for n in neighbors:
        align_x += n.vx
        align_y += n.vy
    align_x /= len(neighbors)
    align_y /= len(neighbors)

    align_x -= agent.vx
    align_y -= agent.vy

    # --- Cohesion ---
    center_x, center_y = 0, 0
    for n in neighbors:
        center_x += n.x
        center_y += n.y
    center_x /= len(neighbors)
    center_y /= len(neighbors)

    coh_x = center_x - agent.x
    coh_y = center_y - agent.y

    # Applying weights
    # agent.vx += (
    #     config.SEPARATION_WEIGHT * sep_x * 0.05 +
    #     config.ALIGNMENT_WEIGHT * align_x * 0.05 +
    #     config.COHESION_WEIGHT * coh_x * 0.01
    # )

    # agent.vy += (
    #     config.SEPARATION_WEIGHT * sep_y * 0.05 +
    #     config.ALIGNMENT_WEIGHT * align_y * 0.05 +
    #     config.COHESION_WEIGHT * coh_y * 0.01
    # )
    # Combining forces
    force_x = (
        config.SEPARATION_WEIGHT * sep_x * 0.05 +
        config.ALIGNMENT_WEIGHT * align_x * 0.05 +
        config.COHESION_WEIGHT * coh_x * 0.03
    )

    force_y = (
        config.SEPARATION_WEIGHT * sep_y * 0.05 +
        config.ALIGNMENT_WEIGHT * align_y * 0.05 +
        config.COHESION_WEIGHT * coh_y * 0.03
    )

    force_limit = 0.15

    agent.vx += max(-force_limit, min(force_limit, force_x))
    agent.vy += max(-force_limit, min(force_limit, force_y))