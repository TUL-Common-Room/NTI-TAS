def brute_knapsack(weights, values, W):
    n = len(weights)
    best_val = 0
    best_mask = 0
    for mask in range(1<<n):
        total_w = 0
        total_v = 0
        for i in range(n):
            # Zjistíme, jestli je i-tý předmět v aktuální kombinaci z mask
            if mask & (1<<i):
                total_w += weights[i]
                if total_w > W:
                    break
                total_v += values[i]
        else:
            if total_v > best_val:
                best_val = total_v
                best_mask = mask
    return best_val, best_mask

if __name__ == "__main__":
    weights = [2, 3, 4, 5]
    values = [3, 4, 5, 6]
    W = 5

    result = brute_knapsack(weights, values, W)
    print(result)
