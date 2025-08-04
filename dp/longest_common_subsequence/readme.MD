# Alright, let's dive into Longest Common Subsequence (LCS) and its variations, specifically Longest Common Substring.

Longest Common Subsequence (LCS)
Problem Description
Given two sequences, find the length of their longest common subsequence. A subsequence is a sequence that can be derived from another sequence by deleting some or no elements without changing the order of the remaining elements.

For example, "ACE" is a subsequence of "ABCDE".

Input: Two strings, text1 and text2.
Output: The length of their longest common subsequence.

Constraints:

1
le
texttext1.length,
texttext2.length
le1000

text1 and text2 consist of lowercase English characters.

Analysis of the Problem
The problem asks for the longest common subsequence. The key here is "subsequence," meaning characters don't have to be contiguous. This immediately suggests a dynamic programming approach because:

Optimal Substructure: The LCS of two strings can be built from the LCS of their prefixes.

Overlapping Subproblems: When computing the LCS, the same subproblems (LCS of smaller prefixes) will be encountered multiple times.

Let dp[i][j] be the length of the LCS of text1[0...i-1] and text2[0...j-1].

Goal: Find dp[len(text1)][len(text2)].

Base Cases:

dp[0][j] = 0 for all j (LCS of an empty string and any prefix of text2 is 0).

dp[i][0] = 0 for all i (LCS of any prefix of text1 and an empty string is 0).

Recurrence Relation:

If text1[i-1] == text2[j-1] (current characters match):
The matching character can be part of the LCS. So, we add 1 to the LCS of the preceding prefixes.
dp[i][j] = 1 + dp[i-1][j-1]

If text1[i-1] != text2[j-1] (current characters don't match):
The current characters cannot both be part of the LCS. We must take the maximum of two possibilities:

Don't include text1[i-1]: dp[i-1][j] (LCS of text1[0...i-2] and text2[0...j-1])

Don't include text2[j-1]: dp[i][j-1] (LCS of text1[0...i-1] and text2[0...j-2])
dp[i][j] = max(dp[i-1][j], dp[i][j-1])