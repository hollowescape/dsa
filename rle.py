# Run-Length Encoding (RLE) 🏃‍♀️💨
# RLE is a form of lossless data compression that works by storing consecutive, identical data values as a single data value and count, rather than as original individual runs. It's particularly effective for data that contains long sequences of the same character or byte.
#
# How RLE Works
# Instead of storing AAAAABBBCCDAA, RLE would encode it as 5A3B2C1D2A.
#
# The general principle is:
#
# Find a "run" of identical characters.
#
# Record the count of that run.
#
# Record the character itself.
#
# Use Cases for RLE
# RLE is often used in:
#
# Image Compression: Especially for images with large areas of uniform color (e.g., old-school bitmap images, faxes).
#
# Icon Files: Where simple patterns and solid colors are common.
#
# Simple Data Streams: When repetitive data is expected.
#
# It's not effective for data with high variability, like text documents or complex photographs, as it might actually increase the data size if no long runs are present (e.g., ABCDE might become 1A1B1C1D1E, which is longer than the original).
#
# Encoding and Decoding RLE
# Encoding Algorithm
# Initialize an empty encoded string/list.
#
# Start at the beginning of the input string.
#
# For each character:
#
# Count how many times it repeats consecutively.
#
# Append the count and the character to the encoded result.
#
# Move the pointer past this run to the next unique character.
#
# Repeat until the end of the input string is reached.
#
# Example: s = "AAABBC"
#
# A: Repeats 3 times. Encoded: "3A"
#
# B: Repeats 2 times. Encoded: "3A2B"
#
# C: Repeats 1 time. Encoded: "3A2B1C"
#
# Decoding Algorithm
# Initialize an empty decoded string.
#
# Iterate through the encoded string.
#
# When a number is encountered:
#
# Read the number (this is the count).
#
# The next character is the data_value.
#
# Append data_value to the decoded string count times.
#
# Repeat until the end of the encoded string.
#
# Example: s = "3A2B1C"
#
# 3A: Append 'A' 3 times. Decoded: "AAA"
#
# 2B: Append 'B' 2 times. Decoded: "AAABB"
#
# 1C: Append 'C' 1 time. Decoded: "AAABBC"

def run_length_encode(s: str) -> str:
    if not s:
        return ""

    encoded_string = []
    i = 0
    n = len(s)

    while i < n:
        current_char = s[i]
        count = 0
        j = i  # Inner pointer to count consecutive characters

        while j < n and s[j] == current_char:
            count += 1
            j += 1

        encoded_string.append(str(count))
        encoded_string.append(current_char)

        i = j  # Move main pointer to the start of the next run

    return "".join(encoded_string)

# Complexity Analysis (Encoder)
# Time Complexity: O(N), where N is the length of the input string. We iterate through the string with the outer while i < n loop, and the inner while j < n loop effectively just advances j across each character once over the entire execution.
#
# Space Complexity: O(N) in the worst case (e.g., "ABCDE"), where the encoded string is twice the length of the original. O(1) if we ignore the space for the output string.


def run_length_decode(s: str) -> str:
    if not s:
        return ""

    decoded_string = []
    i = 0
    n = len(s)

    while i < n:
        count_str = []
        # Read the count (can be multi-digit)
        while i < n and s[i].isdigit():
            count_str.append(s[i])
            i += 1

        if not count_str:
            # This handles cases where format might be off (e.g., "A" instead of "1A")
            # Or if it's the last char and no count. For strict RLE, this shouldn't happen.
            # For robustness, you might handle error or assume count of 1.
            # For this typical implementation, assume valid RLE format.
            # Or it might mean the string ended abruptly without a char for the last count.
            break

        count = int("".join(count_str))

        # The character to repeat is after the count
        if i < n:
            char_to_repeat = s[i]
            decoded_string.append(char_to_repeat * count)
            i += 1  # Move past the character
        else:
            # Malformed encoding, count without a character
            break

    return "".join(decoded_string)