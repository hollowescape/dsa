# To count good nodes in a binary tree, you perform a Depth-First Search (DFS), passing the maximum value encountered along the path from the root down to the current node. A node is "good" if its value is greater than or equal to this maximum value.
#
# Count Good Nodes in Binary Tree 🌳
# A node X in a binary tree is considered a "good node" if, on the path from the root to X, there are no nodes with a value greater than X.val.
#
# Problem Description
# Given the root of a binary tree, return the number of good nodes in the tree.
#
# Input:
#
# root: The root node of a binary tree.
#
# Output: The count of good nodes as an integer.
#
# Constraints:
#
# The number of nodes in the tree is in the range [1,10
# 5
#  ].
#
# 1
# le
# textNode.val
# le10
# 4
#
#
# Analysis of the Problem
# The core idea is that to determine if a node is "good," we need to know the maximum value encountered on the path from the root to that node. This naturally leads to a recursive traversal where we maintain this max_val_so_far as we go deeper into the tree.
#
# This problem is a classic application of Depth-First Search (DFS), specifically a pre-order traversal pattern, where decisions are made at a node before visiting its children.
#
# Detailed Explanation of the Optimal Approach (DFS)
# The optimal approach uses a recursive DFS function that takes two arguments: the current node and the max_val_so_far from the root to the node's parent.
#
# Algorithm Steps:
#
# Initialize a counter, say good_nodes_count = 0. This will be a global variable or passed by reference if not using a class.
#
# Define a recursive helper function, dfs(node, max_val_so_far):
#
# Base Case: If node is None, there's nothing to process, so simply return.
#
# Check Good Node Condition: If node.val >= max_val_so_far:
#
# Increment good_nodes_count.
#
# Update max_val_so_far for children: The new max_val_so_far for the children will be max(max_val_so_far, node.val).
#
# Recursive Calls:
#
# Call dfs(node.left, new_max_val_so_far).
#
# Call dfs(node.right, new_max_val_so_far).
#
# Initial Call: Start the DFS by calling dfs(root, root.val) (or float('-inf') if root.val could be smaller than actual path max, but given constraints Node.val >= 1, root.val is a safe initial max). If root is not None, the root itself is always a good node. A more robust initial call would be dfs(root, float('-inf')) to correctly handle the root, as it is always a good node by definition (there's no node above it with a greater value).
#
# If root is None, return 0.
#
# Complexity Analysis
# Time Complexity: O(N), where N is the number of nodes in the binary tree. Each node is visited exactly once.
#
# Space Complexity: O(H), where H is the height of the tree. This is for the recursion stack. In the worst case (a skewed tree), H can be N, so O(N). In the best case (a perfectly balanced tree), H is O(
# logN).

# Definition for a binary tree node.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0

        # Initialize a counter for good nodes
        self.count = 0

        # Helper DFS function
        # max_val_so_far tracks the maximum value encountered on the path from root to current node's parent
        def dfs(node: TreeNode, max_val_so_far: int):
            # Base case: if node is None, stop recursion
            if not node:
                return

            # Check if the current node is a "good node"
            if node.val >= max_val_so_far:
                self.count += 1

            # Update the max_val_so_far for the children
            # It's the maximum of the current max_val_so_far and the current node's value
            new_max_val_for_children = max(max_val_so_far, node.val)

            # Recursively call for left and right children
            dfs(node.left, new_max_val_for_children)
            dfs(node.right, new_max_val_for_children)

        # Start the DFS from the root.
        # The initial max_val_so_far should be negative infinity to ensure the root itself is always counted.
        # (Given Node.val >= 1, root.val would also work as initial max_val_so_far,
        # but -inf is more general for any integer value range).
        dfs(root, float('-inf'))

        return self.count