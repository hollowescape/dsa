# Grid Problems: Minimum/Maximum Path Sum
# These problems involve finding a path from a starting point to an ending point in a grid, such that the sum of values along the path is minimized or maximized. The movement is usually restricted (e.g., only down or right).
#
# Problem Description (Minimum Path Sum)
# Given an m x n grid filled with non-negative numbers, find a path from the top-left corner to the bottom-right corner which minimizes the sum of all numbers along its path. You can only move either down or right at any point in time.
#
# Input:
#
# grid: A 2D list of integers.
#
# Output: The minimum path sum.
#
# Constraints:
#
# m == grid.length
#
# n == grid[i].length
#
# 1
# lem,n
# le200
#
# 0
# le
# textgrid[i][j]
# le100
#
# Analysis of the Problem (Min/Max Path Sum)
# Again, this is a prime candidate for dynamic programming due to optimal substructure and overlapping subproblems.
#
# Let dp[i][j] be the minimum (or maximum) path sum to reach cell (i, j).
#
# Goal: Find dp[m-1][n-1].
#
# Base Case:
#
# dp[0][0] = grid[0][0] (The sum to reach the starting cell is just its own value).
#
# Recurrence Relation: To reach cell (i, j), the robot can come from (i-1, j) (moving down) or (i, j-1) (moving right).
#
# For Minimum Path Sum: The minimum sum to reach (i, j) is the current cell's value plus the minimum sum to reach either (i-1, j) or (i, j-1).
# dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])
#
# For Maximum Path Sum: The maximum sum to reach (i, j) is the current cell's value plus the maximum sum to reach either (i-1, j) or (i, j-1).
# dp[i][j] = grid[i][j] + max(dp[i-1][j], dp[i][j-1])
#
# Edge Cases (First Row/Column):
#
# For cells in the first row (i=0, j>0): They can only be reached from the left.
# dp[0][j] = grid[0][j] + dp[0][j-1]
#
# For cells in the first column (i>0, j=0): They can only be reached from above.
# dp[i][0] = grid[i][0] + dp[i-1][0]

# Detailed Explanation of the Optimal Approach (Min/Max Path Sum - Tabulation)
# Intuition: We use a 2D dp table of the same dimensions as the grid. Each cell dp[i][j] will store the minimum/maximum path sum to reach (i, j) from (0, 0). We fill this table iteratively.
#
# Algorithm Steps:
#
# Get dimensions: m = len(grid), n = len(grid[0]).
#
# Create a dp table of size m x n.
#
# Initialize Base Case: dp[0][0] = grid[0][0].
#
# Fill First Row: For j from 1 to n-1: dp[0][j] = grid[0][j] + dp[0][j-1].
#
# Fill First Column: For i from 1 to m-1: dp[i][0] = grid[i][0] + dp[i-1][0].
#
# Iterate i from 1 to m-1.
#
# Inside, iterate j from 1 to n-1.
#
# Apply the recurrence relation:
#
# For Minimum Path Sum: dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])
#
# For Maximum Path Sum: dp[i][j] = grid[i][j] + max(dp[i-1][j], dp[i][j-1])
#
# The result is dp[m-1][n-1].
#
# Optimization: The grid itself can often be used as the dp table, modifying it in-place to save space if the original grid values are not needed for anything else. This changes the space complexity from O(m
# timesn) to O(1) (if input modification is allowed).
#
# Complexity Analysis (Min/Max Path Sum)
# Time Complexity: O(m
# timesn). We visit each cell in the grid once.
#
# Space Complexity: O(m
# timesn) for the dp table, or O(1) if modifying the input grid in-place.

def minPathSum(grid: list[list[int]]) -> int:
    m = len(grid)
    n = len(grid[0])

    # Option 1: Create a separate DP table (O(m*n) space)
    # dp = [[0] * n for _ in range(m)]

    # Option 2: Modify the input grid in-place (O(1) auxiliary space)
    # We will use the grid itself as our DP table.

    # Initialize first row (only move right possible)
    for j in range(1, n):
        grid[0][j] += grid[0][j - 1]

    # Initialize first column (only move down possible)
    for i in range(1, m):
        grid[i][0] += grid[i - 1][0]

    # Fill the rest of the grid
    for i in range(1, m):
        for j in range(1, n):
            # To reach (i,j), robot must come from (i-1,j) or (i,j-1)
            # Take the minimum path sum from the two possible previous cells
            grid[i][j] += min(grid[i - 1][j], grid[i][j - 1])

    # The minimum path sum will be at the bottom-right corner
    return grid[m - 1][n - 1]


def maxPathSum(grid: list[list[int]]) -> int:
    m = len(grid)
    n = len(grid[0])

    # Modify the input grid in-place

    # Initialize first row (only move right possible)
    for j in range(1, n):
        grid[0][j] += grid[0][j - 1]

    # Initialize first column (only move down possible)
    for i in range(1, m):
        grid[i][0] += grid[i - 1][0]

    # Fill the rest of the grid
    for i in range(1, m):
        for j in range(1, n):
            # Take the MAXIMUM path sum from the two possible previous cells
            grid[i][j] += max(grid[i - 1][j], grid[i][j - 1])

    # The maximum path sum will be at the bottom-right corner
    return grid[m - 1][n - 1]
