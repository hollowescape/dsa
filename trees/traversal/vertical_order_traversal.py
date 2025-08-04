# Vertical order traversal involves listing nodes column by column, from top to bottom, and then from left to right within the same column and row.
#
# Problem Description
# Given the root of a binary tree, return the vertical order traversal of its nodes' values.
# For each node at (row, col):
#
# Its left child is at (row + 1, col - 1).
#
# Its right child is at (row + 1, col + 1).
#
# The traversal should meet these criteria:
#
# Nodes are sorted by their column coordinate (col).
#
# Within the same column, nodes are sorted by their row coordinate (row).
#
# If two nodes have the same col and row, they are sorted by their values in ascending order.
#
# Input:
#
# root: The root node of a binary tree.
#
# Output: A list of lists of integers, where each inner list represents nodes in a vertical column, sorted as per the rules.
#
# Constraints:
#
# The number of nodes in the tree is in the range [0,1000].
#
# 0
# le
# textNode.val
# le1000
#
# Analysis of the Problem
# This problem can be elegantly solved using a Breadth-First Search (BFS) combined with coordinate tracking. Since we need to sort nodes by column, then by row, and then by value, we'll need a data structure that allows us to group nodes by their horizontal column position. A dictionary (or hash map) where keys are column indices and values are lists of (row, value) tuples is ideal.
#
# We can assign coordinates to each node starting from the root at (0, 0).
#
# Queue for BFS: The BFS queue will store tuples of (node, row, col).
#
# Hash Map for Storage: A defaultdict(list) from collections is perfect for column_map[col] = [(row, value), ...].
#
# After the BFS is complete, we'll iterate through the column_map in sorted col order. For each column, we'll sort the list of (row, value) tuples based on row first, then value.
#
# Brainstorming Approaches
# A. BFS with Coordinate Tracking and Sorting
# Logic:
#
# Initialize a collections.defaultdict(list) called column_map to store nodes by their horizontal column index.
#
# Initialize a collections.deque (queue) for BFS and add (root, 0, 0) (node, row, col) to it.
#
# Perform BFS:
#
# While the queue is not empty:
#
# Dequeue (node, row, col).
#
# Append (row, node.val) to column_map[col].
#
# If node.left exists, enqueue (node.left, row + 1, col - 1).
#
# If node.right exists, enqueue (node.right, row + 1, col + 1).
#
# After BFS, get all unique column keys from column_map and sort them.
#
# For each sorted col key:
#
# Sort column_map[col] based on row, then value.
#
# Extract just the value from the sorted list and add it as a new list to the final result.
#
# Detailed Explanation of the Optimal Approach (BFS with defaultdict and Sorting)
# Intuition: The BFS ensures that nodes are processed level by level, which means that when we encounter a node, its row coordinate will always be greater than or equal to row coordinates of previously processed nodes within the same column. However, it doesn't guarantee processing nodes in ascending row order within the same column if nodes from different branches reach the same (col, row) combination. Therefore, an explicit sort is needed.
#
# Algorithm Steps:
#
# Handle Empty Tree: If root is None, return an empty list [].
#
# Initialize Data Structures:
#
# column_map = collections.defaultdict(list): This will store nodes. Keys are col indices, values are lists of (row, value) tuples.
#
# queue = collections.deque([(root, 0, 0)]): Initialize the BFS queue with the root, its row (0), and its column (0).
#
# Perform BFS Traversal:
#
# While queue is not empty:
#
# node, row, col = queue.popleft()
#
# column_map[col].append((row, node.val)): Add the current node's information to its corresponding column list.
#
# Enqueue Children:
#
# If node.left exists: queue.append((node.left, row + 1, col - 1))
#
# If node.right exists: queue.append((node.right, row + 1, col + 1))
#
# Process Results:
#
# sorted_cols = sorted(column_map.keys()): Get all unique column indices and sort them in ascending order.
#
# result = []: Initialize the final list of lists.
#
# For each col in sorted_cols:
#
# nodes_in_col = column_map[col]: Get all (row, value) tuples for this column.
#
# nodes_in_col.sort(): Sort these tuples. Python's default tuple sorting works perfectly here: it sorts by the first element (row), then by the second element (value) if the first elements are equal. This satisfies the problem's sorting criteria.
#
# current_column_result = [val for row, val in nodes_in_col]: Extract just the values.
#
# result.append(current_column_result): Add this column's sorted values to the final result.
#
# Return: result.
#
# Complexity Analysis
# Time Complexity: O(N
# logN) where N is the number of nodes in the tree.
#
# BFS traversal: O(N) as each node is visited once. Appending to defaultdict takes O(1) average time.
#
# Sorting column keys: O(C
# logC), where C is the number of unique columns. In the worst case, C can be O(N).
#
# Sorting nodes within each column: This is the dominant factor. Each node will be part of exactly one nodes_in_col list. The sum of lengths of all nodes_in_col lists is N. Sorting a list of size K takes O(K
# logK). Summing this over all columns, the overall sort time is O(N
# logW), where W is the max width. In the worst case (W
# approxN/2), this becomes O(N
# logN).
#
# Space Complexity: O(N) for the queue (max width of the tree), O(N) for the column_map (storing (row, value) for all N nodes), and O(N) for the result list. Overall, O(N).


import collections


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def verticalTraversal(root: TreeNode) -> list[list[int]]:
    if not root:
        return []

    # column_map will store: {col_index: [(row_index, node_value), ...]}
    column_map = collections.defaultdict(list)

    # Queue for BFS: stores (node, row, col)
    queue = collections.deque([(root, 0, 0)])  # (node, row, column)

    while queue:
        node, row, col = queue.popleft()

        # Add the current node's value and row to its respective column list
        column_map[col].append((row, node.val))

        # Enqueue children with updated coordinates
        if node.left:
            queue.append((node.left, row + 1, col - 1))
        if node.right:
            queue.append((node.right, row + 1, col + 1))

    # Prepare the final result
    result = []

    # Get sorted column indices
    sorted_cols = sorted(column_map.keys())

    # Iterate through sorted columns
    for col in sorted_cols:
        # Get all (row, value) tuples for the current column
        nodes_in_col = column_map[col]

        # Sort these tuples: first by row, then by value
        nodes_in_col.sort()  # Python's default tuple sort handles this naturally

        # Extract just the values and add to the result
        current_column_result = [val for row, val in nodes_in_col]
        result.append(current_column_result)

    return result