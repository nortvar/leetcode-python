"""
LeetCode 283. Move Zeroes
https://leetcode.com/problems/move-zeroes/

Problem:
Given an integer array nums, move all 0's to the end of it while maintaining
the relative order of the non-zero elements in-place.

Approach:
Use a two-pointer approach where left tracks the position for the next non-zero
element and right scans the array. Swap non-zero elements into the left position
and advance left.

Complexity:
- Time: O(n)
- Space: O(1)
"""

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        left = 0
        for right in range(len(nums)):
            if nums[right] != 0:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
