# nagram Checks ✅
# An anagram is formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once. For example, "listen" and "silent" are anagrams.
#
# Problem: Valid Anagram
# Given two strings, s and t, determine if t is an anagram of s.
#
# Analysis
# The core idea is that two strings are anagrams of each other if and only if they contain the exact same characters with the exact same frequencies. The order doesn't matter.
#
# There are a few ways to check this:
#
# Sorting: If two strings are anagrams, sorting their characters will result in identical strings.
#
# Character Counting (Hash Map/Array): Count the frequency of each character in both strings. If the counts match for all characters, they're anagrams.
#
# Approach 1: Sorting
# This is often the simplest to implement.
#
# Algorithm Steps:
#
# Check if len(s) is equal to len(t). If not, they can't be anagrams, return False.
#
# Convert both strings to character arrays or lists.
#
# Sort both character arrays/lists.
#
# Compare the sorted arrays/lists. If they are identical, return True; otherwise, return False.
#
# Complexity:
#
# Time Complexity: O(N
# logN), where N is the length of the string. This is dominated by the sorting step.
#
# Space Complexity: O(N) or O(1), depending on the language's sorting implementation (e.g., Python's sorted() creates a new list, so O(N)). If sorting in-place on a mutable string (like a char array in Java), it could be O(1) auxiliary space beyond the input.
#
# Approach 2: Character Counting (Hash Map/Array)
# This is generally more efficient in terms of time complexity, especially for strings with a limited character set (like lowercase English letters).
#
# Algorithm Steps:
#
# Check if len(s) is equal to len(t). If not, return False.
#
# Create a frequency map (or an array of size 26 for lowercase English letters) initialized to zeros.
#
# Iterate through string s: Increment the count for each character encountered.
#
# Iterate through string t: Decrement the count for each character encountered.
#
# After iterating through both strings, check the frequency map/array. If all counts are zero, it means every character in s had a corresponding character in t (and vice-versa). Return True. Otherwise, return False.
#
# Complexity:
#
# Time Complexity: O(N), where N is the length of the string. We iterate through the strings a constant number of times.
#
# Space Complexity: O(1) (specifically, O(k) where k is the size of the character set, e.g., 26 for English alphabet). This is constant space relative to the input string length


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # Using a dictionary (hash map) for character counts
        # This is flexible for any character set
        char_counts = {}

        for char in s:
            char_counts[char] = char_counts.get(char, 0) + 1

        for char in t:
            if char not in char_counts:
                return False  # Character in t not present in s
            char_counts[char] -= 1
            if char_counts[char] < 0:
                return False  # More occurrences of char in t than in s

        # After iterating through t, all counts in char_counts should be zero
        # No need to explicitly check here, as if all decrements match increments,
        # and lengths are same, it implicitly means all counts will be zero.
        # But for robustness, or if not certain about all edge cases,
        # an additional loop to check all values are 0 is safe.
        # For this specific algorithm, it's not strictly necessary if lengths are checked upfront.

        return True