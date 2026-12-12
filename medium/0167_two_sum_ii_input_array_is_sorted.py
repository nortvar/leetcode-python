"""
167. Two Sum II - Input Array Is Sorted (Medium)
https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

Problem:
Given a 1-indexed array of integers numbers that is already sorted in non-decreasing order, find two numbers such that they add up to a specific target number. Return the indices of the two numbers added by one as an integer array [index1, index2] of length 2.

Explanation:
Here we moved the pointers depending on the relationship between the target and the sum.
"""

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l = 0
        r = len(numbers) - 1

        while l<r:
            summ = numbers[l]+numbers[r]
            if target > summ:
                l+=1
            elif target < summ:
                r-=1
            else:
                return [l+1,r+1]
