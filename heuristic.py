import math
import random

def simulated_annealing(weights, values, W, t_max=100, t_min=0.1, alpha=0.95, iters=100):
    n = len(weights)
    # počáteční náhodné řešení splňující kapacitu
    sol = [0]*n
    current_w = 0
    order = list(range(n))
    random.shuffle(order)

    for i in order:
        if current_w + weights[i] <= W:
            sol[i] = 1
            current_w += weights[i]

    best_sol = sol.copy()
    best_val = sum(v for v,s in zip(values, sol) if s)
    T = t_max

    while T > t_min:
        for _ in range(iters):
            i = random.randrange(n)
            new_sol = sol.copy()
            new_sol[i] = 1 - new_sol[i]  # flip
            new_val = sum(v for v,s in zip(values, new_sol) if s) if sum(w for w,s in zip(weights,new_sol) if s) <= W else -math.inf
            if new_val > best_val:
                best_val = new_val; best_sol = new_sol.copy()
            # přijmout i když horší s určitou pravděpodobností
            if new_val > sum(v for v,s in zip(values, sol) if s) or random.random() < math.exp((new_val - sum(v for v,s in zip(values, sol) if s)) / T):
                sol = new_sol
        T *= alpha
    return best_val, best_sol

if __name__ == "__main__":
    weights = [2, 3, 4, 5]
    values = [3, 4, 5, 6]
    W = 5
    best_val, best_sol,  = simulated_annealing(weights, values, W)
    print("Best solution:", best_sol)
    print("Best value:", best_val)