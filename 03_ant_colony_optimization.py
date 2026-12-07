import random
import math
random.seed(42)

cities = [(0, 0), (2, 0), (3, 2), (1, 3), (0, 2)]
n = len(cities)
d = [[math.dist(a, b) for b in cities] for a in cities]
pheromone = [[1.0] * n for _ in range(n)]
alpha, beta, rho = 1, 2, 0.3
best_route, best_distance = None, float("inf")

for _ in range(50):
    tours = []
    for ant in range(20):
        route = [random.randrange(n)]
        remaining = set(range(n)) - set(route)
        while remaining:
            i = route[-1]
            options = sorted(remaining)
            weights = [pheromone[i][j] ** alpha / d[i][j] ** beta
                       for j in options]
            j = random.choices(options, weights=weights)[0]
            route.append(j)
            remaining.remove(j)
        route.append(route[0])
        length = sum(d[i][j] for i, j in zip(route, route[1:]))
        tours.append((route, length))
        if length < best_distance:
            best_route, best_distance = route[:], length
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= 1 - rho
    for route, length in tours:
        for i, j in zip(route, route[1:]):
            pheromone[i][j] += 1 / length
            pheromone[j][i] += 1 / length

print("Best route:", [i + 1 for i in best_route])
print("Shortest distance:", round(best_distance, 6))
