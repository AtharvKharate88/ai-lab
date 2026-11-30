import math
import random

def objective(x):
    return -(x ** 2) + 4 * x + 10

def simulated_annealing(start, temp=1000, cooling=0.995, min_temp=1e-3, max_iter=10000):
    current = start
    current_val = objective(current)
    best = current
    best_val = current_val

    for i in range(max_iter):
        if temp < min_temp:
            break
        neighbor = current + random.uniform(-1, 1)
        neighbor_val = objective(neighbor)
        delta = neighbor_val - current_val

        if delta > 0 or random.random() < math.exp(delta / temp):
            current = neighbor
            current_val = neighbor_val

        if current_val > best_val:
            best = current
            best_val = current_val

        temp *= cooling

    return best, best_val

start = random.uniform(-10, 10)
print(f"Starting point: {start:.4f}")
solution, value = simulated_annealing(start)
print(f"Best solution found: x = {solution:.4f}")
print(f"Objective value: {value:.4f}")
