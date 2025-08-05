# Subset Sum Problem 💰
# The Subset Sum Problem is a classic problem in computer science (specifically, a known NP-complete problem). It asks whether a subset of a given set of non-negative integers sums up to a specific target value.
#
# Problem Description
# Given a set of non-negative integers nums and a target sum target, determine if there exists a subset of nums whose elements sum up to target.
#
# Example:
#
# nums = [3, 34, 4, 12, 5, 2]
#
# target = 9
#
# Output: True (because 4 + 5 = 9 or 3 + 4 + 2 = 9)
#
# Approaches
# This problem is typically solved using Dynamic Programming (DP). It can also be solved with Backtracking, but DP is generally more efficient for larger inputs, especially when caching intermediate results helps.
#
# 1. Dynamic Programming Approach (Tabulation) 📊
# The DP approach builds a boolean table (or array) where dp[i] is True if a sum i can be formed using a subset of the numbers considered so far, and False otherwise.
#
# Algorithm Steps:
#
# Initialize dp array: Create a boolean array dp of size target + 1.
#
# dp[0] = True (because a sum of 0 can always be achieved by choosing an empty subset).
#
# All other dp[i] should be False.
#
# Iterate through numbers: For each num in the input nums array:
#
# Iterate through possible sums (from target down to num): For each j from target down to num:
#
# dp[j] = dp[j] or dp[j - num]
#
# This means: dp[j] is True if either:
#
# dp[j] was already True (meaning sum j could be formed without using the current num).
#
# OR dp[j - num] is True (meaning sum j - num could be formed, and by adding the current num, we can achieve sum j).
#
# Why iterate j downwards? To avoid using the same num multiple times within a single subset. If you iterate upwards, dp[j - num] might have already incorporated the current num, leading to an incorrect result (it would be like allowing infinite quantities of each number, which is a different problem - Unbounded Knapsack/Coin Change).
#
# Result: dp[target] will be True if a subset sums to target, False otherwise.
#
# Complexity Analysis (Subset Sum DP)
# Time Complexity: O(N
# cdot
# texttarget), where N is the number of elements in nums and target is the target sum. We have nested loops, one for each number and one for each possible sum up to target.
#
# Space Complexity: O(
# texttarget). We use a boolean array of size target + 1.
#
# Code Example: Subset Sum (Python)
# Python

class Solution:
    def canPartition(self, nums: list[int], target: int) -> bool:
        """
        Determines if a subset of nums sums up to the given target.
        """
        # dp[i] will be true if sum i can be achieved
        dp = [False] * (target + 1)
        dp[0] = True  # Sum 0 is always possible (empty set)

        for num in nums:
            # Iterate backwards to ensure each number is used at most once
            for j in range(target, num - 1, -1):
                dp[j] = dp[j] or dp[j - num]

        return dp[target]