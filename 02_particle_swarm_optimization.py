import random
random.seed(42)

def fitness(x):
    return x ** 2

n = 30
w, c1, c2 = 0.7, 1.5, 1.5
x = [random.uniform(-10, 10) for _ in range(n)]
v = [random.uniform(-1, 1) for _ in range(n)]
pbest = x[:]
gbest = min(pbest, key=fitness)

for _ in range(100):
    for i in range(n):
        r1, r2 = random.random(), random.random()
        v[i] = (w * v[i] + c1 * r1 * (pbest[i] - x[i])
                + c2 * r2 * (gbest - x[i]))
        x[i] = max(-10, min(10, x[i] + v[i]))
        if fitness(x[i]) < fitness(pbest[i]):
            pbest[i] = x[i]
    gbest = min(pbest, key=fitness)

print("Best position:", round(gbest, 8))
print("Minimum fitness:", fitness(gbest))
