# Let's break down the House Robber problem and its variations. This is a classic dynamic programming problem!
#
# House Robber
# The "House Robber" problem is a classic dynamic programming challenge. You're a professional robber planning to rob houses along a street. Each house has a certain amount of money. The only constraint stopping you from robbing all of them is that adjacent houses have security systems connected. If you rob two adjacent houses on the same night, the system will automatically call the police. Your goal is to maximize the total amount of money you can rob without alerting the police.
#
# Problem Description
# Given an integer array nums representing the amount of money in each house, return the maximum amount of money you can rob tonight without alerting the police.
#
# Input:
#
# nums: A list of integers, where nums[i] is the amount of money in the i-th house.
#
# Output: The maximum amount of money you can rob.
#
# Constraints:
#
# 1
# le
# textnums.length
# le100
#
# 0
# le
# textnums[i]
# le1000

# Analysis of the Problem
# This problem has the two key characteristics for dynamic programming:
#
# Optimal Substructure: The optimal solution for n houses can be derived from the optimal solutions for fewer than n houses.
#
# Overlapping Subproblems: When computing the maximum money for different numbers of houses, you'll encounter the same subproblems repeatedly.
#
# Let dp[i] be the maximum amount of money you can rob from the first i houses (nums[0] to nums[i-1]).
#
# Goal: Find dp[n], where n is len(nums).
#
# Base Cases:
#
# dp[0] = 0: If there are no houses, you can rob $0.
#
# dp[1] = nums[0]: If there's only one house, you rob that house.
#
# Recurrence Relation: For each house i (using 1-based indexing for dp and 0-based for nums, so house i has money nums[i-1]):
# You have two choices for house i:
#
# Rob house i: If you rob house i, you cannot rob house i-1. So, the total money would be nums[i-1] plus the maximum money you could have robbed from houses up to i-2. This is nums[i-1] + dp[i-2].
#
# Don't rob house i: If you don't rob house i, the maximum money you can get is simply the maximum money you could have robbed from houses up to i-1. This is dp[i-1].
#
# You want the maximum of these two choices:
# dp[i] = max(nums[i-1] + dp[i-2], dp[i-1]) for i
# ge2.

# Detailed Explanation of the Optimal Approach (House Robber - Tabulation)
# Intuition: We build a 1D dp array where dp[i] stores the maximum money that can be robbed from the first i houses. We fill this array iteratively from left to right, using our recurrence relation.
#
# Algorithm Steps:
#
# Get the number of houses: n = len(nums).
#
# Handle small cases:
#
# If n == 0, return 0.
#
# If n == 1, return nums[0].
#
# Create a dp array of size n.
#
# Initialize Base Cases:
#
# dp[0] = nums[0] (Max money from first house is just nums[0]).
#
# dp[1] = max(nums[0], nums[1]) (Max money from first two houses is the max of robbing either one, since robbing both isn't allowed).
#
# Iterate i from 2 to n-1 (representing nums[i]).
#
# Apply the recurrence relation: dp[i] = max(nums[i] + dp[i-2], dp[i-1]).
#
# nums[i] + dp[i-2]: Represents robbing current house i and the max from houses up to i-2.
#
# dp[i-1]: Represents not robbing current house i, so taking the max from houses up to i-1.
#
# The final result is dp[n-1].

# Complexity Analysis (House Robber)
# Time Complexity: O(N). We iterate through the nums array once to fill the dp table.
#
# Space Complexity: O(N) for the dp array.
#
# Space Optimization (O(1))
# Notice that dp[i] only depends on dp[i-1] and dp[i-2]. This means we only need to keep track of the two previous values, not the entire dp array.
#
# Let prev2 be dp[i-2] and prev1 be dp[i-1].
# Then current_max = max(nums[i] + prev2, prev1).
# After calculating current_max, we update prev2 = prev1 and prev1 = current_max for the next iteration.

def rob_optimized_space(nums: list) -> int:
    n = len(nums)
    if n == 0:
        return 0
    if n == 1:
        return nums[0]

    prev2 = nums[0]  # Corresponds to dp[0]
    prev1 = max(nums[0], nums[1])  # Corresponds to dp[1]

    for i in range(2, n):
        current_max = max(nums[i] + prev2, prev1)
        prev2 = prev1
        prev1 = current_max

    return prev1  # prev1 holds the max for dp[n-1]


def rob(nums: list) -> int:
    n = len(nums)

    if n == 0:
        return 0
    if n == 1:
        return nums[0]

    # dp[i] will store the maximum amount of money robbed up to house i (0-indexed)
    dp = [0] * n

    # Base cases
    dp[0] = nums[0]
    dp[1] = max(nums[0], nums[1])  # Choose the max of robbing first or second house

    # Fill the DP table
    for i in range(2, n):
        # Option 1: Rob current house (nums[i]) + max from houses up to i-2
        # Option 2: Don't rob current house, take max from houses up to i-1
        dp[i] = max(nums[i] + dp[i - 2], dp[i - 1])

    return dp[n - 1]  # The last element contains the maximum robbed from all houses