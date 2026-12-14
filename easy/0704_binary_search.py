"""
704. Binary Search (Easy)
https://leetcode.com/problems/binary-search/

Problem:
Given an array of integers nums which is sorted in ascending order, and an integer target, write a function to search target in nums. If target exists, then return its index. Otherwise, return -1. You must write an algorithm with O(log n) runtime complexity.

Explanation:
I used binary search with two pointers bounding the search range, repeatedly checking the middle element and narrowing the range by half until finding the target or exhausting the search space.
"""

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        mid = (r+l)//2

        while l <= r:

            if target == nums[mid]:
                return mid
            elif target < nums[mid]:
                r = mid-1 
            elif target > nums[mid]:
                l = mid+1
            mid = (r+l)//2
        
        return -1
