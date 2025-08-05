# Island Counting 🏝️
# Island Counting (or Number of Islands) is a classic problem involving counting connected components in a grid. It's a fundamental application of graph traversal.
#
# Problem Description
# Given an m x n 2D binary grid, which represents a map of '1's (land) and '0's (water), return the number of islands.
#
# An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.
#
# Example:
# Input:
#
# grid = [["1","1","0","0","0"],
#         ["1","1","0","0","0"],
#         ["0","0","1","0","0"],
#         ["0","0","0","1","1"]]
# Output: 3
#
# Explanation: There are three distinct islands.
#
# Approaches: DFS or BFS
# Again, both DFS and BFS are perfect for this. The core idea is to find a piece of land ('1'), increment the island count, and then "sink" or "visit" all connected land pieces belonging to that island to prevent counting them again.
#
# 1. Depth-First Search (DFS) for Island Counting 🌲
# Algorithm Steps:
#
# Initialize num_islands = 0.
#
# Iterate Through Grid: Use nested loops to visit every cell (r, c) in the grid.
#
# Find Unvisited Land: If grid[r][c] == '1':
#
# Increment num_islands.
#
# Call a DFS helper function, say dfs_sink(r, c), to explore and mark all connected land as visited.
#
# dfs_sink(row, col) Helper Function:
#
# Boundary Check & Water/Visited Check: If row or col are out of bounds, or if grid[row][col] == '0' (water) or already visited (e.g., changed to a different marker), then return.
#
# Mark as Visited: Change grid[row][col] to '0' (or some other marker like 'X') to "sink" this piece of land, preventing it from being counted again.
#
# Explore Neighbors: Recursively call dfs_sink for all four adjacent cells: (row+1, col), (row-1, col), (row, col+1), (row, col-1).
#
# Return num_islands.
#
# Complexity Analysis (DFS Island Counting)
# Time Complexity: O(M
# cdotN). Every cell is visited at most once by the main loop. If it's a land cell, the DFS will explore its connected component, marking all visited cells. Since each cell is marked (and thus processed) only once, the total time is proportional to the number of cells.
#
# Space Complexity: O(M
# cdotN) in the worst case, due to the recursion stack depth if the entire grid is one large island.

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        num_islands = 0

        def dfs_sink(r, c):
            # Base cases: out of bounds or current cell is water ('0') or already visited
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == '0':
                return

            grid[r][c] = '0'  # "Sink" the land cell (mark as visited)

            # Explore 4-directional neighbors
            dfs_sink(r + 1, c)
            dfs_sink(r - 1, c)
            dfs_sink(r, c + 1)
            dfs_sink(r, c - 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1': # Found an unvisited piece of land
                    num_islands += 1
                    dfs_sink(r, c) # Explore and sink the entire island

        return num_islands