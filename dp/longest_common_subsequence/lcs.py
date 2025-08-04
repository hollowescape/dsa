# The problem asks for the longest common subsequence. The key here is "subsequence," meaning characters don't have to be contiguous. This immediately suggests a dynamic programming approach because:
#
# Optimal Substructure: The LCS of two strings can be built from the LCS of their prefixes.
#
# Overlapping Subproblems: When computing the LCS, the same subproblems (LCS of smaller prefixes) will be encountered multiple times.
#
# Let dp[i][j] be the length of the LCS of text1[0...i-1] and text2[0...j-1].
#
# Goal: Find dp[len(text1)][len(text2)].
#
# Base Cases:
#
# dp[0][j] = 0 for all j (LCS of an empty string and any prefix of text2 is 0).
#
# dp[i][0] = 0 for all i (LCS of any prefix of text1 and an empty string is 0).
#
# Recurrence Relation:
#
# If text1[i-1] == text2[j-1] (current characters match):
# The matching character can be part of the LCS. So, we add 1 to the LCS of the preceding prefixes.
# dp[i][j] = 1 + dp[i-1][j-1]
#
# If text1[i-1] != text2[j-1] (current characters don't match):
# The current characters cannot both be part of the LCS. We must take the maximum of two possibilities:
#
# Don't include text1[i-1]: dp[i-1][j] (LCS of text1[0...i-2] and text2[0...j-1])
#
# Don't include text2[j-1]: dp[i][j-1] (LCS of text1[0...i-1] and text2[0...j-2])
# dp[i][j] = max(dp[i-1][j], dp[i][j-1])

def longestCommonSubsequence(text1: str, text2: str) -> int:
    m = len(text1)
    n = len(text2)

    # dp[i][j] stores the length of the LCS of text1[0...i-1] and text2[0...j-1]
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Fill the DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                # Characters match, extend the LCS from dp[i-1][j-1]
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                # Characters don't match, take the maximum from skipping either character
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]