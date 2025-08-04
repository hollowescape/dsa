# Word Break I
# The "Word Break I" problem asks whether a given string can be segmented into a space-separated sequence of one or more dictionary words.
#
# Problem Description
# Given a string s and a dictionary of strings wordDict, return True if s can be segmented into a space-separated sequence of one or more dictionary words. You may reuse words in the dictionary.
#
# Input:
#
# s: The input string.
#
# wordDict: A list of strings representing the dictionary.
#
# Output: True if s can be segmented, False otherwise.
#
# Constraints:
#
# 1
# le
# texts.length
# le1000
#
# 1
# le
# textwordDict.length
# le1000
#
# 1
# le
# textwordDict[i].length
# le20
#
# s and wordDict[i] consist of lowercase English letters.
#
# All the strings of wordDict are unique.

# This problem exhibits optimal substructure and overlapping subproblems, making dynamic programming an efficient solution.
#
# Let dp[i] be a boolean value indicating whether the substring s[0...i-1] (i.e., the first i characters of s) can be segmented into dictionary words.
#
# Goal: Find dp[len(s)].
#
# Base Case:
#
# dp[0] = True: An empty string can always be segmented (this serves as a starting point for building up solutions).
#
# Recurrence Relation: To determine dp[i], we iterate through all possible split points j from 0 to i-1. If dp[j] is True (meaning s[0...j-1] can be segmented) AND the substring s[j...i-1] is present in the wordDict, then s[0...i-1] can also be segmented.
#
# dp[i] = True if there exists any j ($0 \\le j \< i$) such that dp[j] is True AND s[j:i] is in wordDict. Otherwise, dp[i] = False.
#
# It's helpful to convert wordDict into a set for O(1) average-time lookups.

# Detailed Explanation of the Optimal Approach (Word Break I - Tabulation)
# Intuition: We build a boolean array dp from left to right. dp[i] tells us if s[0...i-1] can be segmented.
#
# Algorithm Steps:
#
# Convert wordDict into a set for efficient lookups.
#
# Get the length of s, let it be n.
#
# Create a boolean array dp of size n + 1, initialized to False.
#
# Set dp[0] = True (empty string can be segmented).
#
# Iterate i from 1 to n (representing the end index of the substring s[0...i-1]).
#
# Inside this loop, iterate j from 0 to i-1 (representing a possible split point).
#
# Check two conditions:
#
# If dp[j] is True (meaning the prefix s[0...j-1] can be segmented).
#
# AND s[j:i] (the substring from index j to i-1) is present in word_set.
#
# If both conditions are met, then dp[i] can be set to True, and we can break from the inner j loop (as we only need one way to segment s[0...i-1]).
#
# The final result is dp[n].
#
# Complexity Analysis (Word Break I)
# Time Complexity: O(N
# timesL
# timesN_words) where N is the length of s, L is the average length of words in wordDict, and N_words is the number of words in wordDict. More precisely, it's O(N
# 2
#
# timesL) if wordDict lookups are O(L), or O(N
# 2
#  ) if wordDict lookups are O(1) and substring slicing is O(1), which isn't typically the case. A more accurate general analysis for the inner loop: iterating j from 0 to i-1 and checking s[j:i] involves substring creation (O(length_of_substring)) and set lookup (O(length_of_substring) in worst case for hashing if collisions are bad, average O(length_of_substring)). So, O(N
# 2
#
# times
# textmax_word_length).
#
# Space Complexity: O(N) for the dp array and O(L
# timesN_words) for the word_set (total characters in dictionary).

def wordBreak(s: str, wordDict: list[str]) -> bool:
    n = len(s)
    word_set = set(wordDict)  # For O(1) average time lookup

    # dp[i] will be True if s[0...i-1] can be segmented
    dp = [False] * (n + 1)
    dp[0] = True  # Base case: empty string can be segmented

    for i in range(1, n + 1):  # Iterate through all possible end positions of substrings
        for j in range(i):  # Iterate through all possible start positions of substrings
            # If s[0...j-1] can be segmented (dp[j] is True)
            # AND the current substring s[j...i-1] is in the dictionary
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break  # Found a way to segment up to i, move to next i

    return dp[n]  # Return whether the entire string s can be segmented