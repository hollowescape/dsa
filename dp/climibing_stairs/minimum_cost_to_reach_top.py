# Problem Description
# You are given an integer array cost where cost[i] is the cost of i-th step on a staircase. Once you pay the cost, you can either climb one or two steps.
#
# You can either start from step 0 or step 1.
# Return the minimum cost to reach the top of the floor.
#
# Constraints:
#
# 2 <= cost.length <= 1000
#
# 0 <= cost[i] <= 999

# Intuition:
# We want to find the minimum cost to get to the "top". The "top" is conceptually one step beyond the last step in the cost array. If the cost array has N elements (indices 0 to N−1), then the "top" is at index N.
#
# To reach step i (and pay its cost), you must have come from either step i-1 or step i-2. The cost to reach step i is cost[i] plus the minimum cost to get to either i-1 or i-2.
#
# min_cost_to_reach_i = cost[i] + min(min_cost_to_reach_i-1, min_cost_to_reach_i-2)
#
# The crucial part is the final step. After the loop calculates the minimum costs to reach all actual stairs, the minimum cost to reach the "top" is the minimum of min_cost_to_reach_N-1 and min_cost_to_reach_N-2, because from either of these, you can take a final jump off the stairs to the top, without incurring a cost for step N itself.
#
# Algorithm Steps:
#
# Get n = len(cost).
#
# Base Cases: n is guaranteed to be at least 2.
#
# prev2_cost = cost[0] (Min cost to reach step 0).
#
# prev1_cost = cost[1] (Min cost to reach step 1).
#
# Iterate: Loop from i = 2 up to n-1 (inclusive).
#
# current_cost = cost[i] + min(prev1_cost, prev2_cost): Calculate the minimum cost to reach and land on the current step i.
#
# prev2_cost = prev1_cost: Update prev2_cost to hold the value that prev1_cost had (which was dp[i-1]).
#
# prev1_cost = current_cost: Update prev1_cost to hold the newly calculated current_cost (dp[i]).
#
# Final Result: After the loop, prev1_cost will contain the minimum cost to reach cost[n-1] and prev2_cost will contain the minimum cost to reach cost[n-2]. The minimum cost to reach the top is the minimum of these two values.
#
# 4. Complexity Analysis (Min Cost Climbing Stairs)
# Time Complexity: O(n)
#
# A single loop iterates n-2 times. Operations inside the loop are constant time.
#
# Space Complexity: O(1)
#
# Only a few variables are used, independent of n


def min_cost_climbing_stairs(cost: list[int]) -> int:
    """
    Calculates the minimum cost to reach the top of the staircase,
    where cost[i] is the cost of the i-th step.
    You can start from step 0 or step 1 and climb 1 or 2 steps.

    Args:
        cost: A list of integers where cost[i] is the cost of the i-th step.

    Returns:
        The minimum cost to reach the top of the floor.
    """
    n = len(cost)

    # Base cases (already handled by constraint n >= 2, but good to think about)
    # If n == 0: return 0
    # If n == 1: return cost[0]

    # prev2_cost: Minimum cost to reach step i-2
    # prev1_cost: Minimum cost to reach step i-1

    # For i=0, the cost to reach it is cost[0] (starting there)
    prev2_cost = cost[0]
    # For i=1, the cost to reach it is cost[1] (starting there)
    prev1_cost = cost[1]

    # Iterate from the 3rd step (index 2) up to the last step (index n-1)
    for i in range(2, n):
        # The minimum cost to reach the current step 'i'
        # is the cost of step 'i' itself plus the minimum cost
        # to reach either step 'i-1' or 'i-2'.
        current_cost = cost[i] + min(prev1_cost, prev2_cost)

        # Update for the next iteration:
        # The cost that was for 'i-1' now becomes the cost for 'i-2'
        prev2_cost = prev1_cost
        # The 'current_cost' (for step 'i') now becomes the cost for 'i-1'
        prev1_cost = current_cost

    # The final answer is the minimum of the cost to reach the last two steps.
    # From either of these, you can take a final jump to the "top" (beyond the array)
    # without incurring an additional step cost.
    return min(prev1_cost, prev2_cost)

