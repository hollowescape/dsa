# Unique Paths
# The "Unique Paths" problem asks us to find the number of unique paths a robot can take to reach the bottom-right corner of a grid, starting from the top-left corner. The robot can only move either down or right at any point.
#
# Problem Description
# A robot is located at the top-left corner of an m x n grid. The robot can only move either down or right at any point in time. The robot is trying to reach the bottom-right corner of the grid. How many possible unique paths are there?
#
# Input:
#
# m: Number of rows in the grid.
#
# n: Number of columns in the grid.
#
# Output: The number of unique paths.
#
# Constraints:
#
# 1
# lem,n
# le100
#
# Analysis of the Problem (Unique Paths)
# This problem exhibits optimal substructure and overlapping subproblems, making dynamic programming an efficient solution.
#
# Let dp[i][j] be the number of unique paths to reach cell (i, j).
#
# Goal: Find dp[m-1][n-1] (if using 0-based indexing) or dp[m][n] (if using 1-based indexing for DP table size).
#
# Base Cases:
#
# dp[0][j] = 1 for all j: There's only one way to reach any cell in the first row (by moving right repeatedly).
#
# dp[i][0] = 1 for all i: There's only one way to reach any cell in the first column (by moving down repeatedly).
#
# Recurrence Relation: To reach cell (i, j), the robot must have come from either (i-1, j) (moving down) or (i, j-1) (moving right). Therefore, the number of unique paths to (i, j) is the sum of unique paths to these two cells.
# dp[i][j] = dp[i-1][j] + dp[i][j-1]

# ntuition: We create a 2D dp table matching the grid size. Each cell dp[i][j] will store the number of unique paths to reach that cell. We fill this table iteratively, starting from the base cases (first row and column), and then use the recurrence relation to compute subsequent cells.
#
# Algorithm Steps:
#
# Create a dp table of size m x n (or (m+1) x (n+1) if using 1-based indexing). Initialize all values to 0.
#
# Initialize Base Cases:
#
# Set dp[i][0] = 1 for all i from 0 to m-1. (All cells in the first column have 1 path to them).
#
# Set dp[0][j] = 1 for all j from 0 to n-1. (All cells in the first row have 1 path to them).
#
# Iterate i from 1 to m-1 (rows, excluding the first).
#
# Inside, iterate j from 1 to n-1 (columns, excluding the first).
#
# Apply the recurrence relation: dp[i][j] = dp[i-1][j] + dp[i][j-1].
#
# The result is dp[m-1][n-1].
#
# Complexity Analysis (Unique Paths)
# Time Complexity: O(m
# timesn). We iterate through each cell of the m x n DP table once.
#
# Space Complexity: O(m
# timesn) for the 2D dp table.

def uniquePaths(m: int, n: int) -> int:
    # dp[i][j] will store the number of unique paths to reach (i, j)
    # Using 1-based indexing for rows/columns in dp table for easier mapping to m, n
    dp = [[0] * n for _ in range(m)]

    # Initialize base cases:
    # All cells in the first row have only 1 way to reach them (by moving right)
    for j in range(n):
        dp[0][j] = 1

    # All cells in the first column have only 1 way to reach them (by moving down)
    for i in range(m):
        dp[i][0] = 1

    # Fill the DP table using the recurrence relation
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

    # The result is the number of paths to the bottom-right corner
    return dp[m - 1][n - 1]