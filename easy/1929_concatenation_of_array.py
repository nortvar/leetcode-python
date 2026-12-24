"""
LeetCode 1929. Concatenation of Array
https://leetcode.com/problems/concatenation-of-array/

Problem:
Given an integer array nums of length n, return an array of length 2n formed
by concatenating nums with itself.

Approach:
Concatenate the list with itself using Python's list multiplication operator.

Complexity:
- Time: O(n)
- Space: O(n)
"""

class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        return nums * 2
