# Subarray with Given Sum
# The problem asks you to find a contiguous subarray within a given array of non-negative integers that sums up to a specific target value. If multiple such subarrays exist, you usually need to return the indices of the first one encountered (or any one, depending on the exact problem variant).
#
# Problem Description
# Given an unsorted array A of size N of non-negative integers, find a continuous subarray that adds to a given number S. Return the starting and ending 1-based indices of the first such subarray (from the left). If no such subarray exists, return [-1].
#
# Input:
#
# A: An array of non-negative integers.
#
# N: The size of the array.
#
# S: The target sum.
#
# Output: A list of two integers representing the 1-based starting and ending indices of the subarray, or [-1] if not found.
# Let's break down the "Subarray with Given Sum" problem. This is a classic problem that can be solved efficiently using either a sliding window approach (for non-negative numbers) or a hash map (for positive and negative numbers).
#
# Subarray with Given Sum
# The problem asks you to find a contiguous subarray within a given array of non-negative integers that sums up to a specific target value. If multiple such subarrays exist, you usually need to return the indices of the first one encountered (or any one, depending on the exact problem variant).
#
# Problem Description
# Given an unsorted array A of size N of non-negative integers, find a continuous subarray that adds to a given number S. Return the starting and ending 1-based indices of the first such subarray (from the left). If no such subarray exists, return [-1].
#
# Input:
#
# A: An array of non-negative integers.
#
# N: The size of the array.
#
# S: The target sum.
#
# Output: A list of two integers representing the 1-based starting and ending indices of the subarray, or [-1] if not found.
#
# Constraints:
#
# 1
# leN
# le10
# 5
#
#
# 1
# leA[i]
# le10
# 9
#
#
# 1
# leS
# le10
# 14
#
#
# Analysis of the Problem
# The core of this problem is to find a contiguous subarray. This immediately brings to mind two common patterns:
#
# Sliding Window: This is highly effective when dealing with non-negative numbers because if the current_sum exceeds S, we can safely shrink the window from the left by subtracting elements, knowing that the sum will only decrease.
#
# Hash Map (Prefix Sums): This approach is more general and works even with negative numbers. It leverages the idea that if current_sum - S has been seen before (i.e., is present in our hash map of prefix sums), then the subarray between that previous point and the current point sums to S.

# liding Window Approach (For Non-Negative Integers) 🚀
# This method uses two pointers, start and end, to define a "window" within the array.
#
# Algorithm Steps:
#
# Initialization:
#
# current_sum = 0: Stores the sum of elements within the current window.
#
# start = 0: Left pointer of the window.
#
# end = 0: Right pointer of the window.
#
# N: Length of the array A.
#
# Iterate and Expand Window:
#
# Iterate end from 0 to N-1.
#
# In each iteration, add A[end] to current_sum: current_sum += A[end].
#
# Shrink Window if current_sum Exceeds S:
#
# While current_sum > S and start <= end:
#
# Subtract A[start] from current_sum: current_sum -= A[start].
#
# Move start pointer forward: start += 1.
#
# The start <= end condition prevents start from crossing end unnecessarily, especially for empty arrays or when S is 0. However, for non-negative numbers and S >= 1, start usually won't exceed end in this loop unless start catches up to end.
#
# Check for Match:
#
# If current_sum == S:
#
# We found a subarray! Return [start + 1, end + 1] (since the problem asks for 1-based indexing).
#
# No Subarray Found:
#
# If the loop finishes without finding a subarray (i.e., current_sum never equals S at the right moment), return [-1].
#
# Edge Cases:
#
# If S is 0: For non-negative arrays, only a subarray of zeros would sum to 0. If 0 is allowed in the array, this approach would find it. If A[i] >= 1, then S=0 is impossible unless N=0. The problem statement says A[i] >= 1, so S=0 won't be achievable.
#
# Single element array: Handled correctly.
#
# Complexity Analysis (Sliding Window)
# Time Complexity: O(N). Both start and end pointers traverse the array at most once. In the worst case, start might move N times and end moves N times.
#
# Space Complexity: O(1). Only a few variables are used.

# Let's break down the "Subarray with Given Sum" problem. This is a classic problem that can be solved efficiently using either a sliding window approach (for non-negative numbers) or a hash map (for positive and negative numbers).
#
# Subarray with Given Sum
# The problem asks you to find a contiguous subarray within a given array of non-negative integers that sums up to a specific target value. If multiple such subarrays exist, you usually need to return the indices of the first one encountered (or any one, depending on the exact problem variant).
#
# Problem Description
# Given an unsorted array A of size N of non-negative integers, find a continuous subarray that adds to a given number S. Return the starting and ending 1-based indices of the first such subarray (from the left). If no such subarray exists, return [-1].
#
# Input:
#
# A: An array of non-negative integers.
#
# N: The size of the array.
#
# S: The target sum.
#
# Output: A list of two integers representing the 1-based starting and ending indices of the subarray, or [-1] if not found.
#
# Constraints:
#
# 1
# leN
# le10
# 5
#
#
# 1
# leA[i]
# le10
# 9
#
#
# 1
# leS
# le10
# 14
#
#
# Analysis of the Problem
# The core of this problem is to find a contiguous subarray. This immediately brings to mind two common patterns:
#
# Sliding Window: This is highly effective when dealing with non-negative numbers because if the current_sum exceeds S, we can safely shrink the window from the left by subtracting elements, knowing that the sum will only decrease.
#
# Hash Map (Prefix Sums): This approach is more general and works even with negative numbers. It leverages the idea that if current_sum - S has been seen before (i.e., is present in our hash map of prefix sums), then the subarray between that previous point and the current point sums to S.
#
# Given the constraint that A contains non-negative integers, the Sliding Window approach is simpler and often more intuitive.
#
# Detailed Explanation of the Optimal Approaches
# 1. Sliding Window Approach (For Non-Negative Integers) 🚀
# This method uses two pointers, start and end, to define a "window" within the array.
#
# Algorithm Steps:
#
# Initialization:
#
# current_sum = 0: Stores the sum of elements within the current window.
#
# start = 0: Left pointer of the window.
#
# end = 0: Right pointer of the window.
#
# N: Length of the array A.
#
# Iterate and Expand Window:
#
# Iterate end from 0 to N-1.
#
# In each iteration, add A[end] to current_sum: current_sum += A[end].
#
# Shrink Window if current_sum Exceeds S:
#
# While current_sum > S and start <= end:
#
# Subtract A[start] from current_sum: current_sum -= A[start].
#
# Move start pointer forward: start += 1.
#
# The start <= end condition prevents start from crossing end unnecessarily, especially for empty arrays or when S is 0. However, for non-negative numbers and S >= 1, start usually won't exceed end in this loop unless start catches up to end.
#
# Check for Match:
#
# If current_sum == S:
#
# We found a subarray! Return [start + 1, end + 1] (since the problem asks for 1-based indexing).
#
# No Subarray Found:
#
# If the loop finishes without finding a subarray (i.e., current_sum never equals S at the right moment), return [-1].
#
# Edge Cases:
#
# If S is 0: For non-negative arrays, only a subarray of zeros would sum to 0. If 0 is allowed in the array, this approach would find it. If A[i] >= 1, then S=0 is impossible unless N=0. The problem statement says A[i] >= 1, so S=0 won't be achievable.
#
# Single element array: Handled correctly.
#
# Complexity Analysis (Sliding Window)
# Time Complexity: O(N). Both start and end pointers traverse the array at most once. In the worst case, start might move N times and end moves N times.
#
# Space Complexity: O(1). Only a few variables are used.
#
# 2. Hash Map / Prefix Sum Approach (For General Integers - Including Negative) 🗺️
# While the problem explicitly states non-negative integers, it's worth knowing this general solution as it's more versatile.
#
# Algorithm Steps:
#
# Initialization:
#
# prefix_sum = 0: Stores the cumulative sum up to the current element.
#
# sum_map = {0: 0}: A dictionary (hash map) to store prefix_sum: index. We initialize 0: 0 because a sum of 0 is achieved before the first element (at index 0). If the subarray starts from the very beginning, current_sum - S == 0.
#
# Iterate through the array A with an index i (0-based).
#
# Iterate and Calculate Prefix Sums:
#
# For each element A[i]:
#
# prefix_sum += A[i].
#
# Check for Target Sum: If (prefix_sum - S) is found as a key in sum_map:
#
# This means a subarray exists that sums to S. The start index would be sum_map[prefix_sum - S] + 1 (since sum_map stores the index after which that prefix sum was achieved), and the end index would be i + 1. Return [start_index, end_index].
#
# Store Prefix Sum: If prefix_sum is not already in sum_map:
#
# sum_map[prefix_sum] = i + 1 (store the 1-based index).
#
# Note: It's important to store i+1 (or i if 0-based indices are needed) as the value.
#
# No Subarray Found:
#
# If the loop finishes without finding a subarray, return [-1].
#
# Why this works:
# If current_prefix_sum - S = previous_prefix_sum, then current_prefix_sum - previous_prefix_sum = S. The difference between two prefix sums represents the sum of elements in the subarray between their respective indices.
#
# Complexity Analysis (Hash Map / Prefix Sum)
# Time Complexity: O(N). We iterate through the array once. Dictionary operations (insertion and lookup) take O(1) on average.
#
# Space Complexity: O(N) in the worst case. The hash map could store up to N distinct prefix sums.

def subarraySum(A: list[int], N: int, S: int) -> list[int]:
    current_sum = 0
    start = 0  # 0-based starting index of the window

    for end in range(N):
        current_sum += A[end]  # Expand window to the right

        # Shrink window from the left if current_sum exceeds S
        # And ensure 'start' does not go beyond 'end'
        while current_sum > S and start <= end:
            current_sum -= A[start]
            start += 1

        # Check if the current window sum matches S
        if current_sum == S:
            # Return 1-based indices
            return [start + 1, end + 1]

    # If no subarray is found after checking all possibilities
    return [-1]