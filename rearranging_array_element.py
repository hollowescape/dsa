# Rearranging Arrays: Positive/Negative Alternation (Order Matters & In-Place)
# When relative order matters and you need to perform the rearrangement in-place, the core challenge is that moving an element to its desired alternating position often displaces another element, and that displaced element might also need its relative order preserved. Simple swaps break this relative order.
#
# The Challenge: Maintaining Relative Order In-Place
# Consider an array like [1, 2, -3, 4, -5, 6]. If we want [1, -3, 2, -5, 4, 6], notice how 2 moves past -3, but it must still be before 4 and 6. This makes direct swapping problematic.
#
# The common strategy involves:
#
# Finding Misplaced Elements: Identifying an element that is in the "wrong" alternating slot.
#
# Finding Its Correct Partner: Locating an element of the opposite sign that should occupy the current element's spot.
#
# Rotating a Subarray: Instead of a simple swap, you perform a rotation or shift of a subarray to bring the "correct" partner to the current spot while maintaining the relative order of the elements involved in the shift.
#
# Algorithm Approach (Using Rotations)
# Let's aim for a pattern like [Positive, Negative, Positive, Negative, ...]. We'll process the array from left to right.
#
# Initialize wrong_index = -1: This variable will store the first index where an element is "out of place" according to our desired alternating pattern.
#
# Iterate Through the Array: For each i from 0 to n-1:
#
# Identify wrong_index:
#
# If wrong_index == -1: This means we haven't found any out-of-place element yet. Check if nums[i] is misplaced:
#
# If i is even and nums[i] is negative (should be positive).
#
# If i is odd and nums[i] is positive (should be negative).
#
# If either of these conditions is true, set wrong_index = i.
#
# Correct Misplacement (if wrong_index is found):
#
# If wrong_index != -1: We have found a misplaced element. Now we need to find an element to swap/rotate with.
#
# Find the correct_element_index:
#
# If nums[wrong_index] is negative (and should be positive at wrong_index): Look for the next positive number starting from i+1. Let its index be correct_element_index.
#
# If nums[wrong_index] is positive (and should be negative at wrong_index): Look for the next negative number starting from i+1. Let its index be correct_element_index.
#
# Perform Rotation: If correct_element_index is found:
#
# Rotate the subarray nums[wrong_index ... correct_element_index]. This means moving nums[correct_element_index] to nums[wrong_index], and shifting all elements from nums[wrong_index] to nums[correct_element_index-1] one position to the right.
#
# After rotation, update wrong_index. The element that was at wrong_index (now shifted) is still potentially misplaced, or the next wrong_index depends on how many elements were rotated.
#
# A simpler way to update wrong_index is wrong_index += 2 (if we moved the correct element into wrong_index and that element is of the correct sign for its new position wrong_index+1). This logic becomes very tricky.
#
# Helper Function: Rotate Right (Subarray)
# To implement the rotation, you'll typically need a helper function.
# rotate_right(arr, start_idx, end_idx):
#
# Store arr[end_idx] (the element to move to start_idx).
#
# Shift elements arr[start_idx] to arr[end_idx-1] one position to the right.
#
# Place the stored element at arr[start_idx].



def rotate_right(arr: list[int], start_idx: int, end_idx: int):
    """
    Rotates the subarray arr[start_idx...end_idx] to the right by one position.
    Example: [A, B, C, D] -> rotate_right(arr, 0, 3) -> [D, A, B, C]
    """
    if start_idx >= end_idx:
        return

    temp = arr[end_idx]
    for k in range(end_idx, start_idx, -1):
        arr[k] = arr[k - 1]
    arr[start_idx] = temp


def rearrange_alternating_in_place_order_preserved(nums: list[int]) -> list[int]:
    n = len(nums)

    # wrong_idx: the first index where an element is out of place
    # (e.g., positive at even index, negative at odd index for a positive-negative start)
    wrong_idx = -1

    # Iterate through the array
    for i in range(n):
        # Determine if current element `nums[i]` is misplaced based on its parity and sign
        # Aim: Even index -> Positive, Odd index -> Negative

        is_misplaced = False
        if (i % 2 == 0 and nums[i] < 0):  # Even index, but has a negative number (should be positive)
            is_misplaced = True
        elif (i % 2 != 0 and nums[i] >= 0):  # Odd index, but has a positive number (should be negative)
            is_misplaced = True

        if wrong_idx == -1:
            # If no misplaced element found yet, check current
            if is_misplaced:
                wrong_idx = i
        else:
            # If a misplaced element is already found at wrong_idx,
            # we need to find a suitable element (opposite sign) from current position 'i' onwards

            # Check if nums[i] is the correct type to resolve the misplacement at wrong_idx
            # If nums[wrong_idx] is negative (and needs a positive): we look for a positive at 'i'
            # If nums[wrong_idx] is positive (and needs a negative): we look for a negative at 'i'

            # Condition to resolve: signs are opposite AND nums[i] is the 'correct' sign for wrong_idx's pattern
            # i.e., if wrong_idx is even, nums[i] must be positive to swap; if wrong_idx is odd, nums[i] must be negative.

            if (nums[wrong_idx] < 0 and nums[i] >= 0) or \
                    (nums[wrong_idx] >= 0 and nums[i] < 0):

                # Found the element to correct the misplaced element at wrong_idx
                # Perform rotation to bring nums[i] to wrong_idx, shifting others.
                # This maintains relative order for elements between wrong_idx and i.

                # The element at `i` is the one we want to move to `wrong_idx`.
                rotate_right(nums, wrong_idx, i)

                # After rotation, nums[wrong_idx] is now the correct sign.
                # The element that was at wrong_idx is now at wrong_idx + 1.
                # Since we inserted an element, the next position to check for misplacement is
                # 2 steps ahead of wrong_idx if the gap was filled correctly.
                # Or, if the rotated element itself caused a new misplacement,
                # wrong_idx could shift.

                # A key insight for updating wrong_idx after a rotation:
                # The element that was originally at `wrong_idx` moved to `wrong_idx + 1`.
                # If `wrong_idx + 2` is still within bounds and `wrong_idx + 1` is not the end of the array,
                # then `wrong_idx` should update.

                if abs(wrong_idx - i) >= 2:  # If rotation involved more than 2 elements
                    wrong_idx += 2  # Move to the next potential misplaced spot
                else:  # Only 2 elements involved or 1 (i.e., wrong_idx and i are adjacent)
                    wrong_idx = -1  # Reset, look for next misplaced from i+1

    return nums