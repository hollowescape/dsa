# Unbounded Knapsack Problem (a.k.a. Complete Knapsack Problem)
# In the Unbounded Knapsack Problem, you can take multiple instances of the same item.
#
# Problem Description
# Given a list of items, each with a weight and value, and a knapsack with a capacity, find the maximum total value that can be put into the knapsack. You can take any number of each item.
#
# Input:
#
# weights: A list of integers representing the weights of items.
#
# values: A list of integers representing the values of items.
#
# capacity: An integer representing the maximum weight the knapsack can hold.
#
# Output: The maximum total value.
#
# Constraints:
#
# 1
# le
# textnumberofitems
# le100
#
# 1
# le
# textweight,value
# le1000
#
# 1
# le
# textcapacity
# le1000
#
# Analysis of the Problem (Unbounded Knapsack)
# Similar to 0/1 Knapsack, this problem also benefits from dynamic programming due to optimal substructure and overlapping subproblems. The key difference lies in the recurrence relation, as we can reuse items.
#
# Let dp[w] represent the maximum value that can be obtained with a knapsack capacity of w.
#
# Goal: Find dp[capacity].
#
# Base Cases: dp[0] = 0 (0 capacity, 0 value).
#
# Recurrence Relation: For each capacity w from 1 to capacity:
# dp[w] = max(dp[w], values[i] + dp[w - weights[i]]) for all items i such that weights[i] \le w.
#
# The crucial difference from 0/1 Knapsack is that when considering including an item, we look at dp[w - weights[i]] which means we are still considering the same set of items (including item i) for the remaining capacity. In 0/1 Knapsack, it was dp[i-1][w - weights[i-1]], meaning we moved to the previous item for the remaining capacity.
#
# Detailed Explanation of the Optimal Approach (Unbounded Knapsack - Tabulation)
# Intuition: We build a 1D dp array where dp[w] stores the maximum value for a knapsack of capacity w. We iterate through all possible capacities and for each capacity, we try to see if adding any item (multiple times) can increase the value.
#
# Algorithm Steps:
#
# Get the number of items: n = len(weights).
#
# Create a 1D dp array of size (capacity + 1). Initialize dp[0] to 0, and all other values to 0.
#
# Iterate w from 1 to capacity (inclusive), representing the current knapsack weight capacity.
#
# Inside this loop, iterate through each item i from 0 to n-1.
#
# If weights[i] \le w:
# It means we can potentially include item i. If we include item i, the remaining capacity would be w - weights[i]. The value obtained would be values[i] plus the maximum value for dp[w - weights[i]]. We take the maximum of the current dp[w] and this new potential value.
# dp[w] = max(dp[w], values[i] + dp[w - weights[i]])
#
# The final result is dp[capacity].
#
# Complexity Analysis (Unbounded Knapsack)
# Time Complexity: O(n
# times
# textcapacity). We have nested loops: outer loop iterates through capacities, inner loop iterates through items.
#
# Space Complexity: O(
# textcapacity) for the 1D dp array.

def knapsack_unbounded(weights: list, values: list, capacity: int) -> int:
    n = len(weights)

    # dp[w] will store the maximum value achievable with capacity w
    dp = [0] * (capacity + 1)

    # Build DP table
    for w in range(1, capacity + 1):  # Iterate through capacities
        for i in range(n):  # Iterate through items
            current_weight = weights[i]
            current_value = values[i]

            if current_weight <= w:
                # If including the current item, update dp[w] with the max value
                # from taking this item and whatever was achievable with remaining capacity
                dp[w] = max(dp[w], current_value + dp[w - current_weight])

    return dp[capacity]