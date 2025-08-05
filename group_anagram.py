# Group Anagrams 🧩
# This problem extends the concept of anagrams. Instead of just checking two strings, you're given a list of strings and need to group all anagrams together.
#
# Problem: Group Anagrams
# Given an array of strings strs, group the anagrams together. You can return the answer in any order.
#
# Analysis
# The fundamental property of anagrams (same characters, same frequencies) is key here. We need a way to uniquely identify an "anagram family."
#
# A common canonical form for an anagram is its sorted version. For example, "eat", "tea", and "ate" all sort to "aet". This sorted form can serve as the key in a hash map.
#
# Approach: Hash Map with Sorted String as Key
# Algorithm Steps:
#
# Create an empty hash map (dictionary in Python), let's call it anagram_groups. The keys will be the sorted versions of strings, and the values will be lists of strings that are anagrams of each other.
#
# Iterate through each word in the input list strs:
#
# Sort the word to get its canonical_form (e.g., "eat" becomes "aet").
#
# Check if canonical_form exists as a key in anagram_groups:
#
# If it does, append the original word to the list associated with that key.
#
# If it doesn't, create a new entry in anagram_groups with canonical_form as the key and a new list containing word as the value.
#
# After iterating through all words, the values of anagram_groups will be the desired grouped anagrams. Extract these lists of strings and return them.
#
# Complexity:
#
# Time Complexity: O(N
# cdotK
# logK), where N is the number of strings in the input array, and K is the maximum length of a string. For each of the N strings, we perform a sort operation, which takes O(K
# logK) time.
#
# Space Complexity: O(N
# cdotK). In the worst case, all strings are unique anagrams, and we store all N strings, each of max length K, in the hash map's values. The keys also take space, but are at most K characters.


import collections


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # Use a defaultdict for convenience, it automatically creates an empty list
        # if a key is accessed for the first time.
        anagram_groups = collections.defaultdict(list)

        for word in strs:
            # Get the canonical form by sorting the characters of the word
            canonical_form = "".join(sorted(word))

            # Add the original word to the list corresponding to its canonical form
            anagram_groups[canonical_form].append(word)

        # The values of the defaultdict are the grouped anagrams
        return list(anagram_groups.values())