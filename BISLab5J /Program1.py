
import numpy as np
import random
import matplotlib.pyplot as plt

AREA = 100
NUM_SENSORS = 10
RADIUS = 20

POP_SIZE = 30
MAX_ITER = 100
PC = 0.8
PM = 0.1

random.seed(42)
np.random.seed(42)

x, y = np.meshgrid(
    np.arange(0, AREA + 1, 5),
    np.arange(0, AREA + 1, 5)
)

grid = np.column_stack((x.ravel(), y.ravel()))

def fitness(solution):
    distances = np.sqrt(
        (grid[:, None, 0] - solution[None, :, 0])**2 +
        (grid[:, None, 1] - solution[None, :, 1])**2
    )
    covered = np.any(distances <= RADIUS, axis=1)
    return np.sum(covered) / len(grid) * 100

population = [
    np.random.uniform(0, AREA, (NUM_SENSORS, 2))
    for _ in range(POP_SIZE)
]

best_solution = None
best_fitness = -1

initial_coverage = max(fitness(p) for p in population)

for iteration in range(MAX_ITER):

    population.sort(key=fitness, reverse=True)

    if fitness(population[0]) > best_fitness:
        best_fitness = fitness(population[0])
        best_solution = population[0].copy()

    new_population = [best_solution.copy()]

    while len(new_population) < POP_SIZE:

        p1, p2 = random.sample(population[:15], 2)
        child = p1.copy()

        if random.random() < PC:
            mask = np.random.rand(NUM_SENSORS, 1) < 0.5
            child = np.where(mask, p1, p2)

        for i in range(NUM_SENSORS):
            if random.random() < PM:
                child[i] += np.random.normal(0, 5, 2)

        child = np.clip(child, 0, AREA)
        new_population.append(child)

    population = new_population

    if (iteration + 1) % 20 == 0:
        print("Iteration:", iteration + 1,
              "Coverage:", round(best_fitness, 2), "%")

print("\n--- GA OPTIMIZED WSN DEPLOYMENT ---")
print("Number of Sensors:", NUM_SENSORS)
print("Sensing Radius:", RADIUS, "meters")
print("Initial Coverage:", round(initial_coverage, 2), "%")
print("Final Coverage:", round(best_fitness, 2), "%")

print("\nOptimized Sensor Positions:")
for i, (sx, sy) in enumerate(best_solution):
    print("Sensor", i+1, ":", round(sx, 2), round(sy, 2))

plt.figure(figsize=(8, 8))

for i, (sx, sy) in enumerate(best_solution):
    circle = plt.Circle((sx, sy), RADIUS,
                        color='blue', fill=False)
    plt.gca().add_patch(circle)
    plt.scatter(sx, sy, color='red')
    plt.text(sx+1, sy+1, str(i+1))

plt.xlim(0, AREA)
plt.ylim(0, AREA)
plt.xlabel("X Coordinate")
plt.ylabel("Y Coordinate")
plt.title("GA Optimized WSN Deployment")
plt.grid()
plt.gca().set_aspect('equal')
plt.show()
