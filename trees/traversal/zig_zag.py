# Zigzag Level Order Traversal
# The Zigzag Level Order Traversal involves traversing a binary tree level by level, but with an alternating order for nodes within each level. The first level is traversed from left to right, the second level from right to left, the third level from left to right, and so on.
#
# Problem Description
# Given the root of a binary tree, return the zigzag level order traversal of its nodes' values. (i.e., from left to right, then right to left for the next level and alternate between).
#
# Input:
#
# root: The root node of a binary tree.
#
# Output: A list of lists of integers, where each inner list represents a level's values in zigzag order.
#
# Constraints:
#
# The number of nodes in the tree is in the range [0,2000].
#
# −100
# le
# textNode.val
# le100
#
# Analysis of the Problem
# This problem is an extension of standard Level Order Traversal (BFS). The core idea of BFS is to use a queue to process nodes level by level. The "zigzag" part simply adds a condition: the order in which we add elements to the current level's list depends on the level number.
#
# Level 0 (root): Left to Right
#
# Level 1: Right to Left
#
# Level 2: Left to Right
#
# Level 3: Right to Left
# ... and so on.
#
# We need a way to keep track of the current level and reverse the order of elements for odd-numbered levels.

# Let's dive into the Zigzag Level Order Traversal of a binary tree. This is a common variation of Breadth-First Search (BFS).
#
# Zigzag Level Order Traversal
# The Zigzag Level Order Traversal involves traversing a binary tree level by level, but with an alternating order for nodes within each level. The first level is traversed from left to right, the second level from right to left, the third level from left to right, and so on.
#
# Problem Description
# Given the root of a binary tree, return the zigzag level order traversal of its nodes' values. (i.e., from left to right, then right to left for the next level and alternate between).
#
# Input:
#
# root: The root node of a binary tree.
#
# Output: A list of lists of integers, where each inner list represents a level's values in zigzag order.
#
# Constraints:
#
# The number of nodes in the tree is in the range [0,2000].
#
# −100
# le
# textNode.val
# le100
#
# Analysis of the Problem
# This problem is an extension of standard Level Order Traversal (BFS). The core idea of BFS is to use a queue to process nodes level by level. The "zigzag" part simply adds a condition: the order in which we add elements to the current level's list depends on the level number.
#
# Level 0 (root): Left to Right
#
# Level 1: Right to Left
#
# Level 2: Left to Right
#
# Level 3: Right to Left
# ... and so on.
#
# We need a way to keep track of the current level and reverse the order of elements for odd-numbered levels.
#
# Brainstorming Approaches
# A. Standard BFS with List Reversal
# Logic:
#
# Perform a standard Level Order Traversal (BFS) using a queue.
#
# For each level, collect all node values into a temporary list.
#
# Keep track of the level_number (starting from 0).
#
# If the level_number is odd, reverse the temporary list after collecting all elements for that level.
#
# Add the (potentially reversed) temporary list to the final result.
#
# This is a straightforward approach.
#
# Detailed Explanation of the Optimal Approach (BFS with Deque / Conditional Appending)
# Intuition: While reversing a list after each odd level works, it's slightly less efficient than using a collections.deque and appending elements to its left or right end based on the level. This avoids the O(K) cost of reversing a list of K elements at each level.
#
# Algorithm Steps:
#
# Initialize:
#
# Create an empty list result to store the final zigzag traversal.
#
# If the root is None, return result.
#
# Create a collections.deque (queue) and add the root node to it.
#
# Initialize level = 0.
#
# BFS Loop:
#
# While the queue is not empty:
#
# Get the current_level_size (number of nodes at the current level).
#
# Create a new collections.deque called current_level_nodes to store the values for the current level. Using a deque here allows efficient appending from both ends.
#
# Iterate _ from 0 to current_level_size - 1:
#
# node = queue.popleft() (dequeue a node).
#
# Conditional Appending for Zigzag:
#
# If level % 2 == 0 (even level, 0-indexed: L->R): Append node.val to the right of current_level_nodes.
#
# If level % 2 != 0 (odd level, 0-indexed: R->L): Append node.val to the left of current_level_nodes.
#
# Enqueue Children:
#
# If node.left exists, queue.append(node.left).
#
# If node.right exists, queue.append(node.right).
#
# Append list(current_level_nodes) to the result.
#
# Increment level by 1.
#
# Return: result.
#
# Complexity Analysis
# Time Complexity: O(N), where N is the number of nodes in the binary tree. Each node is visited and processed exactly once. The operations (appending/popping from deque) are O(1) on average.
#
# Space Complexity: O(W) in the worst case, where W is the maximum width of the binary tree. This space is used by the queue to store nodes at the current level. In a complete binary tree, W can be up to N/2, so it's effectively O(N). The result list also stores all node values, contributing O(N) space.


import collections


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def zigzagLevelOrder(root: TreeNode) -> list[list[int]]:
    result = []
    if not root:
        return result

    queue = collections.deque([root])
    level = 0  # To keep track of the current level (0-indexed)

    while queue:
        current_level_size = len(queue)
        # Use a deque for current_level_nodes for efficient appends from both ends
        current_level_nodes = collections.deque()

        for _ in range(current_level_size):
            node = queue.popleft()  # Dequeue from the left

            if level % 2 == 0:  # Even level (0, 2, 4,...): Left to Right
                current_level_nodes.append(node.val)
            else:  # Odd level (1, 3, 5,...): Right to Left
                current_level_nodes.appendleft(node.val)  # Append to the left

            # Enqueue children for the next level
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        # Add the current level's nodes to the final result
        result.append(list(current_level_nodes))
        level += 1  # Move to the next level

    return result

