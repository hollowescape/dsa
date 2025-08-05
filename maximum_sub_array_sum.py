# Kadane's Algorithm is an efficient dynamic programming algorithm used to find the maximum sum of a contiguous subarray within a one-dimensional array of numbers. It's renowned for its simplicity and optimal time complexity.
#
# The problem states that given an integer array nums, you need to find the subarray (a contiguous part of the array) that has the largest possible sum, and return that sum.

# Detailed Explanation of the Algorithm
# Let's walk through the steps of Kadane's Algorithm:
#
# Initialization:
#
# Initialize global_max to the first element of the array. This is because the problem usually requires at least one element in the subarray, and the single first element is a valid subarray. If the array could be empty or all negative numbers and an empty subarray (sum 0) is allowed, global_max might be initialized to 0 or float('-inf') depending on the exact problem variant. For typical problems where the subarray must contain at least one element, initializing with nums[0] is best.
#
# Initialize current_max to 0 (or nums[0] if you're dealing with the case of all negative numbers, as shown in the robust version below). current_max tracks the sum of the subarray ending at the current element.
#
# Iteration:
#
# Iterate through each element num in the input array nums.
#
# For each num, update current_max: current_max = current_max + num.
#
# Decision Point: If current_max becomes less than num, it implies that the previous subarray sum ending at the last element was negative, and adding it to num makes the sum smaller than num itself. In this case, it's better to start a new subarray from num. So, current_max = max(num, current_max).
#
# Alternatively, a simpler way to think about it for all cases (including negative numbers) is current_max = max(num, current_max + num). This handles resetting current_max to num if current_max + num would be less than num (meaning current_max was negative).
#
# Update global_max: Compare current_max with global_max and update global_max if current_max is greater: global_max = max(global_max, current_max).
#
# Return: After iterating through all elements, global_max will hold the maximum sum of any contiguous subarray.
#
# Handling All Negative Numbers
# A common edge case is an array containing all negative numbers (e.g., [-2, -1, -3]). In this scenario, the algorithm should return the largest single negative number (e.g., -1).
#
# The refined update current_max = max(num, current_max + num) correctly handles this.
#
# If current_max is initialized to nums[0] and global_max is also nums[0], this works perfectly.
#
# Let's use the most common and robust version of Kadane's Algorithm:

# Complexity Analysis
# Time Complexity: O(N), where N is the number of elements in the array. The algorithm makes a single pass through the array, performing constant time operations at each step.
#
# Space Complexity: O(1). Kadane's Algorithm only uses a few variables (global_max, current_max, num, and i for iteration), regardless of the input array size. No auxiliary data structures are used.

def maxSubArraySum(nums):
    # Initialize global_max and current_max with the first element
    # This correctly handles cases with all negative numbers.
    global_max = nums[0]
    current_max = nums[0]

    # Iterate from the second element
    for i in range(1, len(nums)):
        num = nums[i]

        # current_max is either the current element itself,
        # or the current element added to the previous current_max.
        # We choose the one that gives a larger sum.
        current_max = max(num, current_max + num)

        # Update global_max if current_max is greater
        global_max = max(global_max, current_max)

    return global_max