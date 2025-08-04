# Word Break II
# The "Word Break II" problem extends the first by asking for all possible segmentations, not just whether one exists. This typically involves backtracking.
#
# Problem Description
# Given a string s and a dictionary of strings wordDict, return all such possible space-separated sequences of one or more dictionary words.
#
# Input:
#
# s: The input string.
#
# wordDict: A list of strings representing the dictionary.
#
# Output: A list of strings, where each string is a valid segmentation.
#
# Constraints:
#
# 1
# le
# texts.length
# le20 (Notice s.length is much smaller due to combinatorial explosion)
#
# 1
# le
# textwordDict.length
# le1000
#
# 1
# le
# textwordDict[i].length
# le10
#
# s and wordDict[i] consist of lowercase English letters.
#
# All the strings of wordDict are unique.
#
# Analysis of the Problem (Word Break II)
# Since we need all possible solutions, this is a clear sign that simple dynamic programming (like in Word Break I) won't suffice on its own. We'll need backtracking (also known as recursion with exploration). To optimize, we can combine it with memoization or a pre-check using Word Break I's DP approach to prune invalid paths.
#
# Optimal Substructure: A valid segmentation of s is a valid word, followed by a valid segmentation of the remaining suffix.
#
# Overlapping Subproblems: The same suffix might need to be segmented multiple times.

def wordBreak_II(s: str, wordDict: list[str]) -> list[str]:
    word_set = set(wordDict)
    n = len(s)

    # Memoization dictionary: maps start_index to a list of segmented sentences
    memo = {}

    # Optional: Pre-check using Word Break I logic to quickly return [] if no solution exists
    # This can prevent a lot of unnecessary backtracking.
    dp_check = [False] * (n + 1)
    dp_check[0] = True
    for i in range(1, n + 1):
        for j in range(i):
            if dp_check[j] and s[j:i] in word_set:
                dp_check[i] = True
                break
    if not dp_check[n]:
        return []  # No solution possible, return empty list

    def find_sentences(start_index: int) -> list[str]:
        if start_index == n:  # Base case: Reached the end, return an empty string to build upon
            return [""]

        if start_index in memo:
            return memo[start_index]

        result_sentences = []
        for i in range(start_index, n):
            prefix = s[start_index: i + 1]
            if prefix in word_set:
                # Recursively get all possible sentences for the rest of the string
                suffix_sentences = find_sentences(i + 1)

                for suffix_sentence in suffix_sentences:
                    if suffix_sentence == "":  # If suffix is empty string, just add prefix
                        result_sentences.append(prefix)
                    else:  # Otherwise, combine prefix and suffix with a space
                        result_sentences.append(prefix + " " + suffix_sentence)

        memo[start_index] = result_sentences
        return result_sentences

    return find_sentences(0)