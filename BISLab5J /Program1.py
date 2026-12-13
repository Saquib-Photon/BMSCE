import random


def fitness(x):
    return x**2


def genetic_algorithm():
    population_size = 10
    generations = 50
    mutation_rate = 0.1

    population = [random.uniform(-10, 10) for _ in range(population_size)]

    for generation in range(1, generations + 1):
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

        if generation % 10 == 0:
            population.sort(key=fitness, reverse=True)
            best_solution = population[0]
            best_fitness = fitness(best_solution)
            average_fitness = sum(fitness(x) for x in population) / population_size

            print(f"\nGeneration {generation}:")
            print("  Population (x, fitness):")
            for index, individual in enumerate(population, start=1):
                print(f"    {index}. x={individual:.6f}, fitness={fitness(individual):.6f}")
            print(f"  Best Solution: x={best_solution:.6f}")
            print(f"  Best Fitness: {best_fitness:.6f}")
            print(f"  Average Fitness: {average_fitness:.6f}")

    best_solution = max(population, key=fitness)

    return best_solution, fitness(best_solution)


best_x, best_fitness = genetic_algorithm()

print("\nFinal Result:")
print("Best Solution:", best_x)
print("Maximum Fitness:", best_fitness)
