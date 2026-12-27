def min_coins_greedy(coins: list[int], amount: int) -> list[int]:
    coins = sorted(coins, reverse=True)
    used = []

    for coin in coins:
        while amount >= coin:
            amount -= coin
            used.append(coin)

    return used




#examplẽ̃
print(min_coins_greedy([1, 2, 5], 21))  # Output: [5, 5, 1]