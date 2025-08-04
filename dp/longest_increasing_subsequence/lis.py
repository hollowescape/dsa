# The Longest Increasing Subsequence (LIS) problem involves finding the length of the longest subsequence of a given sequence where the elements of the subsequence are in strictly increasing order.
#
# For instance, given the sequence [10, 22, 9, 33, 21, 50, 41, 60, 80], the LIS is [10, 22, 33, 41, 60, 80], and its length is 6.
#
# Analysis of the Problem
# The core challenge is that a subsequence doesn't require elements to be contiguous. This characteristic often points toward dynamic programming solutions due to:
#
# Optimal Substructure: The LIS of a sequence can be constructed from the LIS of its prefixes.
#
# Overlapping Subproblems: When calculating LIS for different elements, you'll repeatedly solve LIS problems for smaller sub-sequences.
#
# Let nums be the input array. We want to find the length of the LIS within nums.

#. Dynamic Programming with Binary Search (O(N
# logN) - Optimal)
# This is the most efficient approach.
#
# Intuition: Instead of storing the length of LIS ending at each index, we maintain a list (let's call it tails) where tails[k] stores the smallest tail of all increasing subsequences of length k+1.
#
# Key Idea:
#
# If num (current number from nums) is greater than all elements in tails, it means num can extend the longest increasing subsequence found so far. So, we append num to tails.
#
# If num is not greater than all elements in tails, it means num can replace an element in tails to form an increasing subsequence of the same length but with a smaller tail. A smaller tail is always better because it allows more future elements to extend the subsequence. We use binary search to find the smallest element in tails that is greater than or equal to num and replace it.
#
# Example Walkthrough:
# nums = [10, 22, 9, 33, 21, 50, 41, 60, 80]
#
# tails = []
#
# num = 10: tails = [10]
#
# num = 22: tails = [10, 22]
#
# num = 9: 9 is smaller than 10. Replace 10 with 9 (smallest greater than or equal to 9). tails = [9, 22]
#
# num = 33: 33 is greater than 22. tails = [9, 22, 33]
#
# num = 21: 21 is smaller than 22 but greater than 9. Replace 22 with 21. tails = [9, 21, 33]
#
# num = 50: 50 is greater than 33. tails = [9, 21, 33, 50]
#
# num = 41: 41 is smaller than 50 but greater than 33. Replace 50 with 41. tails = [9, 21, 33, 41]
#
# num = 60: 60 is greater than 41. tails = [9, 21, 33, 41, 60]
#
# num = 80: 80 is greater than 60. tails = [9, 21, 33, 41, 60, 80]
#
# The length of tails at the end is the length of the LIS. Note that tails itself is not the LIS, but its length is the length of the LIS.
#
# Complexity Analysis (LIS O(N
# logN))
# Time Complexity: O(N
# logN), where N is the length of nums. We iterate through nums once (O(N)), and for each element, we perform a binary search on tails (O(
# logk), where k is the current length of tails, max N).
#
# Space Complexity: O(N) for the tails list.
#
# Code Implementation (Python - LIS O(N
# logN))

import bisect


def lengthOfLIS_N_log_N(nums: list) -> int:
    if not nums:
        return 0

    tails = []  # stores the smallest tail of all increasing subsequences of length i+1

    for num in nums:
        # Use bisect_left to find the insertion point (index) for 'num'
        # This finds the first index 'i' such that a[i] >= x
        idx = bisect.bisect_left(tails, num)

        if idx == len(tails):
            # If num is greater than all tails, extend the longest subsequence
            tails.append(num)
        else:
            # Otherwise, replace the element at 'idx' with 'num'
            # This forms an increasing subsequence of the same length but with a smaller tail,
            # which is better for future extensions.
            tails[idx] = num

    return len(tails)

