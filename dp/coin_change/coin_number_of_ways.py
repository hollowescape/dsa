# Problem 2: Coin Change II (Number of Ways)
# Problem Description
# You are given an integer array coins representing coins of different denominations and an integer amount representing a total amount of money.
#
# Return the number of combinations that make up that amount. If that amount of money cannot be made up by any combination of the coins, return 0.
#
# You may assume that you have an infinite number of each kind of coin. The answer is guaranteed to fit into a 32-bit integer.
#
# Constraints:
#
# 1 <= coins.length <= 12
#
# 1 <= coins[i] <= 2^31 - 1
#
# 0 <= amount <= 5000

# Detailed Explanation of the Optimal Approach (Number of Ways - Tabulation)
# Intuition:
# We need to count combinations. To avoid duplicate permutations, we process coins one by one. When we consider a coin, we update all amounts that can be formed using this coin (in addition to previously considered coins).
#
# Imagine dp[i] is the number of ways to make amount i using coins up to a certain point (i.e., using only the coins processed so far).
#
# Algorithm Steps:
#
# Initialize dp Array:
#
# Create dp array of size amount + 1.
#
# Set dp[0] = 1 (There is one way to make amount 0: by using no coins).
#
# Set all other dp[i] (for i > 0) to 0.
#
# Iterate Through Coins:
#
# Loop coin through each denomination in coins. It's crucial that this is the outer loop.
#
# Iterate Through Amounts:
#
# For each coin, loop i from coin up to amount (inclusive). This i represents the current_amount we are trying to update.
#
# Update dp[i]:
#
# dp[i] += dp[i - coin].
# This step means: "The total number of ways to make current_amount i including combinations with the current coin is dp[i] (ways found so far using previous coins) PLUS the number of ways to make the remaining amount (i - coin) (using any coins, including the current one or previous ones)." By adding dp[i - coin], we consider all combinations that include coin as the last coin added to form i.
#
# Return Result:
#
# After the loops complete, dp[amount] will contain the total number of combinations.
#
# 4. Complexity Analysis (Number of Ways)
# Time Complexity: O(amount
# times
# textnum_coins)
#
# The outer loop runs num_coins times.
#
# The inner loop runs amount times.
#
# Inside the inner loop, operations are constant time.
#
# Space Complexity: O(amount)
#
# For the dp array of size amount + 1.


def change(amount: int, coins: list[int]) -> int:
    """
    Computes the number of combinations that make up a given amount.

    Args:
        amount: The total amount of money to make up.
        coins: A list of coin denominations available.

    Returns:
        The number of combinations (ways) to make the amount.
    """
    # dp[i] will store the number of ways to make amount i
    # Initialize dp[0] to 1 (one way to make amount 0: use no coins)
    # All other amounts are initially 0 ways
    dp = [0] * (amount + 1)
    dp[0] = 1

    # Iterate through each coin denomination
    # This outer loop ensures combinations are counted, not permutations.
    for coin in coins:
        # For each coin, iterate through amounts from the coin's value up to the target amount
        for i in range(coin, amount + 1):
            # The number of ways to make amount 'i' is increased by
            # the number of ways to make 'i - coin' (using current coin)
            dp[i] += dp[i - coin]

    return dp[amount]