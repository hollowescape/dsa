# Edit Distance (Levenshtein Distance)
# Edit Distance, often referred to as Levenshtein distance, is a metric for measuring the difference between two sequences. It's defined as the minimum number of single-character edits (insertions, deletions, or substitutions) required to change one word into the other.
#
# For example, the edit distance between "kitten" and "sitting" is 3:
#
# kitten
# to sitten (substitution of 's' for 'k')
#
# sitten
# to sittin (substitution of 'i' for 'e')
#
# sittin
# to sitting (insertion of 'g' at the end)

# Analysis of the Problem
# The Edit Distance problem exhibits classic properties that make dynamic programming an efficient solution:
#
# Optimal Substructure: The edit distance between two strings can be computed from the edit distances of their prefixes. For example, to find the edit distance of word1 and word2, you can combine the solutions for their smaller prefixes.
#
# Overlapping Subproblems: When computing the edit distance, the same subproblems (edit distances of smaller prefixes) are encountered and solved multiple times.
#
# Let word1 and word2 be the two input strings. We want to find the minimum operations to transform word1 into word2.
#
# Let dp[i][j] be the minimum number of operations required to transform the first i characters of word1 (i.e., word1[0...i-1]) into the first j characters of word2 (i.e., word2[0...j-1]).
#
# Goal: Find dp[len(word1)][len(word2)].
#
# Base Cases:
#
# dp[i][0] = i: To transform word1[0...i-1] (a string of length i) into an empty string, you need i deletions.
#
# dp[0][j] = j: To transform an empty string into word2[0...j-1] (a string of length j), you need j insertions.
#
# Recurrence Relation: For dp[i][j]:
#
# If word1[i-1] == word2[j-1] (characters match):
# No operation is needed for these characters. The cost is simply the edit distance of the prefixes before these characters.
# dp[i][j] = dp[i-1][j-1]
#
# If word1[i-1] != word2[j-1] (characters don't match):
# We must perform an operation. We consider three possibilities and take the minimum cost among them:
#
# Insertion: Insert word2[j-1] into word1. This is equivalent to transforming word1[0...i-1] into word2[0...j-2] and then inserting word2[j-1]. Cost: 1 + dp[i][j-1]
#
# Deletion: Delete word1[i-1] from word1. This is equivalent to transforming word1[0...i-2] into word2[0...j-1] and then deleting word1[i-1]. Cost: 1 + dp[i-1][j]
#
# Substitution: Replace word1[i-1] with word2[j-1]. This is equivalent to transforming word1[0...i-2] into word2[0...j-2] and then substituting. Cost: 1 + dp[i-1][j-1]
#
# So, if characters don't match:
# dp[i][j] = 1 + min(dp[i][j-1], dp[i-1][j], dp[i-1][j-1])

# Detailed Explanation of the Optimal Approach (Edit Distance - Tabulation)
# Intuition: We construct a 2D table dp where dp[i][j] stores the minimum edit distance between word1's prefix of length i and word2's prefix of length j. We fill this table iteratively, building up solutions for longer prefixes from shorter ones.
#
# Algorithm Steps:
#
# Get lengths: m = len(word1), n = len(word2).
#
# Create a 2D dp array of size (m + 1) x (n + 1).
#
# Initialize Base Cases:
#
# Fill the first row: dp[0][j] = j for j from 0 to n. (Transforming an empty string to word2[0...j-1] requires j insertions).
#
# Fill the first column: dp[i][0] = i for i from 0 to m. (Transforming word1[0...i-1] to an empty string requires i deletions).
#
# Iterate i from 1 to m (inclusive), representing the current prefix length of word1.
#
# Inside, iterate j from 1 to n (inclusive), representing the current prefix length of word2.
#
# Inside the loops (for dp[i][j]):
#
# If word1[i-1] == word2[j-1] (characters match):
# The cost is the same as the cost of transforming word1[0...i-2] to word2[0...j-2].
# dp[i][j] = dp[i-1][j-1]
#
# Else (word1[i-1] != word2[j-1]):
# The cost is 1 (for the operation) plus the minimum of the three possibilities:
#
# dp[i][j-1] (cost of insertion of word2[j-1])
#
# dp[i-1][j] (cost of deletion of word1[i-1])
#
# dp[i-1][j-1] (cost of substitution of word1[i-1] with word2[j-1])
# dp[i][j] = 1 + min(dp[i][j-1], dp[i-1][j], dp[i-1][j-1])
#
# The final result is dp[m][n].
#
# Complexity Analysis (Edit Distance)
# Time Complexity: O(
# textlen(word1)
# times
# textlen(word2)). We fill an (m+1) x (n+1) DP table, and each cell takes constant time to compute.
#
# Space Complexity: O(
# textlen(word1)
# times
# textlen(word2)). For the 2D dp table.
#
# Space Optimization (O(min(M, N)))
# It's possible to optimize space to O(
# min(M,N)) because the current row dp[i] only depends on the previous row dp[i-1]. We can use only two rows (current and previous) or even one row if we iterate carefully. However, the 2D solution is generally clearer for understanding.

def minDistance(word1: str, word2: str) -> int:
    m = len(word1)
    n = len(word2)

    # dp[i][j] stores the minimum operations to transform word1[0...i-1] to word2[0...j-1]
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Initialize base cases
    # To transform word1[0...i-1] to empty string (word2 prefix of length 0), need i deletions
    for i in range(m + 1):
        dp[i][0] = i

    # To transform empty string (word1 prefix of length 0) to word2[0...j-1], need j insertions
    for j in range(n + 1):
        dp[0][j] = j

    # Fill the DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                # Characters match, no operation needed for this pair
                dp[i][j] = dp[i - 1][j - 1]
            else:
                # Characters don't match, consider min of 3 operations + 1 cost
                dp[i][j] = 1 + min(dp[i][j - 1],  # Insertion (from word1 to word2[0...j-2] + insert word2[j-1])
                                   dp[i - 1][j],  # Deletion (from word1[0...i-2] + delete word1[i-1])
                                   dp[i - 1][
                                       j - 1])  # Substitution (from word1[0...i-2] to word2[0...j-2] + substitute)

    return dp[m][n]

if __name__ == "__main__":
    minDistance("kitten", "sitten")
