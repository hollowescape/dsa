def fib(n: int) -> int:
    """
    Calculates the n-th Fibonacci number using space-optimized Dynamic Programming (Tabulation).

    The Fibonacci sequence is defined as:
    F(0) = 0
    F(1) = 1
    F(n) = F(n-1) + F(n-2) for n > 1

    Args:
        n: The index of the Fibonacci number to calculate. Must be non-negative.

    Returns:
        The n-th Fibonacci number.
    """
    # Handle base cases: F(0) = 0, F(1) = 1
    if n <= 1:
        return n

    # Initialize variables for F(0) and F(1)
    # fib_minus_2 will store F(i-2)
    # fib_minus_1 will store F(i-1)
    fib_minus_2 = 0
    fib_minus_1 = 1

    # Iterate from i = 2 up to n (inclusive) to calculate F(i)
    for _ in range(2, n + 1):
        # Calculate the current Fibonacci number
        current_fib = fib_minus_1 + fib_minus_2

        # Shift values for the next iteration:
        # The previous F(i-1) becomes the new F(i-2)
        fib_minus_2 = fib_minus_1
        # The current F(i) becomes the new F(i-1)
        fib_minus_1 = current_fib

    # After the loop, fib_minus_1 holds F(n)
    return fib_minus_1

#  Complexity Analysis
# Time Complexity: O(n)
#
# The algorithm performs a single for loop that iterates n-1 times (from i=2 to n). Each operation inside the loop (addition, assignments) takes constant time. Thus, the total time complexity is directly proportional to n.
#
# Space Complexity: O(1)
#
# The algorithm uses a fixed number of variables (n, fib_minus_2, fib_minus_1, current_fib) regardless of the input n. No additional data structures whose size grows with n are utilized. This makes it the most space-efficient solution.