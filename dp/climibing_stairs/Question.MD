# Climbing Stairs

## Problem: Climbing Stairs (Classic)

### Problem Description

You are climbing a staircase. It takes `n` steps to reach the top.
Each time you can either climb `1` or `2` steps. In how many distinct ways can you climb to the top?

**Constraints:**
* $1 \le n \le 45$ (This constraint hints that an $O(N)$ or $O(logN)$ solution is expected, as $O(2^N)$ would be too slow.)

---

### 1. Analysis of the Problem

We need to find the number of distinct ways to reach the `n`-th step.
Let's analyze small values of `n`:

* **n = 1:**
    * Ways: `[1]`
    * Total: 1 way
* **n = 2:**
    * Ways: `[1, 1]`, `[2]`
    * Total: 2 ways
* **n = 3:**
    * To reach step 3, you could have:
        * Taken 1 step from step 2 (`[..., 1]`)
        * Taken 2 steps from step 1 (`[..., 2]`)
    * Ways: `[1, 1, 1]`, `[1, 2]`, `[2, 1]`
    * Total: 3 ways
* **n = 4:**
    * To reach step 4:
        * From step 3 (took 1 step): `[1, 1, 1, 1]`, `[1, 2, 1]`, `[2, 1, 1]`
        * From step 2 (took 2 steps): `[1, 1, 2]`, `[2, 2]`
    * Total: 5 ways

Notice the pattern:
$F(1)=1$
$F(2)=2$
$F(3)=3$
$F(4)=5$

This looks very similar to the Fibonacci sequence!
To reach step `n`, you must have come from either step `n-1` (by taking 1 step) or step `n-2` (by taking 2 steps).
Therefore, the total number of ways to reach step `n` is the sum of ways to reach step `n-1` and ways to reach step `n-2`.
$Ways(n) = Ways(n-1) + Ways(n-2)$

This confirms the problem has **Optimal Substructure** and **Overlapping Subproblems**, making it a perfect candidate for Dynamic Programming.

---

### 2. Brainstorming Approaches

Since the recurrence relation is identical to Fibonacci, the approaches will be similar.

#### A. Brute-Force Recursion

**Logic:** Directly implement the recurrence relation `Ways(n) = Ways(n-1) + Ways(n-2)` with base cases.

```python
def climb_stairs_recursive_brute_force(n: int) -> int:
    if n == 0:  # Base case: 0 steps, 1 way (do nothing) - useful for understanding from top down
        return 1
    if n < 0:   # Invalid path
        return 0
    
    return climb_stairs_recursive_brute_force(n - 1) + \
           climb_stairs_recursive_brute_force(n - 2)