#!/usr/bin/python3
"""Find the minimum number of coins required to make change."""


def makeChange(coins, total):
    """Return the fewest coins needed to form the given total."""
    if total <= 0:
        return 0

    values = sorted(set(coin for coin in coins if coin <= total))

    if not values:
        return -1

    def gcd(a, b):
        """Calculate the greatest common divisor of two integers."""
        while b:
            a, b = b, a % b
        return a

    divisor = values[0]
    for coin in values[1:]:
        divisor = gcd(divisor, coin)

    if total % divisor != 0:
        return -1

    total //= divisor
    values = [coin // divisor for coin in values]

    unreachable = total + 1
    dp = [unreachable] * (total + 1)
    dp[0] = 0

    for coin in values:
        for amount in range(coin, total + 1):
            candidate = dp[amount - coin] + 1
            if candidate < dp[amount]:
                dp[amount] = candidate

    if dp[total] == unreachable:
        return -1

    return dp[total]
