# Knapsack Problem (0/1 and Unbounded)
# The Knapsack Problem is a classic optimization problem where you're given a set of items, each with a weight and a value, and a knapsack with a maximum weight capacity. The goal is to select a subset of items to put into the knapsack such that the total value is maximized, while the total weight does not exceed the knapsack's capacity.
#
# The variations distinguish how many of each item you can take.
#
# 0/1 Knapsack Problem
# In the 0/1 Knapsack Problem, you can either take an item completely (1) or not take it at all (0). You cannot take a fraction of an item, and you only have one of each item.
#
# Problem Description
# Given a list of items, each with a weight and value, and a knapsack with a capacity, find the maximum total value that can be put into the knapsack.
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
# Analysis of the Problem (0/1 Knapsack)
# This problem exhibits optimal substructure (the optimal solution for a knapsack of a certain capacity depends on optimal solutions for smaller capacities and subsets of items) and overlapping subproblems (the same subproblems are encountered multiple times). These characteristics make dynamic programming an ideal approach.
#
# Let dp[i][w] represent the maximum value that can be obtained using the first i items with a knapsack capacity of w.
#
# Goal: Find dp[n][capacity], where n is the total number of items.
#
# Base Cases:
#
# dp[0][w] = 0 for all w (no items, no value).
#
# dp[i][0] = 0 for all i (knapsack capacity is 0, no items can be taken).
#
# Recurrence Relation: For item i (with weights[i-1] and values[i-1]):
#
# If weights[i-1] > w (current item is too heavy for current capacity):
# We cannot include the current item. The maximum value remains the same as without considering this item.
# dp[i][w] = dp[i-1][w]
#
# Else (weights[i-1] \le w, current item can be included):
# We have two choices:
#
# Exclude the current item: The value is dp[i-1][w].
#
# Include the current item: The value is values[i-1] plus the maximum value from the remaining capacity (w - weights[i-1]) using the previous items: values[i-1] + dp[i-1][w - weights[i-1]].
# We choose the maximum of these two options:
# dp[i][w] = max(dp[i-1][w], values[i-1] + dp[i-1][w - weights[i-1]])


# Detailed Explanation of the Optimal Approach (0/1 Knapsack - Tabulation)
# Intuition: We build a 2D table dp where dp[i][w] stores the maximum value using the first i items with a capacity of w. We systematically fill this table from smaller subproblems to larger ones.
#
# Algorithm Steps:
#
# Get the number of items: n = len(weights).
#
# Create a 2D dp array of size (n + 1) x (capacity + 1). Initialize all values to 0.
#
# Iterate i from 1 to n (inclusive), representing the current item being considered.
#
# Inside, iterate w from 1 to capacity (inclusive), representing the current knapsack weight capacity.
#
# Inside the loops:
#
# If weights[i-1] > w: The current item's weight is greater than the current capacity. We cannot include this item. So, the maximum value is the same as the maximum value achievable with the previous i-1 items and the same capacity w.
# dp[i][w] = dp[i-1][w]
#
# Else (weights[i-1] \le w): The current item can potentially be included. We compare two scenarios:
#
# Not including the current item: The value is dp[i-1][w].
#
# Including the current item: The value is values[i-1] (value of the current item) plus the maximum value we could get from the remaining capacity (w - weights[i-1]) using the previous i-1 items (dp[i-1][w - weights[i-1]]).
# dp[i][w] = max(dp[i-1][w], values[i-1] + dp[i-1][w - weights[i-1]])
#
# The final result is dp[n][capacity].
#
# Complexity Analysis (0/1 Knapsack)
# Time Complexity: O(n
# times
# textcapacity). We fill an (n+1) x (capacity+1) DP table, and each cell takes constant time to compute.
#
# Space Complexity: O(n
# times
# textcapacity) for the 2D dp table.

def knapsack_01(weights: list, values: list, capacity: int) -> int:
    n = len(weights)

    # dp[i][w] will store the maximum value achievable with first i items and capacity w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # Build DP table
    for i in range(1, n + 1):  # Iterate through items
        for w in range(1, capacity + 1):  # Iterate through capacities
            # Current item's weight and value
            current_weight = weights[i - 1]
            current_value = values[i - 1]

            if current_weight > w:
                # If current item's weight is more than current knapsack capacity,
                # cannot include this item. Value is same as without this item.
                dp[i][w] = dp[i - 1][w]
            else:
                # Max of:
                # 1. Not including the current item (dp[i-1][w])
                # 2. Including the current item (current_value + dp[i-1][w - current_weight])
                dp[i][w] = max(dp[i - 1][w], current_value + dp[i - 1][w - current_weight])

    return dp[n][capacity]