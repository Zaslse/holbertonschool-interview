# Prime Game

`isWinner(x, nums)` returns the player who wins more rounds, or `None` for a tie.
For example, `isWinner(3, [4, 5, 1])` returns `'Ben'`.

Each move removes one prime and its composite multiples. Maria moves first,
so she wins exactly when the number of primes up to the round limit is odd.
A sieve and cumulative prime counts let all rounds share one computation.
