# Detailed Explanation of the Optimal Approach (Minimum Coins - Tabulation)
# Intuition:
# We are solving for the "minimum number of coins," which implies finding the shortest path or fewest steps. We can think of amounts as nodes in a graph and coin denominations as edge weights (each edge costs 1 coin). We want to find the minimum "distance" from amount 0 to amount. This is a classic shortest path on an unweighted graph, perfectly suited for Breadth-First Search (BFS) if we were modeling it explicitly, or DP which implicitly does a similar level-by-level build-up.
#
# Our dp array will store the minimum coins needed for each amount.
# dp[x] = fewest coins to make amount x.
#
# Algorithm Steps:
#
# Initialize dp Array:
#
# Create dp array of size amount + 1.
#
# Set dp[0] = 0 (zero coins needed for zero amount).
#
# Set all other dp[i] (for i > 0) to float('inf'). This sentinel value signifies that, for now, these amounts are considered unreachable.
#
# Iterate Through Amounts:
#
# Loop i from 1 to amount (inclusive). This i represents the current_amount we are trying to find the minimum coins for.
#
# Iterate Through Coins:
#
# For each current_amount i, iterate through every coin denomination in the coins list.
#
# Update dp[i]:
#
# Check Validity: If i - coin >= 0 (meaning we can actually use this coin without going into a negative amount) AND dp[i - coin] is not float('inf') (meaning the subproblem i - coin is actually solvable):
#
# Minimize: dp[i] = min(dp[i], 1 + dp[i - coin]). This step says: "The minimum coins for current_amount i is the minimum of its current best known value OR (1 coin (the current coin) + the minimum coins needed for the remaining amount i - coin)".
#
# Return Result:
#
# After the loops complete, dp[amount] will hold the fewest number of coins.
#
# If dp[amount] is still float('inf'), it means the amount cannot be formed by the given coins, so return -1. Otherwise, return dp[amount].
#
# 4. Complexity Analysis (Minimum Coins)
# Time Complexity: O(amount
# times
# textnum_coins)
#
# The outer loop runs amount times.
#
# The inner loop runs num_coins times (for each coin denomination).
#
# Inside the inner loop, operations are constant time.
#
# Space Complexity: O(amount)
#
# For the dp array of size amount + 1


def coin_change(coins: list[int], amount: int) -> int:
    """
    Computes the fewest number of coins needed to make up a given amount.

    Args:
        coins: A list of coin denominations available.
        amount: The total amount of money to make up.

    Returns:
        The fewest number of coins needed, or -1 if the amount cannot be made.
    """
    # dp[i] will store the minimum number of coins needed to make amount i
    # Initialize with float('inf') for all amounts > 0, and 0 for amount 0
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    # Iterate through each amount from 1 up to the target amount
    for i in range(1, amount + 1):
        # For each amount, consider all available coin denominations
        for coin in coins:
            # If the current coin can be used (i.e., amount - coin is non-negative)
            # and the subproblem (amount - coin) is solvable (not infinity)
            if i - coin >= 0 and dp[i - coin] != float('inf'):
                # Update dp[i] with the minimum of its current value
                # and (1 + min coins for the remaining amount)
                dp[i] = min(dp[i], 1 + dp[i - coin])

    # If dp[amount] is still infinity, it means the amount cannot be made
    return dp[amount] if dp[amount] != float('inf') else -1