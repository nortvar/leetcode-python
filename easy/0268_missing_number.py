"""
LeetCode 268. Missing Number
https://leetcode.com/problems/missing-number/

Problem:
Given an array nums containing n distinct numbers in the range [0, n], return the
only number in the range that is missing from the array.

Approach:
Compute the expected sum of all integers from 0 to n using Gauss's formula
n*(n+1) // 2 and subtract the actual sum of elements in nums.

Complexity:
- Time: O(n)
- Space: O(1)
"""

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        return n*(n+1)//2 - sum(nums)
