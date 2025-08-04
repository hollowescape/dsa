# Minimum Path Sum in a Triangle
# This problem asks us to find the minimum path sum from the top to the bottom of a triangle, where each step can only move to an adjacent number in the row below.
#
# Problem Description
# Given a triangle, find the minimum path sum from top to bottom. For each step, you may move to an adjacent number in the row below.
#
# Input:
#
# triangle: A list of lists of integers representing the triangle. triangle[i][j] is the value at row i, index j.
#
# Output: The minimum path sum.
#
# Constraints:
#
# 1
# le
# texttriangle.length
# le200
#
# triangle[i].length == i + 1
#
# −10
# 4
#
# le
# texttriangle[i][j]
# le10
# 4

def min_path_sum_optimized_space(grid: list[list[int]]) -> int:
    m = len(grid)
    n = len(grid[0])

    # dp array stores the minimum path sums for the current row
    # initialized with the first row's cumulative sums
    dp = [0] * n
    dp[0] = grid[0][0]
    for j in range(1, n):
        dp[j] = grid[0][j] + dp[j - 1]

    # Iterate through the rest of the rows
    for i in range(1, m):
        # Update the first element of the current row (from above)
        dp[0] = grid[i][0] + dp[0]
        # Update the rest of the elements in the current row
        for j in range(1, n):
            dp[j] = grid[i][j] + min(dp[j], dp[j - 1])  # dp[j] is from above, dp[j-1] is from left

    return dp[n - 1]
