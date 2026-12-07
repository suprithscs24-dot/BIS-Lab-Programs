import random
from concurrent.futures import ThreadPoolExecutor
random.seed(42)

def fitness(x):
    return x ** 2

def update(i, j, noise, old, n):
    neighbors = [old[i][j], old[(i-1) % n][j],
                 old[(i+1) % n][j], old[i][(j-1) % n],
                 old[i][(j+1) % n]]
    best = min(neighbors, key=fitness)
    trial = max(-10, min(10, best + noise))
    return min([best, trial], key=fitness)

def main():
    n = 8
    grid = [[random.uniform(-10, 10) for _ in range(n)]
            for _ in range(n)]
    with ThreadPoolExecutor(max_workers=4) as pool:
        for _ in range(60):
            old = grid
            futures = [pool.submit(update, i, j,
                       random.gauss(0, 0.2), old, n)
                       for i in range(n) for j in range(n)]
            values = [f.result() for f in futures]
            grid = [values[i:i+n] for i in range(0, n*n, n)]
    best = min((x for row in grid for x in row), key=fitness)
    print("Best cell value:", round(best, 8))
    print("Minimum fitness:", fitness(best))

if __name__ == "__main__":
    main()
