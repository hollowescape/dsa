# Arrow Matrix / Path Traversal (In-Place / O(1) Space)

# The term "Arrow Matrix" usually implies a matrix where each cell contains a direction (like an arrow) pointing to the next cell to visit. A path traversal then follows these arrows. The challenge with avoiding extra space is how to mark visited cells or determine if a cycle exists without a separate visited array.
#
# Problem Variants
# There are a few ways this problem can be framed:
#
# Detecting Cycles / Reaching End: Given a starting point and a matrix with directions (e.g., 'R', 'L', 'U', 'D' or 0, 1, 2, 3 for Right, Left, Up, Down), determine if a path leads out of bounds, enters a cycle, or reaches a specific target.
#
# Counting Visited Cells / Path Length: Count how many cells are visited before a cycle or out-of-bounds condition.
#
# Modifying Matrix (e.g., Marking Visited): If the problem allows, you can modify the matrix itself to mark visited cells. This is the most common way to achieve O(1) auxiliary space.
#
# Approach: In-Place Marking (Modifying the Matrix)
# If you are allowed to modify the input matrix, this is the go-to technique for O(1) space. You change the value of a cell after visiting it to indicate it's been processed.
#
# Common Marking Strategies:
#
# Change Cell Value: If the cell values are within a certain range, you can change them to a special marker value (e.g., -1, True, False, or a value outside the valid data range) that signifies "visited."
#
# Sign-flipping: If values are non-zero, you can negate them.
#
# Using Bitmasks: If cell values are integers, you can use one of their bits to store a "visited" flag without changing the original value significantly (this is more advanced and requires knowledge of bitwise operations).
#
# Let's assume a matrix with integer values where a negative value indicates a visited cell. The 'arrow' information is encoded in the original positive value (e.g., 1 for Right, 2 for Left, 3 for Up, 4 for Down).
#
# Algorithm Steps (Example: Counting Visited Cells, Detecting Cycles/Out of Bounds)
# Let matrix[row][col] store the direction. Assume:
#
# 1: Go Right (col + 1)
#
# 2: Go Left (col - 1)
#
# 3: Go Up (row - 1)
#
# 4: Go Down (row + 1)
#
# Initialize:
#
# count = 0
#
# current_row, current_col = start_row, start_col
#
# R, C = len(matrix), len(matrix[0])
#
# Loop for Traversal:
#
# While 0 <= current_row < R and 0 <= current_col < C:
#
# direction = matrix[current_row][current_col]
#
# Check for Cycle: If direction < 0 (meaning this cell has been visited), a cycle is detected. Return count (or True/False for cycle detection).
#
# Mark as Visited: matrix[current_row][current_col] = -direction (e.g., negate it, or change to a unique marker outside the valid direction range).
#
# count += 1
#
# Move to Next Cell based on abs(direction):
#
# If abs(direction) == 1: current_col += 1 (Right)
#
# If abs(direction) == 2: current_col -= 1 (Left)
#
# If abs(direction) == 3: current_row -= 1 (Up)
#
# If abs(direction) == 4: current_row += 1 (Down)
#
# Out of Bounds: If the loop terminates because current_row or current_col goes out of bounds, the path exited the matrix. Return count (or False for cycle detection).
#
# Code Example (Python)


def traverse_arrow_matrix(matrix: list[list[int]], start_row: int, start_col: int) -> tuple[int, str]:
    """
    Traverses an 'arrow matrix' in-place and counts visited cells.
    Assumes directions are 1=R, 2=L, 3=U, 4=D.
    Visited cells are marked by negating their original direction value.

    Returns: (number_of_visited_cells, "exited" or "cycled")
    """
    R = len(matrix)
    C = len(matrix[0])

    if not (0 <= start_row < R and 0 <= start_col < C):
        return 0, "start_out_of_bounds"

    current_row, current_col = start_row, start_col
    visited_count = 0

    while True:
        # Check if current position is out of bounds
        if not (0 <= current_row < R and 0 <= current_col < C):
            return visited_count, "exited"

        original_direction = matrix[current_row][current_col]

        # Check for cycle (if cell is already marked as visited)
        if original_direction < 0:
            return visited_count, "cycled"  # Already visited this cell in current traversal

        # Mark cell as visited by negating its value
        # This assumes original directions are positive.
        matrix[current_row][current_col] = -original_direction
        visited_count += 1

        # Determine next move based on absolute value of direction
        abs_direction = abs(original_direction)
        if abs_direction == 1:  # Right
            current_col += 1
        elif abs_direction == 2:  # Left
            current_col -= 1
        elif abs_direction == 3:  # Up
            current_row -= 1
        elif abs_direction == 4:  # Down
            current_row += 1
        else:
            # Handle invalid direction values if necessary
            return visited_count, "invalid_direction"