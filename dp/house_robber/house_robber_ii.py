# House Robber II (Circular Houses)
# This is a variation where the houses are arranged in a circle. This adds a new constraint: the first house and the last house are now adjacent. This means you cannot rob both the first and the last house simultaneously.
#
# Problem Description
# Same as House Robber, but the houses are arranged in a circle. The first house and the last house are considered adjacent.
#
# Input:
#
# nums: A list of integers.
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
#
# Analysis of the Problem (House Robber II)
# The circular arrangement introduces a dependency between nums[0] and nums[n-1]. You cannot include both in your loot. This immediately suggests breaking the problem into two subproblems that can be solved using the original House Robber logic:
#
# Case 1: Rob the first house (nums[0]): If you rob nums[0], you cannot rob nums[n-1]. So, the problem reduces to finding the maximum money from nums[0] to nums[n-2] (excluding the last house).
#
# Case 2: Don't rob the first house (nums[0]): If you don't rob nums[0], then nums[n-1] is no longer adjacent to nums[0] (because nums[0] is not robbed). The problem reduces to finding the maximum money from nums[1] to nums[n-1] (excluding the first house).
#
# The final answer will be the maximum of the results from these two cases.
#
# Edge Case: If there's only one house (n=1), the circular constraint doesn't apply effectively, and you simply rob that house.

# Detailed Explanation of the Approach (House Robber II)
# Intuition: The circular constraint means we have to make a choice upfront: either nums[0] is part of the solution or nums[n-1] is part of the solution (but not both).
#
# Algorithm Steps:
#
# Handle small cases:
#
# If n == 0, return 0.
#
# If n == 1, return nums[0].
#
# Define a helper function (or reuse the rob function from the first problem) that calculates the maximum money for a linear array of houses. This function will be the same as the rob function implemented above.
#
# Calculate max1: Call the helper function on nums[0...n-2] (excluding the last house). This handles the case where nums[n-1] is not robbed.
#
# Calculate max2: Call the helper function on nums[1...n-1] (excluding the first house). This handles the case where nums[0] is not robbed.
#
# Return max(max1, max2).
#
# Complexity Analysis (House Robber II)
# Time Complexity: O(N). We call the linear rob function twice, each taking O(N) time.
#
# Space Complexity: O(N) (due to the slicing creating new arrays for the helper function, or O(1) if the helper is optimized). If the helper function uses O(1) space, then the total space will be O(1) too as slicing doesn't create full copies for trivial ranges in some Python versions, but generally it's O(N) for slices.

def rob_linear(nums_segment: list) -> int:
    """
    Helper function to solve the linear House Robber problem.
    This is the same as the 'rob' function defined previously.
    """
    n = len(nums_segment)
    if n == 0:
        return 0
    if n == 1:
        return nums_segment[0]

    # Use O(1) space optimization for the helper function
    prev2 = nums_segment[0]
    prev1 = max(nums_segment[0], nums_segment[1])

    for i in range(2, n):
        current_max = max(nums_segment[i] + prev2, prev1)
        prev2 = prev1
        prev1 = current_max

    return prev1


def rob_circular(nums: list) -> int:
    n = len(nums)

    if n == 0:
        return 0
    if n == 1:
        return nums[0]  # Only one house, rob it.

    # Case 1: Rob the first house (nums[0]), so cannot rob the last house (nums[n-1])
    # Solve for houses nums[0] to nums[n-2]
    max_val_excluding_last = rob_linear(nums[0:n - 1])

    # Case 2: Don't rob the first house (nums[0]), so the last house (nums[n-1]) is available
    # Solve for houses nums[1] to nums[n-1]
    max_val_excluding_first = rob_linear(nums[1:n])

    # The result is the maximum of these two cases
    return max(max_val_excluding_first, max_val_excluding_last)
