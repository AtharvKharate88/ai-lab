import random

def objective(x):
    return -(x ** 2) + 4 * x + 10

def hill_climbing(start, step_size=0.1, max_iter=1000):
    current = start
    current_val = objective(current)

    for i in range(max_iter):
        neighbor1 = current + step_size
        neighbor2 = current - step_size
        best_neighbor = neighbor1 if objective(neighbor1) > objective(neighbor2) else neighbor2
        best_val = objective(best_neighbor)

        if best_val <= current_val:
            print(f"Local maximum found at iteration {i}")
            break
        current = best_neighbor
        current_val = best_val

    return current, current_val

start = random.uniform(-10, 10)
print(f"Starting point: {start:.4f}")
solution, value = hill_climbing(start)
print(f"Solution: x = {solution:.4f}")
print(f"Objective value: {value:.4f}")
