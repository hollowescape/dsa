# Detailed Explanation of the Optimal Approach (DFS)
# The most efficient way to solve this is to use a single recursive function that calculates the height of a subtree and, as a side effect, updates a global (or passed by reference/list) variable storing the maximum diameter found.
#
# Let's define height(node): The height of a node is the number of edges in the longest path from that node to a leaf.
#
# Height of None node is -1.
#
# Height of a leaf node is 0.
#
# Algorithm Steps:
#
# Initialize a variable max_diameter = 0. This variable will store the overall maximum diameter found across all nodes.
#
# Define a recursive helper function, say dfs(node):
#
# Base Case: If node is None, return -1 (representing a height of -1 for an empty subtree).
#
# Recursive Calls:
#
# left_height = dfs(node.left) (recursively get height of left subtree)
#
# right_height = dfs(node.right) (recursively get height of right subtree)
#
# Update Diameter: At each node, the diameter passing through this node is (left_height + 1) + (right_height + 1). Wait, no. It's (height of left subtree + 1 for edge) + (height of right subtree + 1 for edge). If we use height as number of edges, it's left_height + right_height + 2. If height(node) returns number of nodes, it's left_height + right_height + 1.
#
# Let's refine height to be the number of edges from the node to its farthest leaf.
#
# height(None) = -1
#
# height(leaf) = 0
#
# height(node) = 1 + max(height(node.left), height(node.right))
#
# So, if left_h and right_h are the heights of the left and right subtrees:
#
# The path length through the current node is (left_h + 1) + (right_h + 1) which is left_h + right_h + 2. This represents the number of nodes in the path left_farthest_leaf -> node -> right_farthest_leaf.
#
# Crucially, this is left_h + right_h + 2 only if left_h and right_h are counted as nodes. If height is defined as edges, then it's left_h + right_h + 2. Let's stick with height as number of edges, and diameter as number of edges.
#
# Let's re-define height(node) as the length of the longest path from node to a leaf (number of edges).
#
# dfs(None) returns 0 (height of an empty tree/subtree is 0, no edges).
#
# dfs(leaf) returns 0.
#
# dfs(node):
#
# left_h = dfs(node.left)
#
# right_h = dfs(node.right)
#
# Current path through node: left_h + right_h. This is because left_h is edges from node.left to its farthest leaf, and right_h is edges from node.right to its farthest leaf. To get from one leaf to another through node, we add these two heights, plus the 2 edges connecting node to its children. So, it's left_h + right_h + 2. No, it's simpler: left_h gives edges below left child. right_h gives edges below right child. We are finding length of path between two leaves.
#
# The length of the path passing through the current node is (height of left subtree from current node's perspective) + (height of right subtree from current node's perspective). This is left_h + right_h.
#
# The correct approach is to have the dfs function return the HEIGHT (longest path from this node to a leaf), and update the diameter globally.

# Let's discuss the Diameter of a Binary Tree. This is a common tree problem that tests your understanding of recursion and pathfinding within trees.
#
# Diameter of Binary Tree
# The diameter of a binary tree is the length of the longest path between any two nodes in the tree. This path may or may not pass through the root. The length of a path between two nodes is represented by the number of edges between them.
#
#
# Problem Description
# Given the root of a binary tree, return the length of its diameter.
#
# Input:
#
# root: The root node of a binary tree.
#
# Output: The length of the diameter as an integer.
#
# Constraints:
#
# The number of nodes in the tree is in the range [1,10
# 4
#  ].
#
# −100
# le
# textNode.val
# le100
#
# Analysis of the Problem
# The key insight for this problem is that the longest path (diameter) can occur in one of three ways:
#
# Entirely within the left subtree of the current node.
#
# Entirely within the right subtree of the current node.
#
# Passing through the current node (root of the current subtree). In this case, the path would be longest_path_in_left_subtree + longest_path_in_right_subtree. Note that longest_path_in_subtree here refers to the height of the subtree, as paths pass through the current node to reach leaves.
#
# This problem exhibits optimal substructure and overlapping subproblems, suggesting a recursive (DFS) approach where we calculate the height of each subtree while also tracking the maximum diameter found so far.
#
# Detailed Explanation of the Optimal Approach (DFS)
# The most efficient way to solve this is to use a single recursive function that calculates the height of a subtree and, as a side effect, updates a global (or passed by reference/list) variable storing the maximum diameter found.
#
# Let's define height(node): The height of a node is the number of edges in the longest path from that node to a leaf.
#
# Height of None node is -1.
#
# Height of a leaf node is 0.
#
# Algorithm Steps:
#
# Initialize a variable max_diameter = 0. This variable will store the overall maximum diameter found across all nodes.
#
# Define a recursive helper function, say dfs(node):
#
# Base Case: If node is None, return -1 (representing a height of -1 for an empty subtree).
#
# Recursive Calls:
#
# left_height = dfs(node.left) (recursively get height of left subtree)
#
# right_height = dfs(node.right) (recursively get height of right subtree)
#
# Update Diameter: At each node, the diameter passing through this node is (left_height + 1) + (right_height + 1). Wait, no. It's (height of left subtree + 1 for edge) + (height of right subtree + 1 for edge). If we use height as number of edges, it's left_height + right_height + 2. If height(node) returns number of nodes, it's left_height + right_height + 1.
#
# Let's refine height to be the number of edges from the node to its farthest leaf.
#
# height(None) = -1
#
# height(leaf) = 0
#
# height(node) = 1 + max(height(node.left), height(node.right))
#
# So, if left_h and right_h are the heights of the left and right subtrees:
#
# The path length through the current node is (left_h + 1) + (right_h + 1) which is left_h + right_h + 2. This represents the number of nodes in the path left_farthest_leaf -> node -> right_farthest_leaf.
#
# Crucially, this is left_h + right_h + 2 only if left_h and right_h are counted as nodes. If height is defined as edges, then it's left_h + right_h + 2. Let's stick with height as number of edges, and diameter as number of edges.
#
# Let's re-define height(node) as the length of the longest path from node to a leaf (number of edges).
#
# dfs(None) returns 0 (height of an empty tree/subtree is 0, no edges).
#
# dfs(leaf) returns 0.
#
# dfs(node):
#
# left_h = dfs(node.left)
#
# right_h = dfs(node.right)
#
# Current path through node: left_h + right_h. This is because left_h is edges from node.left to its farthest leaf, and right_h is edges from node.right to its farthest leaf. To get from one leaf to another through node, we add these two heights, plus the 2 edges connecting node to its children. So, it's left_h + right_h + 2. No, it's simpler: left_h gives edges below left child. right_h gives edges below right child. We are finding length of path between two leaves.
#
# The length of the path passing through the current node is (height of left subtree from current node's perspective) + (height of right subtree from current node's perspective). This is left_h + right_h.
#
# The correct approach is to have the dfs function return the HEIGHT (longest path from this node to a leaf), and update the diameter globally.
#
# Python
#
# # `self.max_diameter` will store the global maximum diameter found
# self.max_diameter = 0
#
# def dfs(node):
#     if not node:
#         return 0 # Height of an empty subtree is 0 (no edges below it)
#
#     # Recursively calculate the height of left and right subtrees
#     left_h = dfs(node.left)
#     right_h = dfs(node.right)
#
#     # The diameter THROUGH the current 'node' is the sum of heights of its left and right subtrees.
#     # This is because 'left_h' is the number of edges from node.left to its farthest leaf,
#     # and 'right_h' is the number of edges from node.right to its farthest leaf.
#     # The path length is then (edges from node to left child + left_h) + (edges from node to right child + right_h)
#     # Which is (1 + left_h) + (1 + right_h) if height is number of edges.
#     # This simplifies to left_h + right_h + 2.
#     # Let's adjust height definition: height of a node is max edges from itself to a leaf.
#     # Height of None is -1.
#     # Height of leaf is 0.
#     # Then, current_path_through_node = (left_h + 1) + (right_h + 1)
#     # This is the standard way to define height for diameter.
#
#     # So, let's redefine height:
#     # height(node): number of edges in longest path from 'node' down to a leaf.
#     # height(None) = 0 (no edges)
#
#     # When we process 'node':
#     # left_subtree_max_depth = dfs(node.left)
#     # right_subtree_max_depth = dfs(node.right)
#
#     # Diameter passing through 'node' = left_subtree_max_depth + right_subtree_max_depth
#     # We add them because the path from one leaf to another goes UP to 'node' and then DOWN to the other leaf.
#     # So, it's the sum of edges from children to their deepest leaves.
#     self.max_diameter = max(self.max_diameter, left_h + right_h)
#
#     # Return the height of the current subtree rooted at 'node'
#     # Height is 1 (for the current edge) + max height of its children
#     return 1 + max(left_h, right_h)
#
# # Initial call
# dfs(root)
# return self.max_diameter
# Complexity Analysis
# Time Complexity: O(N), where N is the number of nodes in the binary tree. Each node is visited exactly once by the dfs function.
#
# Space Complexity: O(H), where H is the height of the tree. This is for the recursion stack. In the worst case (skewed tree), H can be N, so O(N). In the best case (balanced tree), H is O(
# logN)

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: TreeNode) -> int:
        # Initialize max_diameter to 0. This variable will store the global maximum diameter found.
        # We use 'self.max_diameter' to allow the recursive helper function to update it.
        self.max_diameter = 0

        # Helper function that calculates the height of the subtree rooted at 'node'
        # and updates the global max_diameter as a side effect.
        # The height is defined as the number of edges from 'node' to its farthest leaf.
        def dfs(node: TreeNode) -> int:
            # Base case: if the node is None, its height is 0 (no edges below it)
            if not node:
                return 0

            # Recursively calculate the height of the left and right subtrees
            left_height = dfs(node.left)
            right_height = dfs(node.right)

            # Calculate the diameter passing through the current 'node'.
            # This path goes from the deepest leaf in the left subtree, through 'node',
            # to the deepest leaf in the right subtree.
            # Its length is (height of left subtree) + (height of right subtree).
            # This is because left_height already counts edges from node.left to its leaf,
            # and right_height counts edges from node.right to its leaf.
            # The edges connecting 'node' to its children are implicitly included in this sum.
            # Example: A -> B, A -> C. height(B)=0, height(C)=0. Diameter through A = 0+0 = 0? No, that's not right.
            # The path length is #edges.
            # If height is #edges from node to deepest leaf:
            # For a leaf: height = 0.
            # For None: height = -1 (or base case handles this and returns 0). Let's use 0 for empty tree.
            # height of a node = 1 + max(height of left child, height of right child)
            # Diameter through node = (1 + left_height_child_branch) + (1 + right_height_child_branch) = left_height_child_branch + right_height_child_branch + 2

            # Let's adjust to the standard definition where height is max edges from THIS node to a leaf:
            # if not node: return 0
            # left_depth = dfs(node.left)
            # right_depth = dfs(node.right)
            # self.max_diameter = max(self.max_diameter, left_depth + right_depth)
            # return 1 + max(left_depth, right_depth)

            # This is the most common and correct implementation:
            # height_of_current_branch = 1 + max(left_height, right_height)
            # The diameter *passing through* the current node:
            # Is simply the sum of the longest path from the left child + longest path from the right child.
            # Since `left_height` and `right_height` already count edges from the *child* down,
            # we need to add 2 edges to connect them via the current `node`.
            # One edge from `node` to `node.left`, and one from `node` to `node.right`.

            # Example:
            #    A
            #   / \
            #  B   C
            # height(B) = 0, height(C) = 0 (since they are leaves)
            # diameter through A = (0 + 1) + (0 + 1) = 2. This is correct.
            # So, `left_height` and `right_height` here should be considered depths *from the child*.

            # The definition of `dfs` returning "height of subtree rooted at `node`" (edges from node to farthest leaf)
            # is: 1 + max(left_height, right_height)
            # And `left_height` and `right_height` are results of `dfs` on children.

            # Current maximum path through 'node' (in terms of edges between leaves):
            # It's (edges from node to left child's deepest leaf) + (edges from node to right child's deepest leaf)
            # which is (1 + left_height) + (1 + right_height) if left_height/right_height are based on children depths
            # This implies the 'max_diameter' should capture `(left_height + right_height + 2)` as the path.
            # But the constraint is `N >= 1`.
            # Let's use the most standard definition:
            # `dfs(None)` returns 0.
            # `dfs(node)` returns the longest path FROM `node` TO a leaf (number of edges).

            # The current diameter if it passes through 'node'
            # is the path from the farthest leaf in the left subtree, through 'node',
            # to the farthest leaf in the right subtree.
            # Its length (number of edges) is `left_height + right_height`.
            # This is the crucial part: if `left_height` is the path length from `node.left` to its farthest leaf
            # and `right_height` is from `node.right` to its farthest leaf,
            # then the path length through `node` is `(left_height + 1) + (right_height + 1)`.
            # The '+1' accounts for the edge connecting `node` to its child.

            # Let's adjust to common convention:
            # `dfs` returns the height of the subtree (number of nodes from root to farthest leaf).
            # `dfs(None)` returns 0.
            # `dfs(leaf)` returns 1.
            # `dfs(node)` returns 1 + max(dfs(node.left), dfs(node.right)).
            # In this case, diameter through node = dfs(node.left) + dfs(node.right) - 1 (to subtract the current node counted twice).
            # No, that's still complicated.

            # Revert to simpler, more accepted definition:
            # `dfs(node)` returns the max depth of `node` (edges FROM `node` TO deepest leaf).
            # `dfs(None)` returns `0`.

            # The diameter through `node` would be `left_height + right_height`.
            # This is correct if `left_height` is the count of edges from `node`'s left child to its deepest leaf,
            # and same for `right_height`.

            # This standard approach defines `dfs` as returning height (edges from node down)
            # And `max_diameter` is updated.

            # The longest path through 'node' means path from a leaf in left subtree to a leaf in right subtree,
            # passing through 'node'. Its length is (height of left subtree + height of right subtree).
            # `left_height` here is effectively depth of leftmost branch.
            # `right_height` here is effectively depth of rightmost branch.
            # The calculation `left_height + right_height` means the number of edges from the farthest leaf on the left,
            # up to the current node, then down to the farthest leaf on the right.
            self.max_diameter = max(self.max_diameter, left_height + right_height)

            # The value returned by `dfs` is the height of the current subtree.
            # This height is 1 (for the edge connecting node to its child) + the maximum height of its children.
            return 1 + max(left_height, right_height)

        # Start the DFS from the root. The return value of dfs(root) is its height,
        # but we care about the globally updated self.max_diameter.
        dfs(root)
        return self.max_diameter

