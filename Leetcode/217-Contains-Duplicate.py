"""
LeetCode 217: Contains Duplicate
https://leetcode.com/problems/contains-duplicate/

Problem:
Given an integer array nums, return true if any value appears at least twice in the array,
and return false if every element is distinct.

Examples:
- nums = [1,2,3,1] -> true
- nums = [1,2,3,4] -> false
- nums = [1,1,1,3,3,4,3,2,4,2] -> true

Constraints:
- 1 <= nums.length <= 10^5
- -10^9 <= nums[i] <= 10^9

Tags: Array, Hash Table, Sorting
Difficulty: Easy
"""

from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        """
        TODO: Implement Contains Duplicate solution

        Approach 1 (Hash Set): O(n) time, O(n) space
        Approach 2 (Sorting): O(n log n) time, O(1) space (if in-place)
        Approach 3 (Bit manipulation): Only for small integer ranges

        Expected: O(n) time, O(n) space
        """
        # TODO: Your implementation here
        pass


if __name__ == "__main__":
    solution = Solution()

    # Test 1
    nums1 = [1, 2, 3, 1]
    result1 = solution.containsDuplicate(nums1)
    print(f"Test 1: {result1} (expected: True)")

    # Test 2
    nums2 = [1, 2, 3, 4]
    result2 = solution.containsDuplicate(nums2)
    print(f"Test 2: {result2} (expected: False)")

    # Test 3
    nums3 = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]
    result3 = solution.containsDuplicate(nums3)
    print(f"Test 3: {result3} (expected: True)")