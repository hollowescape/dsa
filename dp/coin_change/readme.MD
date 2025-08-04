# Coding Round Preparation: Coin Change Problems

The "Coin Change" problems are fundamental Dynamic Programming challenges that test your understanding of state transitions and optimization. There are two main variations: finding the minimum number of coins, and finding the total number of ways to make change.

---

## Problem 1: Coin Change (Minimum Coins)

### Problem Description

You are given an integer array `coins` representing coins of different denominations and an integer `amount` representing a total amount of money.

Write a function to compute the fewest number of coins that you need to make up that `amount`. If that amount of money cannot be made up by any combination of the coins, return `-1`.

You may assume that you have an infinite number of each kind of coin.

**Constraints:**
* `1 <= coins.length <= 12`
* `1 <= coins[i] <= 2^31 - 1`
* `0 <= amount <= 10^4`

---

### 1. Analysis of the Problem

We are looking for the *minimum* number of coins. This immediately suggests optimization and often points to DP or greedy approaches. However, a greedy approach (always picking the largest coin possible) does *not* work for all coin sets (e.g., `coins = [1, 3, 4]`, `amount = 6`. Greedy: `4 + 1 + 1` = 3 coins. Optimal: `3 + 3` = 2 coins). Thus, DP is the way to go.

Let `dp[i]` be the minimum number of coins needed to make up the amount `i`.

* **Goal:** Find `dp[amount]`.
* **Base Case:** `dp[0] = 0` (0 coins needed to make amount 0).
* **Initialization:** All other `dp[i]` should be initialized to a very large number (infinity) to represent an unreachable state.
* **Recurrence Relation:** To find `dp[i]`, we can consider each coin denomination `c` in `coins`. If we use coin `c` to make amount `i`, then the remaining amount needed is `i - c`. The minimum coins for `i` would then be `1` (for coin `c`) plus the minimum coins needed for `i - c`. We want the minimum over all possible `c`:
    `dp[i] = min(dp[i], 1 + dp[i - c])` for each `c` in `coins`, where `i - c >= 0`.

---

### 2. Brainstorming Approaches (Minimum Coins)

#### A. Brute-Force Recursion

**Logic:** Try all possible combinations recursively. For a given `amount`, try subtracting each coin and recursively find the minimum for the remainder.

```python
def coin_change_recursive_brute_force(coins: list[int], amount: int) -> int:
    if amount == 0:
        return 0
    if amount < 0:
        return float('inf') # Cannot make change for negative amount

    min_coins = float('inf')
    for coin in coins:
        res = coin_change_recursive_brute_force(coins, amount - coin)
        if res != float('inf'):
            min_coins = min(min_coins, 1 + res)
            
    return min_coins if min_coins != float('inf') else -1