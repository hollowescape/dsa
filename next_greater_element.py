# Finding the "Next Greater Element" is a common problem in computer science, particularly in array manipulation and stack applications. It typically refers to finding the first element to the right of a given element that is greater than that element.
#
# Next Greater Element (NGE)
# The problem generally comes in a few variations, most commonly:
#
# Next Greater Element I: Given two arrays nums1 and nums2, find the NGE for all elements of nums1 that are also present in nums2. nums1 is a subset of nums2.
#
# Next Greater Element II: Given a circular array nums, find the NGE for every element.
#
# The core technique to solve these variations efficiently is often using a monotonic stack.
#
# Analysis of the Problem
# For any given element x, we are looking for the first element to its right that is strictly greater than x. If no such element exists, the NGE is usually considered -1.
#
# Why a Monotonic Stack? 🤔
# A monotonic stack (either strictly increasing or strictly decreasing) is perfect for problems where you need to find the "next greater/smaller" or "previous greater/smaller" element.
# When iterating through the array:
#
# If the current element is smaller than the top of the stack, it means the top of the stack could be the NGE for elements yet to come, so we push the current element onto the stack.
#
# If the current element is greater than the top of the stack, it means the current element is the NGE for the elements currently on the stack that are smaller than it. We pop elements from the stack until the top is no longer smaller (or the stack is empty), assigning the current element as their NGE. Then, we push the current element onto the stack.
#
# This ensures that the stack always maintains elements in a certain order (monotonic). For NGE, we want a decreasing monotonic stack. This way, when a larger element comes, it can "resolve" (be the NGE for) all smaller elements currently on the stack.
#
# Detailed Explanation of the Optimal Approach (Monotonic Stack)
# Let's focus on Next Greater Element II as it's the more general case that can also solve NGE I.
#
# Next Greater Element II (Circular Array) 🔄
# Given a circular array nums, find the NGE for every element.
#
# Algorithm Steps:
#
# Initialization:
#
# n = len(nums)
#
# result = [-1] * n: Initialize an array to store the NGE for each element.
#
# stack = []: This will be our decreasing monotonic stack. It will store indices of elements.
#
# Iterate Twice (for Circularity):
#
# To handle the circular nature, we can iterate through the array twice effectively. This can be done by iterating from 2*n - 1 down to 0. The index i in nums would be i % n.
#
# Alternatively, you can just append nums to itself to create nums + nums and iterate once over 2*n elements, but the modulo approach is more memory-efficient.
#
# Let's use the modulo approach: iterate i from (2 * n) - 1 down to 0.
# current_num = nums[i % n]
#
# Process Elements with Stack:
#
# Pop Smaller Elements: While the stack is not empty AND nums[stack[-1]] <= current_num:
#
# stack.pop() (These elements will not have current_num as their NGE because current_num is not greater than them, or if current_num is equal, it cannot be the next greater).
#
# Assign NGE: If stack is not empty after popping (meaning we found an element on the stack greater than current_num):
#
# result[i % n] = nums[stack[-1]]
#
# Push Current Index: stack.append(i % n) (Push the index of the current element onto the stack).
#
# Return: result array.

import collections


def nextGreaterElements(nums: list[int]) -> list[int]:
    n = len(nums)
    result = [-1] * n  # Initialize all NGEs to -1
    stack = []  # Stores indices, maintaining a decreasing monotonic order of nums[index]

    # Iterate twice the length of the array to handle circularity
    # We iterate from right to left (2*n - 1 down to 0)
    for i in range(2 * n - 1, -1, -1):
        idx = i % n  # Get the actual index in the original nums array
        num = nums[idx]  # Get the current number

        # Pop elements from stack that are less than or equal to current_num
        # These popped elements cannot be the NGE for current_num (or any future element)
        # because current_num is either greater or equal.
        while stack and nums[stack[-1]] <= num:
            stack.pop()

        # If stack is not empty, the top of the stack is the NGE for current_num
        # We only assign NGE if it's the first pass or if a greater element is found.
        # For the second pass over the elements (i < n), we are filling the result for the original indices.
        if stack:  # If stack is not empty, means we found an NGE
            result[idx] = nums[stack[-1]]
        # If stack is empty, it means no greater element was found to the right
        # (even considering circularity up to this point). In this case, result[idx] remains -1,
        # which was its initial value.

        # Push the current index onto the stack
        stack.append(idx)

    return result