"""
LeetCode 1: Two Sum
https://leetcode.com/problems/two-sum/

Problem:
Given an array of integers nums and an integer target, return indices of the two numbers
such that they add up to target.

You may assume each input has exactly one solution, and you may not use the same element twice.
The answer can be returned in any order.

Examples:
- nums = [2,7,11,15], target = 9 -> [0,1]
- nums = [3,2,4], target = 6 -> [1,2]
- nums = [3,3], target = 6 -> [0,1]

Constraints:
- 2 <= nums.length <= 10^4
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9
- Only one valid answer exists

Follow-up: Can you devise an algorithm with better than O(n²) time complexity?
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        TODO: Implement Two Sum solution

        Approach 1 (Brute Force): O(n²) - Check all pairs
        Approach 2 (Hash Map): O(n) - Single pass with hash map

        Expected: O(n) time, O(n) space
        """
        # TODO: Your implementation here
        num_map = {}

        for i, num in enumerate(nums):
            comp = target - num
            
            if comp in num_map:
                return [num_map[comp], i]

            num_map[num] = i


if __name__ == "__main__":
    # Test cases
    solution = Solution()

    # Test 1
    nums1 = [2, 7, 11, 15]
    target1 = 9
    result1 = solution.twoSum(nums1, target1)
    print(f"Test 1: {result1} (expected: [0, 1] or [1, 0])")

    # Test 2
    nums2 = [3, 2, 4]
    target2 = 6
    result2 = solution.twoSum(nums2, target2)
    print(f"Test 2: {result2} (expected: [1, 2] or [2, 1])")

    # Test 3
    nums3 = [3, 3]
    target3 = 6
    result3 = solution.twoSum(nums3, target3)
    print(f"Test 3: {result3} (expected: [0, 1] or [1, 0])")