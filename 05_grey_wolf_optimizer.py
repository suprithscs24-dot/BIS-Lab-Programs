import random
random.seed(42)

def fitness(x):
    return sum(t ** 2 for t in x)

wolves = [[random.uniform(-5, 5) for _ in range(2)]
          for _ in range(25)]
best = min(wolves, key=fitness)[:]
for t in range(100):
    wolves.sort(key=fitness)
    alpha, beta, delta = wolves[:3]
    a = 2 * (1 - t / 99)
    new_wolves = []
    for wolf in wolves:
        position = []
        for j in range(2):
            estimates = []
            for leader in [alpha, beta, delta]:
                A = 2 * a * random.random() - a
                C = 2 * random.random()
                D = abs(C * leader[j] - wolf[j])
                estimates.append(leader[j] - A * D)
            value = sum(estimates) / 3
            position.append(max(-5, min(5, value)))
        new_wolves.append(position)
    wolves = new_wolves
    best = min([best] + wolves, key=fitness)[:]

print("Best solution:", best)
print("Minimum fitness:", fitness(best))
