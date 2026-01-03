import random
import time
import matplotlib.pyplot as plt

from bruteforce import brute_knapsack
from heuristic import simulated_annealing

def generate_instance(n, seed=42):
    random.seed(seed)
    weights = [random.randint(1, 20) for _ in range(n)]
    values = [random.randint(1, 30) for _ in range(n)]
    capacity = int(0.4 * sum(weights))
    return weights, values, capacity

def main():
    ns = []
    times_bf = []
    times_h = []

    for n in range(5, 28):
        print(f"\n▶ Testing n = {n}", flush=True)

        weights, values, capacity = generate_instance(n, seed=42)

        # --- bruteforce ---
        print("  Bruteforce started...", flush=True)
        start = time.perf_counter()
        brute_knapsack(weights, values, capacity)
        t_bf = time.perf_counter() - start
        print(f"  Bruteforce finished in {t_bf:.3f} s", flush=True)

        if t_bf > 3600:
            print("Time limit exceeded, stopping experiment.", flush=True)
            break

        print("Heuristic (Simulated Annealing) started...", flush=True)
        start = time.perf_counter()
        simulated_annealing(weights, values, capacity)
        t_h = time.perf_counter() - start
        print(f"Heuristic finished in {t_h:.3f} s", flush=True)

        ns.append(n)
        times_bf.append(t_bf)
        times_h.append(t_h)

    plt.figure()
    plt.plot(ns, times_bf, marker='o')
    plt.xlabel("Počet předmětů (n)")
    plt.ylabel("Čas běhu [s]")
    plt.title("0/1 Knapsack – bruteforce")
    plt.grid(True)
    plt.show()

    plt.figure()
    plt.plot(ns, times_h, marker='o')
    plt.xlabel("Počet předmětů (n)")
    plt.ylabel("Čas běhu [s]")
    plt.title("0/1 Knapsack – heuristický algoritmus (Simulated Annealing)")
    plt.grid(True)
    plt.show()

    # 3️⃣ Společný graf
    plt.figure()
    plt.plot(ns, times_bf, marker='o', label="Bruteforce")
    plt.plot(ns, times_h, marker='s', label="Heuristika")
    plt.xlabel("Počet předmětů (n)")
    plt.ylabel("Čas běhu [s]")
    plt.title("Porovnání algoritmů – 0/1 Knapsack")
    plt.legend()
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    main()
