"""
15. 3Sum (Medium)
https://leetcode.com/problems/3sum/

Problem:
Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0. Notice that the solution set must not contain duplicate triplets.

Explanation:
I sorted the array, fixed the first element in a loop, used two pointers to find pairs summing to its opposite, and stored unique triplets as tuples in a set.
"""

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        answer = set()
        nums.sort()

        for i in range(len(nums)):
            l = i +1
            r = len(nums)-1
            while l<r:
                if nums[i] + nums[r] + nums[l] == 0:
                    answer.add((nums[i], nums[l], nums[r]))
                    r -= 1
                    l += 1
                elif nums[i] + nums[r] + nums[l] > 0:
                    r -= 1
                else:
                    l += 1
        return [list(t) for t in answer]
