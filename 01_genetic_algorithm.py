import random
import math
random.seed(42)

def fitness(x):
    return x * math.sin(10 * math.pi * x) + 1

population = [random.uniform(-1, 2) for _ in range(40)]
for generation in range(100):
    best = max(population, key=fitness)
    new_population = [best]
    while len(new_population) < 40:
        p1 = max(random.sample(population, 3), key=fitness)
        p2 = max(random.sample(population, 3), key=fitness)
        child = p1
        if random.random() < 0.9:
            a = random.random()
            child = a * p1 + (1 - a) * p2
        if random.random() < 0.2:
            child += random.gauss(0, 0.1)
        new_population.append(max(-1, min(2, child)))
    population = new_population

best = max(population, key=fitness)
print("Best x:", round(best, 6))
print("Maximum fitness:", round(fitness(best), 6))
