"""
1. Two Sum (Easy)
https://leetcode.com/problems/two-sum/

Problem:
Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

Explanation:
Here I looked for the needed number in a dictionary with indices, and if it was not there, I added it to the dictionary.
"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dict = {}
        answer = []

        for i in range(len(nums)):
            needed = target - nums[i]
            if needed in dict:
                return [dict[needed],i]
            else:
                dict[nums[i]] = i
