"""
217. Contains Duplicate (Easy)
https://leetcode.com/problems/contains-duplicate/

Problem:
Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.

Explanation:
I used a dictionary to check if we have already encountered this element.
"""

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        dict = {}
        for elem in nums:
            if elem in dict:
                return True
            else:
                dict[elem] = 1
        return False
