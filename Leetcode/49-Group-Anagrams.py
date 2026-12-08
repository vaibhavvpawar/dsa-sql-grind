"""
LeetCode 49: Group Anagrams
https://leetcode.com/problems/group-anagrams/

Problem:
Given an array of strings strs, group the anagrams together. Return the answer in any order.

Examples:
- Input: ["eat","tea","tan","ate","nat","bat"]
  Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
- Input: [""] -> [[""]]
- Input: ["a"] -> [["a"]]

Constraints:
- 1 <= strs.length <= 10^4
- 0 <= strs[i].length <= 100
- strs[i] consists of lowercase English letters

Key Insight: Anagrams share the same character frequency.
Common approaches use a hash map where the key is either:
- Sorted version of the string
- Character count signature (e.g., "aab" -> "2#1#0#...")

Difficulty: Medium
"""

from typing import List
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        TODO: Implement Group Anagrams solution

        Approach 1 (Sort + Hash Map): O(n * k log k) time, O(n * k) space
        Approach 2 (Character Count + Hash Map): O(n * k) time, O(n * k) space

        Where n = len(strs), k = max length of string

        Expected: O(n * k) time, O(n * k) space
        """
        # TODO: Your implementation here
        str_map = {}
        for s in strs:
            key_s = ''.join(sorted(s))

            if key_s not in str_map:
                str_map[key_s] = []

            str_map[key_s].append(s)

        return list(str_map.values())


if __name__ == "__main__":
    solution = Solution()

    # Test 1
    strs1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
    result1 = solution.groupAnagrams(strs1)
    print(f"Test 1: {result1}")
    # Expected: [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]] (order may vary)

    # Test 2
    strs2 = [""]
    result2 = solution.groupAnagrams(strs2)
    print(f"Test 2: {result2} (expected: [['']])")

    # Test 3
    strs3 = ["a"]
    result3 = solution.groupAnagrams(strs3)
    print(f"Test 3: {result3} (expected: [['a']])")