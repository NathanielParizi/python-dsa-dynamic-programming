def minimum_coins(coins, amount):
    """Find the fewest coins needed for an amount with unlimited copies of each coin."""
    if amount < 0 or any(coin <= 0 for coin in coins):
        raise ValueError("expected positive denominations and nonnegative amount")
    unreachable = amount + 1
    best = [0] + [unreachable] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                best[total] = min(best[total], best[total - coin] + 1)
    return -1 if best[amount] == unreachable else best[amount]
