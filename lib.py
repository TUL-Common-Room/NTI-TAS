import random

def generate_instance(n, seed=42):
    random.seed(seed)
    weights = [random.randint(1, 20) for _ in range(n)]
    values = [random.randint(1, 30) for _ in range(n)]
    capacity = int(0.4 * sum(weights))
    return weights, values, capacity