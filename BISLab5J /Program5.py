
import numpy as np

def fitness(x):
    return (x[0]-50)**2 + (x[1]-70)**2 + (x[2]-60)**2

def gwo():
    n = 20
    iterations = 50
    dim = 3
    lower = 0
    upper = 100

    wolves = np.random.uniform(lower, upper, (n, dim))

    alpha = np.zeros(dim)
    beta = np.zeros(dim)
    delta = np.zeros(dim)

    alpha_score = float('inf')
    beta_score = float('inf')
    delta_score = float('inf')

    for t in range(iterations):
        for i in range(n):
            score = fitness(wolves[i])

            if score < alpha_score:
                delta_score = beta_score
                delta = beta.copy()

                beta_score = alpha_score
                beta = alpha.copy()

                alpha_score = score
                alpha = wolves[i].copy()

            elif score < beta_score:
                delta_score = beta_score
                delta = beta.copy()

                beta_score = score
                beta = wolves[i].copy()

            elif score < delta_score:
                delta_score = score
                delta = wolves[i].copy()

        a = 2 - t * (2 / iterations)

        for i in range(n):
            for j in range(dim):
                r1, r2 = np.random.random(2)
                A1 = 2 * a * r1 - a
                C1 = 2 * r2
                D_alpha = abs(C1 * alpha[j] - wolves[i][j])
                X1 = alpha[j] - A1 * D_alpha

                r1, r2 = np.random.random(2)
                A2 = 2 * a * r1 - a
                C2 = 2 * r2
                D_beta = abs(C2 * beta[j] - wolves[i][j])
                X2 = beta[j] - A2 * D_beta

                r1, r2 = np.random.random(2)
                A3 = 2 * a * r1 - a
                C3 = 2 * r2
                D_delta = abs(C3 * delta[j] - wolves[i][j])
                X3 = delta[j] - A3 * D_delta

                wolves[i][j] = (X1 + X2 + X3) / 3

            wolves[i] = np.clip(wolves[i], lower, upper)

    f1 = (alpha[0] - 50)**2
    f2 = (alpha[1] - 70)**2
    f3 = (alpha[2] - 60)**2
    min_fitness = f1 + f2 + f3

    print("Optimal Irrigation Values:")
    print("x1 =", round(alpha[0], 4))
    print("x2 =", round(alpha[1], 4))
    print("x3 =", round(alpha[2], 4))

    print("\nIndividual Fitness Values:")
    print("f1 =", round(f1, 6))
    print("f2 =", round(f2, 6))
    print("f3 =", round(f3, 6))

    print("\nMinimum Fitness =", round(min_fitness, 6))

gwo()
