def climb_stairs(n: int) -> int:
    """
    Calculates the number of distinct ways to climb to the top of a staircase
    taking either 1 or 2 steps at a time, using space-optimized Dynamic Programming.

    Args:
        n: The total number of steps to reach the top.

    Returns:
        The number of distinct ways to climb to the top.
    """
    if n <= 2:
        return n  # Base cases: 1 step -> 1 way; 2 steps -> 2 ways

    # Initialize variables for ways to reach step (i-2) and (i-1)
    # Based on: ways_to_reach_1_step = 1, ways_to_reach_2_steps = 2
    ways_to_prev_2_steps = 1  # Represents ways to reach step (i-2)
    ways_to_prev_1_step = 2  # Represents ways to reach step (i-1)

    # Iterate from the 3rd step up to the nth step
    for i in range(3, n + 1):
        # The number of ways to reach the current step (i)
        # is the sum of ways to reach step (i-1) and step (i-2)
        current_ways = ways_to_prev_1_step + ways_to_prev_2_steps

        # Update for the next iteration:
        # The previous 'ways_to_prev_1_step' becomes the new 'ways_to_prev_2_steps'
        ways_to_prev_2_steps = ways_to_prev_1_step
        # The 'current_ways' becomes the new 'ways_to_prev_1_step'
        ways_to_prev_1_step = current_ways

    # After the loop, ways_to_prev_1_step holds the total ways to reach step n
    return ways_to_prev_1_step


# Complexity Analysis
# Time Complexity: O(n)
#
# We perform a single loop that runs n-2 times (from i=3 to n). Each operation inside the loop is constant time.
#
# Space Complexity: O(1)
#
# We use a fixed number of variables (n, ways_to_prev_2_steps, ways_to_prev_1_step, current_ways), irrespective of the input n.