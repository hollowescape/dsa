#  Spiral Matrix Traversal

# Spiral Matrix Traversal 🌀
# Given an m x n matrix, return all elements of the matrix in spiral order.
#
# Problem Description
# You are given a matrix (a 2D array). Your task is to extract all its elements by traversing it in a spiral pattern, starting from the top-left corner, moving right, then down, then left, then up, and repeating this inward.
#
# Example:
# Input:
#
# matrix = [[1, 2, 3],
#           [4, 5, 6],
#           [7, 8, 9]]
# Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]
#
# Approach: Boundary Pointers
# The most common and efficient way to solve this is by using four pointers to define the current boundaries of the spiral traversal. These pointers shrink the boundaries inward as elements are visited.
#
# Algorithm Steps:
#
# Initialize Pointers:
#
# top = 0 (row index of the top boundary)
#
# bottom = m - 1 (row index of the bottom boundary)
#
# left = 0 (column index of the left boundary)
#
# right = n - 1 (column index of the right boundary)
#
# result = [] (list to store the spiral order)
#
# Loop Until Boundaries Cross: Continue as long as top <= bottom AND left <= right.
#
# Traverse Right:
#
# Iterate col from left to right. Add matrix[top][col] to result.
#
# Increment top (top++) to move the top boundary down.
#
# If top > bottom or left > right, break (handles cases where remaining elements are already processed).
#
# Traverse Down:
#
# Iterate row from top to bottom. Add matrix[row][right] to result.
#
# Decrement right (right--) to move the right boundary left.
#
# If top > bottom or left > right, break.
#
# Traverse Left: (Only if top <= bottom to prevent duplicating rows in odd-sized matrices)
#
# Iterate col from right down to left. Add matrix[bottom][col] to result.
#
# Decrement bottom (bottom--) to move the bottom boundary up.
#
# If top > bottom or left > right, break.
#
# Traverse Up: (Only if left <= right to prevent duplicating columns in odd-sized matrices)
#
# Iterate row from bottom down to top. Add matrix[row][left] to result.
#
# Increment left (left++) to move the left boundary right.
#
# If top > bottom or left > right, break.
#
# Return result.
#
# Complexity Analysis (Spiral Matrix Traversal)
# Time Complexity: O(M
# cdotN), where M is the number of rows and N is the number of columns. Each element in the matrix is visited exactly once.
#
# Space Complexity: O(1) (excluding the space required for the output list result). The result list itself will store M
# cdotN elements.

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        if not matrix or not matrix[0]:
            return []

        m, n = len(matrix), len(matrix[0])
        result = []

        top, bottom = 0, m - 1
        left, right = 0, n - 1

        while top <= bottom and left <= right:
            # Traverse Right (from left to right along top row)
            for col in range(left, right + 1):
                result.append(matrix[top][col])
            top += 1

            # Traverse Down (from top to bottom along rightmost column)
            if top <= bottom:  # Check if top hasn't crossed bottom
                for row in range(top, bottom + 1):
                    result.append(matrix[row][right])
                right -= 1

            # Traverse Left (from right to left along bottom row)
            if top <= bottom and left <= right:  # Check if boundaries haven't crossed
                for col in range(right, left - 1, -1):
                    result.append(matrix[bottom][col])
                bottom -= 1

            # Traverse Up (from bottom to top along leftmost column)
            if top <= bottom and left <= right:  # Check if boundaries haven't crossed
                for row in range(bottom, top - 1, -1):
                    result.append(matrix[row][left])
                left += 1

        return result