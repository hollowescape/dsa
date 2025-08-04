# Maximum Depth of Binary Tree
# The maximum depth of a binary tree is the number of nodes along the longest path from the root node down to the farthest leaf node.
#
# Problem Description
# Given the root of a binary tree, return its maximum depth.
#
# A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.
#
# Input:
#
# root: The root node of a binary tree.
#
# Output: The maximum depth as an integer.
#
# Constraints:
#
# The number of nodes in the tree is in the range [0,10
# 4
#  ].
#
# −100
# le
# textNode.val
# le100

# Analysis of the Problem (Maximum Depth)
# This problem exhibits optimal substructure: the maximum depth of a tree is 1 (for the root) plus the maximum depth of its left or right subtree. This makes recursion (DFS) a very natural fit. It can also be solved iteratively using BFS.
#
# DFS (Recursive) Approach:
# Base Case: If the root is None (empty tree), its depth is 0.
#
# Recursive Step: The maximum depth of the current node is 1 (for the node itself) plus the maximum of the maximum depths of its left and right subtrees.
#
# max_depth(node) = 1 + max(max_depth(node.left), max_depth(node.right))
#
# BFS (Iterative) Approach:
# This approach finds the depth level by level.
#
# Initialize depth to 0.
#
# Use a queue to store nodes. In each level, process all nodes, then increment depth.
#
# When the queue becomes empty, the last incremented depth is the maximum depth.
#
# Detailed Explanation of the Optimal Approaches (Maximum Depth)
# A. DFS (Recursive)
# This is generally the most intuitive and concise way to solve maximum depth.
#
# Algorithm Steps:
#
# Base Case: If root is None, return 0.
#
# Recursive Calls:
#
# left_depth = maxDepth(root.left)
#
# right_depth = maxDepth(root.right)
#
# Combine Results: Return 1 + max(left_depth, right_depth).
#
# B. BFS (Iterative)
# This approach simulates level-order traversal and explicitly counts levels.
#
# Algorithm Steps:
#
# Handle Empty Tree: If root is None, return 0.
#
# Initialize:
#
# queue = collections.deque([root])
#
# depth = 0
#
# Level-by-Level Traversal:
#
# While queue is not empty:
#
# Increment depth.
#
# level_size = len(queue)
#
# For _ in range(level_size):
#
# node = queue.popleft()
#
# If node.left exists, queue.append(node.left)
#
# If node.right exists, queue.append(node.right)
#
# Return: depth
#
# Complexity Analysis (Maximum Depth)
# Time Complexity (Both DFS and BFS): O(N), where N is the number of nodes in the tree. Both algorithms visit each node exactly once.
#
# Space Complexity:
#
# DFS (Recursive): O(H), where H is the height of the tree. This is for the recursion stack. In the worst case (skewed tree), H can be N, so O(N).
#
# BFS (Iterative): O(W), where W is the maximum width of the tree. This is for the queue. In the worst case (complete binary tree), W can be N/2, so O(N).

import collections


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# --- DFS (Recursive) Approach ---
def maxDepth_dfs(root: TreeNode) -> int:
    if not root:
        return 0

    left_depth = maxDepth_dfs(root.left)
    right_depth = maxDepth_dfs(root.right)

    return 1 + max(left_depth, right_depth)


# --- BFS (Iterative) Approach ---
def maxDepth_bfs(root: TreeNode) -> int:
    if not root:
        return 0

    queue = collections.deque([root])
    depth = 0

    while queue:
        depth += 1  # Increment depth for each new level
        level_size = len(queue)  # Number of nodes at current level

        for _ in range(level_size):
            node = queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    return depth