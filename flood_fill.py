# Flood Fill 🎨
# Flood Fill is an algorithm that fills a connected region in a multi-dimensional array (like an image) with a new color, starting from a given seed point. It's often used in image editing software.
#
# Problem Description
# Given an m x n integer image representing a grayscale image, a starting pixel (sr, sc), and a newColor, "flood fill" the image.
#
# To perform a flood fill, consider the starting pixel, plus any pixels connected 4-directionally to the starting pixel of the same color as the starting pixel, plus any pixels connected 4-directionally to those pixels (also with the same color), and so on. Replace the color of all such pixels with newColor.
#
# Example:
# Input:
#
# image = [[1,1,1],
#          [1,1,0],
#          [1,0,1]]
# sr = 1, sc = 1, newColor = 2
# Output:
#
# image = [[2,2,2],
#          [2,2,0],
#          [2,0,1]]
# Explanation: From (1,1) (value 1), all adjacent 1s are changed to 2. The 0s and the 1 at (2,2) remain unchanged because they were not part of the connected component of the original color.
#
# Approaches: DFS or BFS
# Both DFS and BFS are suitable for Flood Fill because they systematically explore all connected components.
#
# 1. Depth-First Search (DFS) for Flood Fill 🌲
# DFS explores as far as possible along each branch before backtracking.
#
# Algorithm Steps:
#
# Get originalColor: Store the color of the starting pixel image[sr][sc].
#
# Handle Base Case: If originalColor is already equal to newColor, there's nothing to do, so return the image as is. This prevents infinite loops if originalColor is part of a larger component that includes newColor.
#
# DFS Helper Function: Define dfs(row, col):
#
# Boundary Check: If row or col are out of bounds, or if image[row][col] is not equal to originalColor, then return (stop exploring this path).
#
# Change Color: Set image[row][col] = newColor.
#
# Explore Neighbors: Recursively call dfs for all four adjacent cells: (row+1, col), (row-1, col), (row, col+1), (row, col-1).
#
# Initial Call: Call dfs(sr, sc).
#
# Return image.
#
# Complexity Analysis (DFS Flood Fill)
# Time Complexity: O(M
# cdotN), where M is the number of rows and N is the number of columns. In the worst case, every pixel in the image might be visited and processed.
#
# Space Complexity: O(M
# cdotN) in the worst case. This is due to the recursion stack depth, which could be as large as the total number of pixels if the entire image is a single connected component.
#
# Code Example (Python - DFS)

class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, newColor: int) -> list[list[int]]:
        rows, cols = len(image), len(image[0])
        original_color = image[sr][sc]

        # If the new color is the same as the original, no changes needed, avoid infinite recursion
        if original_color == newColor:
            return image

        def dfs(r, c):
            # Base cases: out of bounds or color doesn't match original_color
            if r < 0 or r >= rows or c < 0 or c >= cols or image[r][c] != original_color:
                return

            image[r][c] = newColor  # Change color of current pixel

            # Recursively call for 4-directional neighbors
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        dfs(sr, sc)
        return image