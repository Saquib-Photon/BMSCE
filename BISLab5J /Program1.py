
import random

def fitness(x):
    return x**2

def genetic_algorithm():
    population_size = 10
    generations = 50
    mutation_rate = 0.1

    population = [random.uniform(-10, 10) for _ in range(population_size)]

    for generation in range(generations):
        population.sort(key=fitness, reverse=True)

        new_population = population[:2]

        while len(new_population) < population_size:
            parent1 = random.choice(population[:5])
            parent2 = random.choice(population[:5])

            child = (parent1 + parent2) / 2

            if random.random() < mutation_rate:
                child += random.uniform(-1, 1)

            child = max(-10, min(10, child))

            new_population.append(child)

        population = new_population

    best_solution = max(population, key=fitness)

    return best_solution, fitness(best_solution)

best_x, best_fitness = genetic_algorithm()

print("Best Solution:", best_x)
print("Maximum Fitness:", best_fitness)
