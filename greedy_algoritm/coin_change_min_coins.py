def min_coins_greedy(coins, amount):
    coins.sort(reverse=True)      # biggest coin first
    result = []
    for c in coins:
        while amount >= c:        # use this coin as many times as it fits
            amount -= c
            result.append(c)
    return result

coins = [500, 200, 100, 50, 20, 10, 5, 2, 1]
ans = min_coins_greedy(coins, 1024)
print(len(ans), ans)   # 5 [500, 500, 20, 2, 2]