# Target Sum Problem 🎯 (Specific Variant)
# The Target Sum Problem (often seen on platforms like LeetCode) is a specific variant where you need to find the number of ways to assign + or - signs to each integer in nums such that their sum equals target.
#
# Problem Description
# You are given an integer array nums and an integer target.
# You want to build an expression by adding one of the symbols '+' or '-' before each integer in nums and then concatenate all the integers.
# Return the number of different expressions that you can build, which evaluate to target.
#
# Example:
#
# nums = [1, 1, 1, 1, 1]
#
# target = 3
#
# Output: 5
#
# -1 + 1 + 1 + 1 + 1 = 3
#
# +1 - 1 + 1 + 1 + 1 = 3
#
# +1 + 1 - 1 + 1 + 1 = 3
#
# +1 + 1 + 1 - 1 + 1 = 3
#
# +1 + 1 + 1 + 1 - 1 = 3
#
# Approaches
# This problem can be solved using Recursion with Memoization (Top-Down DP) or by transforming it into a Subset Sum problem (Bottom-Up DP).

# This is a clever mathematical transformation that allows using a variant of the Subset Sum DP.
#
# Let P be the sum of numbers assigned a + sign, and N be the sum of numbers assigned a - sign.
# We want to find the number of ways such that P - N = target.
#
# We also know that P + N = total_sum (sum of all numbers in nums).
#
# Adding these two equations:
# (P - N) + (P + N) = target + total_sum
# 2P = target + total_sum
# P = (target + total_sum) / 2
#
# This means the problem is equivalent to finding the number of subsets whose sum is P = (target + total_sum) / 2.
#
# Constraints for P:
#
# (target + total_sum) must be non-negative.
#
# (target + total_sum) must be an even number. If not, it's impossible to form target, so return 0.
#
# Algorithm Steps (Transformed DP):
#
# Calculate total_sum = sum(nums).
#
# Calculate s_prime = (target + total_sum).
#
# If s_prime < 0 or s_prime % 2 != 0: return 0.
#
# P_target = s_prime / 2. Now the problem is: find the number of ways to achieve P_target using a subset of nums.
#
# Initialize dp array: Create a dp array of size P_target + 1.
#
# dp[0] = 1 (There's one way to achieve sum 0: choose an empty subset).
#
# All other dp[i] should be 0.
#
# Iterate through numbers: For each num in the input nums array:
#
# Iterate through possible sums (from P_target down to num): For each j from P_target down to num:
#
# dp[j] = dp[j] + dp[j - num]
#
# This means: the number of ways to achieve sum j is the sum of:
#
# Ways to achieve sum j without using num.
#
# Ways to achieve sum j - num (and then add num to it).
#
# Result: dp[P_target] will be the number of ways.
#
# Complexity Analysis (Target Sum Transformed DP)
# Time Complexity: O(N
# cdot
# texttotal_sum), where N is the number of elements in nums and total_sum is the sum of all elements in nums.
#
# Space Complexity: O(
# texttotal_sum). We use an integer array of size total_sum / 2 + 1

class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        total_sum = sum(nums)

        # Edge case: If the absolute target is greater than the total sum, impossible
        if abs(target) > total_sum:
            return 0

        # Transformation: P - N = target and P + N = total_sum
        # Adding them: 2P = target + total_sum
        # So, P = (target + total_sum) / 2

        # If (target + total_sum) is negative or odd, it's impossible to find integer P
        if (target + total_sum) < 0 or (target + total_sum) % 2 != 0:
            return 0

        # The new target for the subset sum problem
        subset_sum_target = (target + total_sum) // 2

        # dp[i] will store the number of ways to achieve sum 'i'
        dp = [0] * (subset_sum_target + 1)
        dp[0] = 1  # There is one way to get a sum of 0 (by choosing an empty subset)

        for num in nums:
            # Iterate backwards to avoid using the same number multiple times for one subset
            for j in range(subset_sum_target, num - 1, -1):
                dp[j] += dp[j - num]

        return dp[subset_sum_target]

    