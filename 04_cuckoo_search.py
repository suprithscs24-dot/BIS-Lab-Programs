import random
import math
random.seed(42)

def fitness(x):
    return x ** 2

# Mantegna's method for Levy flight steps (beta = 1.5)
beta = 1.5
sigma = (math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
         / (math.gamma((1 + beta) / 2) * beta
            * 2 ** ((beta - 1) / 2))) ** (1 / beta)

def levy():
    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)
    return u / max(abs(v), 1e-12) ** (1 / beta)

n, pa = 25, 0.25
nests = [random.uniform(-10, 10) for _ in range(n)]
best = min(nests, key=fitness)
for _ in range(100):
    for i in range(n):
        new = max(-10, min(10, nests[i] + 0.1 * levy()))
        j = random.randrange(n)
        if fitness(new) < fitness(nests[j]):
            nests[j] = new
    nests.sort(key=fitness)
    for i in range(n - int(pa * n), n):
        nests[i] = random.uniform(-10, 10)
    best = min([best] + nests, key=fitness)

print("Best position:", round(best, 8))
print("Minimum fitness:", fitness(best))
