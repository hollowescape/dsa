# A. Three-Phase Traversal (Iterative for Boundaries, Recursive for Leaves)
# Logic:
#
# Result List: Initialize an empty list result.
#
# Handle Empty Tree: If root is None, return result.
#
# Add Root: If root is not a leaf, add root.val to result. If root is a leaf, it will be added during the leaf traversal, so we might skip adding it here to avoid duplication if it's the only node. However, it's simpler to always add root first and handle checks later. A common strategy is: add root, then collect left boundary (excluding root if it's a leaf), then collect leaves, then collect right boundary (excluding root if it's a leaf).
#
# Simpler Root Handling: Add root.val to result. If root is a leaf, this is the only node added.
#
# Left Boundary Traversal:
#
# Start from curr = root.left.
#
# While curr is not None:
#
# If curr is NOT a leaf, add curr.val to result.
#
# If curr.left exists, move curr = curr.left.
#
# Else (if curr.left is None but curr.right exists), move curr = curr.right.
#
# Else (if curr is a leaf or no children to continue left boundary), break.
#
# Leaf Traversal (In-order DFS):
#
# Create a helper function add_leaves(node):
#
# If node is None, return.
#
# If node is a leaf, add node.val to result.
#
# Recursively call add_leaves(node.left).
#
# Recursively call add_leaves(node.right).
#
# Call add_leaves(root). This will add all leaves from left to right.
#
# Right Boundary Traversal:
#
# Start from curr = root.right.
#
# Create a temporary list right_boundary_nodes.
#
# While curr is not None:
#
# If curr is NOT a leaf, add curr.val to right_boundary_nodes.
#
# If curr.right exists, move curr = curr.right.
#
# Else (if curr.right is None but curr.left exists), move curr = curr.left.
#
# Else (if curr is a leaf or no children to continue right boundary), break.
#
# Append right_boundary_nodes in reverse order to result.
#
# Edge Cases to Consider:
#
# Single Node Tree: Root is a leaf. Only root.val should be in the result.
#
# Skewed Trees:
#
# Left-skewed: 1 -> 2 -> 3 -> 4. Left boundary is [1, 2, 3], leaf is [4], right boundary is empty. Result: [1, 2, 3, 4].
#
# Right-skewed: 1 -> 2 -> 3 -> 4. Left boundary is [1], leaf is [4], right boundary is [3, 2] (reversed). Result: [1, 4, 3, 2]. This means the common definitions for left/right boundary (only taking left/right children) need careful thought.
#
# Refined Left/Right Boundary Definition:
# To simplify, the left boundary consists of nodes visited by always going left. If there's no left child, go right once to continue the path, then try left again. Similar for the right. However, the most standard interview implementation is simpler: Left boundary follows left children as long as possible. If a node has no left child but has a right child, the boundary continues through the right child.
#
# A more robust way to define boundary nodes (excluding leaves and root, which are handled separately):
#
# Left Boundary: Iterate from root.left. If a node curr is not a leaf, add curr.val. Then, move curr = curr.left if it exists, else curr = curr.right. Stop if curr becomes None.
#
# Right Boundary: Iterate from root.right. If a node curr is not a leaf, add curr.val to a temporary list. Then, move curr = curr.right if it exists, else curr = curr.left. Stop if curr becomes None. Reverse the temporary list.
#
# This definition works better and is commonly used.
#
# Detailed Explanation of the Optimal Approach
# We'll use the three-phase approach with helper functions to keep the code clean.
#
# Algorithm Steps:
#
# Define a helper is_leaf(node): Returns True if node.left is None and node.right is None.
#
# Main boundaryTraversal(root) function:
#
# If root is None, return [].
#
# Initialize result = [].
#
# If root is not a leaf, result.append(root.val). (The root is always part of the boundary, unless it's the only node and also a leaf, then it's handled by leaf traversal). If it's a single-node tree, it's both a root and a leaf, and this correctly adds it.
#
# Collect Left Boundary:
#
# curr = root.left
#
# While curr is not None:
#
# If not is_leaf(curr): result.append(curr.val)
#
# If curr.left exists: curr = curr.left
#
# Else: curr = curr.right
#
# Collect Leaves (using DFS):
#
# Define an inner helper add_leaves(node):
#
# If node is None, return.
#
# If is_leaf(node): result.append(node.val)
#
# add_leaves(node.left)
#
# add_leaves(node.right)
#
# Call add_leaves(root). (This will add all leaves, including potentially the root if it's the only node, or the leftmost/rightmost leaves).
#
# Collect Right Boundary (in reverse):
#
# curr = root.right
#
# temp_right_boundary = []
#
# While curr is not None:
#
# If not is_leaf(curr): temp_right_boundary.append(curr.val)
#
# If curr.right exists: curr = curr.right
#
# Else: curr = curr.left
#
# result.extend(temp_right_boundary[::-1]) (append in reverse order).
#
# Final Duplication Check (Important): The logic above needs a final check to prevent duplicates:
#
# If root is the only node, result will contain [root.val] from the initial add, and [root.val] again from add_leaves. We must avoid this.
#
# The standard way: Add root.val initially. Then, for left boundary, iterate curr = root.left. For right boundary, iterate curr = root.right. The add_leaves function will get all leaves. This ensures the root is only added once (at the start) and leaves are only added once (by add_leaves).

import collections


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def boundaryOfBinaryTree(root: TreeNode) -> list[int]:
    if not root:
        return []

    result = []

    # Helper function to check if a node is a leaf
    def is_leaf(node):
        return node is not None and node.left is None and node.right is None

    # Step 1: Add the root node (if it's not a leaf, to avoid duplication with leaves)
    if not is_leaf(root):
        result.append(root.val)

    # Step 2: Add Left Boundary (excluding root and actual leaf nodes)
    curr = root.left
    while curr:
        if not is_leaf(curr):
            result.append(curr.val)
        if curr.left:  # Prioritize left child for left boundary
            curr = curr.left
        else:  # If no left child, go to right child
            curr = curr.right

    # Step 3: Add Leaf Nodes (using DFS)
    def add_leaves(node):
        if node is None:
            return
        if is_leaf(node):
            result.append(node.val)
            return
        add_leaves(node.left)
        add_leaves(node.right)

    # Call add_leaves for the entire tree
    # This ensures all leaves are collected in left-to-right order
    add_leaves(root)

    # Step 4: Add Right Boundary (excluding root and actual leaf nodes, in reverse order)
    temp_right_boundary = []
    curr = root.right
    while curr:
        if not is_leaf(curr):
            temp_right_boundary.append(curr.val)
        if curr.right:  # Prioritize right child for right boundary
            curr = curr.right
        else:  # If no right child, go to left child
            curr = curr.left

    # Append the right boundary nodes in reverse order
    result.extend(temp_right_boundary[::-1])

    return result

