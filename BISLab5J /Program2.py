
import random

def fitness(x):
    return x**2

def particle_swarm_optimization():
    particles = 10
    iterations = 50
    w = 0.5
    c1 = 1.5
    c2 = 1.5

    positions = [random.uniform(-10, 10) for _ in range(particles)]
    velocities = [random.uniform(-1, 1) for _ in range(particles)]

    pbest = positions.copy()
    gbest = min(positions, key=fitness)

    for i in range(iterations):
        for j in range(particles):
            r1 = random.random()
            r2 = random.random()

            velocities[j] = (
                w * velocities[j]
                + c1 * r1 * (pbest[j] - positions[j])
                + c2 * r2 * (gbest - positions[j])
            )

            positions[j] += velocities[j]
            positions[j] = max(-10, min(10, positions[j]))

            if fitness(positions[j]) < fitness(pbest[j]):
                pbest[j] = positions[j]

        gbest = min(pbest, key=fitness)

    return gbest, fitness(gbest)

best_x, best_fitness = particle_swarm_optimization()

print("Best Solution:", best_x)
print("Minimum Fitness:", best_fitness)
