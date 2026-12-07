import random
random.seed(42)

# A chromosome encodes coefficients of a linear expression.
# Express a gene sequence as y = a*x + b.
x_data = [-2, -1, 0, 1, 2]
y_data = [2*x + 3 for x in x_data]

def express(gene, x):
    a, b = gene
    return a * x + b

def fitness(gene):
    return sum((express(gene, x) - y) ** 2
               for x, y in zip(x_data, y_data)) / len(x_data)

population = [[random.randint(-10, 10) for _ in range(2)]
              for _ in range(40)]
for _ in range(100):
    population.sort(key=fitness)
    new_population = [population[0][:]]
    while len(new_population) < 40:
        p1, p2 = random.sample(population[:10], 2)
        child = p1[:]
        if random.random() < 0.8:
            child = p1[:1] + p2[1:]
        for j in range(2):
            if random.random() < 0.2:
                child[j] = random.randint(-10, 10)
        new_population.append(child)
    population = new_population

best = min(population, key=fitness)
print("Best genes:", best)
print("Expressed function: y = %d*x + %d" % tuple(best))
print("Mean squared error:", fitness(best))
