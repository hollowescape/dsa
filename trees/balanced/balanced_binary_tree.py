# Understanding a Balanced Binary Tree
# A binary tree is considered balanced if, for every node in the tree:
#
# The difference between the height of its left subtree and the height of its right subtree is no more than 1.
#
# Both its left subtree and its right subtree are also balanced.
#
# This definition is recursive. An empty tree is considered balanced. A single-node tree is also balanced.
#
# Analysis of the Problem
# The problem requires checking a property at every node in the tree. This naturally suggests a recursive (Depth-First Search - DFS) approach. When performing a DFS, we can calculate the height of each subtree. As we return heights up the recursion stack, we can simultaneously check the balance condition at each node.
#
# Key Insight: Instead of a separate function to calculate height and then another pass to check balance, we can combine these. A single recursive function can return the height of the current subtree and indicate whether it's balanced. If a subtree is found to be unbalanced, we can propagate this information up to immediately stop further calculations.
#
# Detailed Explanation of the Optimal Approach (DFS with Height and Balance Check)
# The most efficient solution involves a single recursive function that attempts to calculate the height of a subtree. If, at any point during this calculation, an imbalance is detected within that subtree, it returns a special value (e.g., -1) to signal that the tree is unbalanced. Otherwise, it returns the actual height.
#
# Algorithm Steps:
#
# Define a recursive helper function check_balance_and_height(node):
#
# Base Case: If node is None, it's a balanced subtree with a height of 0. Return 0.
#
# Recursive Calls:
#
# left_height = check_balance_and_height(node.left)
#
# right_height = check_balance_and_height(node.right)
#
# Propagate Imbalance:
#
# If left_height == -1 or right_height == -1: This means a subtree (left or right) is already unbalanced. Propagate this failure by returning -1.
#
# Check Balance at Current Node:
#
# If abs(left_height - right_height) > 1: The current node makes the tree unbalanced. Return -1.
#
# Return Height:
#
# If all checks pass, the subtree rooted at node is balanced. Return 1 + max(left_height, right_height) (1 for the current node itself, plus the maximum height of its children).
#
# Main Function isBalanced(root):
#
# Call check_balance_and_height(root).
#
# If the returned value is -1, the tree is unbalanced. Return False.
#
# Otherwise, the tree is balanced. Return True.
#
# Complexity Analysis
# Time Complexity: O(N), where N is the number of nodes in the binary tree. Each node is visited exactly once. This is because we calculate the height and check balance in a single pass.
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
    def isBalanced(self, root: TreeNode) -> bool:
        # Helper function that returns the height of the subtree if it's balanced,
        # otherwise returns -1 if it's unbalanced.
        def check_balance_and_height(node: TreeNode) -> int:
            # Base case: An empty tree is balanced and has a height of 0.
            if not node:
                return 0

            # Recursively get the height (and balance status) of the left subtree
            left_height = check_balance_and_height(node.left)
            # If the left subtree is unbalanced, propagate -1 immediately
            if left_height == -1:
                return -1

            # Recursively get the height (and balance status) of the right subtree
            right_height = check_balance_and_height(node.right)
            # If the right subtree is unbalanced, propagate -1 immediately
            if right_height == -1:
                return -1

            # Check if the current node's subtrees are balanced (height difference <= 1)
            if abs(left_height - right_height) > 1:
                return -1 # Current subtree is unbalanced

            # If balanced, return the height of the current subtree
            # Height is 1 (for the current node) + the maximum height of its children
            return 1 + max(left_height, right_height)

        # The main function calls the helper and interprets its result.
        return check_balance_and_height(root) != -1