
import random
import math

def fitness(x):
    return x**2 + 4*x + 5

def cuckoo_search():
    n = 20
    iterations = 50
    pa = 0.25
    alpha = 0.1
    beta = 1.5
    lower = -10
    upper = 10

    nests = [random.uniform(lower, upper) for _ in range(n)]
    best_nest = min(nests, key=fitness)

    for iteration in range(iterations):
        for i in range(n):
            step = random.gauss(0, 1)
            new_nest = nests[i] + alpha * step

            new_nest = max(lower, min(upper, new_nest))

            k = random.randint(0, n - 1)

            if fitness(new_nest) < fitness(nests[k]):
                nests[k] = new_nest

        for i in range(n):
            if random.random() < pa:
                nests[i] = random.uniform(lower, upper)

        current_best = min(nests, key=fitness)

        if fitness(current_best) < fitness(best_nest):
            best_nest = current_best

        if (iteration + 1) % 10 == 0:
            print("Iterations completed:", iteration + 1)
            print("Best Solution:", round(best_nest, 4))
            print("Minimum Cost:", round(fitness(best_nest), 4))
            print("-" * 40)

    return best_nest, fitness(best_nest)


best_x, min_cost = cuckoo_search()

print("\nFINAL RESULT")
print("Best Solution (x):", round(best_x, 4))
print("Minimum Cost:", round(min_cost, 4))
