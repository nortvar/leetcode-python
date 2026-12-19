"""
LeetCode 4144. Sum of Subarray Extremum Ratios I
https://leetcode.com/problems/sum-of-subarray-extremum-ratios-i/
Contest: Biweekly Contest 198 (Q1)

Problem:
Given an integer array nums, return the sum of the extremum ratios (max / min)
across all non-empty contiguous subarrays.

Approach:
Iterate over all starting indices and expand the right boundary while maintaining
the running maximum and minimum values of the current subarray. Accumulate the
exact floating-point ratio cur_max / cur_min at each step.

Complexity:
- Time: O(n^2)
- Space: O(1)
"""

class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        n = len(nums)
        summ = 0
        for i in range(n):
            cur_max = nums[i]
            cur_min = nums[i]
            for r in range(i, n):
                cur_max = max(cur_max, nums[r])
                cur_min = min(cur_min, nums[r])
                summ += cur_max / cur_min
        return summ
