# Minimum Depth of Binary Tree
# The minimum depth of a binary tree is the number of nodes along the shortest path from the root node down to the nearest leaf node.
#
# Problem Description
# Given the root of a binary tree, return its minimum depth.
#
# The minimum depth is the number of nodes along the shortest path from the root node down to the nearest leaf node.
#
# Input:
#
# root: The root node of a binary tree.
#
# Output: The minimum depth as an integer.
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

# BFS (Iterative) Approach:
# This is generally the preferred approach for minimum depth. Why? Because BFS explores level by level. The first time we encounter a leaf node, we know its depth is the minimum depth, and we can stop immediately. DFS might explore a very deep branch before finding a shallow leaf.
#
# Initialize depth to 0.
#
# Use a queue to store (node, current_depth) tuples.
#
# The moment a dequeued node is a leaf, return its current_depth.
#
# Detailed Explanation of the Optimal Approaches (Minimum Depth)
# A. BFS (Iterative) - Preferred for Minimum Depth
# Algorithm Steps:
#
# Handle Empty Tree: If root is None, return 0.
#
# Initialize:
#
# queue = collections.deque([(root, 1)]) (store node and its depth)
#
# Level-by-Level Traversal:
#
# While queue is not empty:
#
# node, current_depth = queue.popleft()
#
# Check for Leaf: If node.left is None AND node.right is None (it's a leaf), then we've found the shortest path to a leaf. Return current_depth.
#
# Enqueue Children:
#
# If node.left exists, queue.append((node.left, current_depth + 1))

#
# If node.right exists, queue.append((node.right, current_depth + 1))

# BFS (Iterative): O(N) in the worst case (if the shallowest leaf is very deep or there are no leaves until the deepest level). However, it often performs better on average by stopping early.
# BFS (Iterative): O(W), where W is the maximum width of the tree.

import collections


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# --- BFS (Iterative) Approach - Preferred for Min Depth ---
def minDepth_bfs(root: TreeNode) -> int:
    if not root:
        return 0

    # Queue stores tuples of (node, current_depth)
    queue = collections.deque([(root, 1)])

    while queue:
        node, current_depth = queue.popleft()

        # If this is a leaf node, we found the shortest path
        if not node.left and not node.right:
            return current_depth

        # Enqueue children for the next level
        if node.left:
            queue.append((node.left, current_depth + 1))
        if node.right:
            queue.append((node.right, current_depth + 1))

    return 0  # Should not be reached for non-empty tree, but for safety


# --- DFS (Recursive) Approach ---
def minDepth_dfs(root: TreeNode) -> int:
    if not root:
        return 0

    # If it's a leaf node, depth is 1
    if not root.left and not root.right:
        return 1

    # If only right child exists, path must go through right
    if not root.left:
        return 1 + minDepth_dfs(root.right)

    # If only left child exists, path must go through left
    if not root.right:
        return 1 + minDepth_dfs(root.left)

    # If both children exist, take the minimum of their sub-depths
    return 1 + min(minDepth_dfs(root.left), minDepth_dfs(root.right))