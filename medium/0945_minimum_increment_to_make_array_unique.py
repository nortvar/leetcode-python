"""
945. Minimum Increment to Make Array Unique (Medium)
https://leetcode.com/problems/minimum-increment-to-make-array-unique/

Problem:
You are given an integer array nums. In one move, you can pick an index i where 0 <= i < nums.length and increment nums[i] by 1.
Return the minimum number of moves to make every value in nums unique.

Explanation:
I first sort the array so any duplicates or out-of-order values appear adjacent. Then I iterate from left to right: whenever the current number is less than or equal to the previous one, I increment it to nums[i - 1] + 1 and add the difference to the total moves counter.
"""

class Solution:
    def minIncrementForUnique(self, nums: list[int]) -> int:
        nums.sort()
        counter = 0

        for i in range(1,len(nums)):
            if nums[i] <= nums[i-1]:
                changes = abs(nums[i-1] - nums[i] +1)
                counter += changes
                nums[i] += changes
        return counter
