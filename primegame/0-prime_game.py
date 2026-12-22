#!/usr/bin/python3
"""Determine the overall winner of the prime game."""


def isWinner(x, nums):
    """Return the player with more wins, or None if there is no winner."""
    if x <= 0 or not nums or len(nums) < x:
        return None

    rounds = nums[:x]
    limit = max(1, max(rounds))
    counts = [0, 0] + [1] * (limit - 1)
    for prime in range(2, int(limit ** 0.5) + 1):
        if counts[prime]:
            for multiple in range(prime * prime, limit + 1, prime):
                counts[multiple] = 0

    # Each move removes exactly one prime. Maria wins on odd counts.
    for n in range(2, limit + 1):
        counts[n] += counts[n - 1]

    maria = sum(counts[n] % 2 for n in rounds if n >= 2)
    ben = x - maria
    if maria == ben:
        return None
    return 'Maria' if maria > ben else 'Ben'
