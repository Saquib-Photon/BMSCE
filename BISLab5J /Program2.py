
import random

def fitness(x):
    return x**2

def particle_swarm_optimization():
    particles = 5
    iterations = 5
    w = 0.7
    c1 = 1.5
    c2 = 1.5

    positions = [random.uniform(-10, 10) for _ in range(particles)]
    velocities = [random.uniform(-1, 1) for _ in range(particles)]

    pbest = positions.copy()
    gbest = min(positions, key=fitness)

    print("INITIAL POPULATION")
    print("-" * 60)
    print("Particle\tPosition\tVelocity\tFitness")

    for j in range(particles):
        print(f"{j+1}\t\t{positions[j]:.4f}\t\t{velocities[j]:.4f}\t\t{fitness(positions[j]):.4f}")

    print("\nInitial Global Best:", round(gbest, 4))
    print("Initial Best Fitness:", round(fitness(gbest), 4))

    for i in range(iterations):
        print("\n" + "=" * 65)
        print("ITERATION", i + 1)
        print("=" * 65)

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

        

        print("\nBest Position in Iteration:", round(gbest, 4))
        print("Best Fitness in Iteration:", round(fitness(gbest), 6))

    return gbest, fitness(gbest)


best_x, best_fitness = particle_swarm_optimization()

print("\n" + "=" * 65)
print("FINAL RESULT")
print("=" * 65)
print("Best Solution (x):", round(best_x, 6))
print("Minimum Fitness (x^2):", round(best_fitness, 8))
print("Expected Minimum: x = 0")
print("Expected Fitness: 0")
