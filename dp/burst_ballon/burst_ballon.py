# Burst Balloons: A bit trickier, involves thinking about subproblems.

# The "Burst Balloons" problem is a classic dynamic programming problem that involves maximizing points by strategically bursting balloons. It's trickier than standard DP problems because the act of bursting a balloon changes the adjacent elements, which affects future choices.
#
# Problem Description
# You are given n balloons, indexed from 0 to n-1. Each balloon has a number written on it. If you burst balloon i, you will get nums[i-1] * nums[i] * nums[i+1] coins. If i-1 or i+1 goes out of bounds of the array, then treat it as if there is a balloon with a value of 1 at that boundary. Your goal is to burst all balloons. Return the maximum coins you can collect.
#
# Input:
#
# nums: A list of integers representing the numbers on the balloons.
#
# Output: The maximum coins you can collect.
#
# Constraints:
#
# n == nums.length
#
# 1
# len
# le500
#
# 0
# le
# textnums[i]
# le100
#
# Why is this Tricky? (Initial Thought Process and Why it Fails)
# The trickiness lies in the dependency of subproblems. If you burst a balloon, its neighbors become new neighbors to each other. This means the problem structure changes with each burst. A greedy approach (e.g., always bursting the smallest or largest balloon) won't work because a small balloon might be critical as a multiplier for two large neighbors, and bursting it prematurely could reduce the overall sum.
#
# Consider this: if we try to solve it by thinking about which balloon to burst first, it's hard. Bursting nums[i] affects nums[i-1] and nums[i+1] becoming neighbors. The subproblems (nums[0...i-1]) and (nums[i+1...n-1]) are not independent because nums[i-1] and nums[i+1] (which define the boundaries of these subproblems) contribute to the value when nums[i] is burst.
#
# The key insight is to reverse the thinking: instead of which balloon to burst first, think about which balloon to burst last.

# Analysis of the Problem (Reversed Thinking)
# If we consider nums[k] as the last balloon to be burst in a subarray nums[i...j], then:
#
# When nums[k] is burst, all other balloons in nums[i...j] must have already been burst.
#
# At the moment nums[k] is burst, its immediate neighbors will be nums[i-1] (the virtual balloon to the left of the original subarray) and nums[j+1] (the virtual balloon to the right of the original subarray).
#
# The coins obtained from bursting nums[k] at this point will be nums[i-1] * nums[k] * nums[j+1].
#
# After nums[k] is burst, the problem effectively splits into two independent subproblems:
#
# Maximizing coins from nums[i...k-1] (with nums[i-1] and nums[k] as virtual neighbors).
#
# Maximizing coins from nums[k+1...j] (with nums[k] and nums[j+1] as virtual neighbors).
#
# This structure, where the "last" operation cleanly splits the problem into independent subproblems, is a hallmark of dynamic programming.
#
# Preprocessing:
# To handle the boundary conditions (nums[-1] and nums[n]), it's beneficial to pad the original nums array with 1s at both ends.
# Let the new array be balloons, where balloons[0] = 1, balloons[n+1] = 1, and balloons[i] for 1 <= i <= n are the original nums[i-1] values.
# Now, if we burst balloons[k] (which corresponds to nums[k-1]), its neighbors are balloons[k-1] and balloons[k+1].
#
# Let dp[i][j] be the maximum coins obtained by bursting all balloons strictly between balloons[i] and balloons[j]. This means balloons[i] and balloons[j] are the unburst "walls" for the subarray balloons[i+1...j-1].
#
# Goal: Find dp[0][n+1]. (Burst all balloons between the initial virtual 1s).
#
# Base Cases:
#
# If j = i + 1, there are no balloons strictly between balloons[i] and balloons[j]. So, dp[i][j] = 0.
#
# Recurrence Relation: To calculate dp[i][j], we iterate through all possible balloons k such that i < k < j. We assume balloons[k] is the last balloon to be burst in the subarray balloons[i+1...j-1].
#
# When balloons[k] is burst last, we get balloons[i] * balloons[k] * balloons[j] coins.
#
# Then, we need to add the maximum coins from bursting the balloons to its left (dp[i][k]) and the maximum coins from bursting balloons to its right (dp[k][j]).
#
# dp[i][j] = max(dp[i][j], balloons[i] * balloons[k] * balloons[j] + dp[i][k] + dp[k][j]) for all i < k < j.
#
# The order of computation should be based on the length of the subarrays (or the "gap" j - i). We start with small gaps and build up to larger ones

# Detailed Explanation of the Optimal Approach (Burst Balloons - Tabulation / Bottom-Up)
# Intuition: We will build up our dp table for dp[i][j] (max coins from bursting balloons strictly between balloons[i] and balloons[j]). We start with small "gaps" (subarrays of length 1, then 2, etc.) and gradually increase the gap size.
#
# Algorithm Steps:
#
# Preprocessing: Create a new balloons array by adding 1 at the beginning and end of the original nums array. Let N = len(balloons).
#
# DP Table Initialization: Create a 2D dp table of size N x N, initialized to all zeros. dp[i][j] will store the maximum coins for bursting balloons between balloons[i] and balloons[j].
#
# Iterate by "Gap" Length:
#
# Loop length from 2 to N (This length refers to j - i, the span between the virtual walls). A length of 2 means i and j are adjacent, so i+1 is j, and there's 0 balloon between them.
#
# Inside this loop, iterate i from 0 to N - length (This defines the starting left wall index).
#
# Calculate j = i + length (This defines the right wall index).
#
# Iterate by "Last Burst Balloon" (k):
#
# Loop k from i + 1 to j - 1 (This k is the index of the balloon considered to be the last one burst in the subarray balloons[i+1...j-1]).
#
# Calculate the coins for this specific k as the last burst:
# current_total = balloons[i] * balloons[k] * balloons[j] (coins from bursting balloons[k])
# current_total += dp[i][k] (max coins from left subproblem: balloons[i+1...k-1])
# current_total += dp[k][j] (max coins from right subproblem: balloons[k+1...j-1])
#
# Update dp[i][j] with the maximum found so far for this (i, j) pair:
# dp[i][j] = max(dp[i][j], current_total)
#
# The final result is dp[0][N-1].
#
# Complexity Analysis (Burst Balloons)
# Time Complexity: O(N
# 3
#  ). There are O(N
# 2
#  ) states (i, j). For each state, we iterate O(N) times for k.
#
# Space Complexity: O(N
# 2
#  ) for the dp table.

def maxCoins(nums: list[int]) -> int:
    n = len(nums)

    # 1. Add virtual balloons with value 1 at both ends
    # This simplifies boundary conditions: balloons[0] and balloons[n+1] are virtual walls
    balloons = [1] + nums + [1]

    # N is the size of the new 'balloons' array
    N = len(balloons)

    # 2. dp[i][j] stores the maximum coins obtained by bursting all balloons
    #    STRICTLY BETWEEN balloons[i] and balloons[j].
    #    balloons[i] and balloons[j] themselves are NOT burst.
    dp = [[0] * N for _ in range(N)]

    # 3. Iterate by 'length' of the subarray (or 'gap' between i and j)
    #    Length starts from 2 because if length is 0 or 1, there are no balloons
    #    strictly between i and j to burst (i.e., j = i+1 or j = i)
    for length in range(2, N):  # length = j - i
        # 4. Iterate 'i' (left wall index)
        #    i goes from 0 up to N - length
        for i in range(N - length):
            # 5. Calculate 'j' (right wall index)
            j = i + length

            # 6. Iterate 'k' (index of the last balloon to burst in the subarray)
            #    k must be strictly between i and j
            for k in range(i + 1, j):
                # Calculate coins if balloons[k] is the last to burst between i and j
                # coins from bursting balloons[k] = balloons[i] * balloons[k] * balloons[j]
                # Plus, coins from left subproblem (balloons between i and k) = dp[i][k]
                # Plus, coins from right subproblem (balloons between k and j) = dp[k][j]
                current_total = balloons[i] * balloons[k] * balloons[j] + dp[i][k] + dp[k][j]

                # Update dp[i][j] with the maximum value found
                dp[i][j] = max(dp[i][j], current_total)

    # The final answer is dp[0][N-1], which means bursting all original balloons
    # between the two virtual '1's at the ends.
    return dp[0][N - 1]