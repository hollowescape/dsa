# Longest Palindromic Substring 🎯

# A palindrome is a sequence of characters that reads the same forwards and backward (e.g., "madam", "racecar"). A substring is a contiguous sequence of characters within a string. The goal is to find the longest such substring that is also a palindrome.
#
# For example, in "babad", "bab" is a palindromic substring. "aba" is also one. "bab" is longer.
#
# 1. Expand from Center Method ↔️
# This is generally the most intuitive and often the most efficient approach for this problem. The idea is that a palindrome expands outwards from its center. A palindrome can have either an odd length (single character center, like "aba") or an even length (two-character center, like "abba").
#
# Algorithm Steps:
# Initialize:
#
# longest_palindrome = "" (or the first character of the string, or an empty string if an empty string is a valid output for empty input).
#
# max_length = 0.
#
# Iterate Through Possible Centers:
#
# For each character in the string s (from index i = 0 to n-1):
#
# Case 1: Odd Length Palindromes: Treat s[i] as the center.
#
# Call a helper function expand_around_center(s, i, i)
#
# Case 2: Even Length Palindromes: Treat s[i] and s[i+1] as the center (if i+1 is within bounds).
#
# Call a helper function expand_around_center(s, i, i+1)
#
# expand_around_center(s, left, right) Helper Function:
#
# Initialize L = left, R = right.
#
# While L >= 0 and R < len(s) and s[L] == s[R]:
#
# Decrement L (L--).
#
# Increment R (R++).
#
# When the loop breaks, the palindrome found is s[L+1 ... R-1].
#
# Calculate its current_length = (R - 1) - (L + 1) + 1 = R - L - 1.
#
# If current_length > max_length:
#
# Update max_length = current_length.
#
# Update longest_palindrome = s[L+1 : R].
#
# Return: longest_palindrome.
#
# Example Walkthrough: s = "babad"
# longest_palindrome = "", max_length = 0
#
# i = 0 (char 'b'):
#
# expand_around_center(s, 0, 0): ("b")
#
# L=0, R=0. s[0]==s[0]. L=-1, R=1.
#
# Loop breaks. current_length = 1 - (-1) - 1 = 1. longest_palindrome = "b", max_length = 1.
#
# expand_around_center(s, 0, 1): ("ba")
#
# L=0, R=1. s[0] != s[1].
#
# Loop breaks. current_length = 1 - 0 - 1 = 0. No update.
#
# i = 1 (char 'a'):
#
# expand_around_center(s, 1, 1): ("a")
#
# L=1, R=1. s[1]==s[1]. L=0, R=2.
#
# s[0]=='b', s[2]=='b'. s[0]==s[2]. L=-1, R=3.
#
# Loop breaks. current_length = 3 - (-1) - 1 = 3. longest_palindrome = "bab", max_length = 3.
#
# expand_around_center(s, 1, 2): ("ab")
#
# L=1, R=2. s[1] != s[2].
#
# Loop breaks. current_length = 2 - 1 - 1 = 0. No update.
#
# i = 2 (char 'b'):
#
# expand_around_center(s, 2, 2): ("b")
#
# L=2, R=2. s[2]==s[2]. L=1, R=3.
#
# s[1]=='a', s[3]=='a'. s[1]==s[3]. L=0, R=4.
#
# s[0]=='b', s[4]=='d'. s[0]!=s[4].
#
# Loop breaks. current_length = 4 - 0 - 1 = 3. longest_palindrome remains "bab", max_length remains 3.
#
# expand_around_center(s, 2, 3): ("ba")
#
# L=2, R=3. s[2]!=s[3].
#
# Loop breaks. current_length = 3 - 2 - 1 = 0. No update.
#
# ...and so on for i=3, 4. No longer palindromes found.
#
# Final Result: "bab"


# Complexity Analysis (Expand from Center)
# Time Complexity: O(N
# 2
#  ). There are N possible centers for odd-length palindromes and N−1 for even-length palindromes. For each center, in the worst case (e.g., a string of all 'a's), expanding outwards takes O(N) time. So, $N \* O(N) = O(N^2)$.
#
# Space Complexity: O(1). Only a few variables are used to store pointers and the current longest palindrome.

class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""

        longest_palindrome_str = ""
        max_length = 0

        # Helper function to expand around a center
        def expand_around_center(left: int, right: int) -> str:
            # Expand as long as indices are valid and characters match
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            # Return the palindrome found.
            # The actual palindrome starts at left + 1 and ends at right - 1.
            return s[left + 1: right]

        # Iterate through all possible centers
        for i in range(len(s)):
            # Case 1: Odd length palindromes (center is a single character)
            palindrome1 = expand_around_center(i, i)
            if len(palindrome1) > max_length:
                max_length = len(palindrome1)
                longest_palindrome_str = palindrome1

            # Case 2: Even length palindromes (center is between two characters)
            palindrome2 = expand_around_center(i, i + 1)
            if len(palindrome2) > max_length:
                max_length = len(palindrome2)
                longest_palindrome_str = palindrome2

        # If the string was empty, or no palindrome found, return empty string
        # Otherwise, the loop above would have set max_length >= 1
        return longest_palindrome_str if longest_palindrome_str else s[0] if s else ""