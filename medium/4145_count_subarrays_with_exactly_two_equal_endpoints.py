"""
LeetCode 4145. Count Subarrays With Exactly Two Equal Endpoints
https://leetcode.com/problems/count-subarrays-with-exactly-two-equal-endpoints/
Contest: Biweekly Contest 198 (Q2)

Problem:
Given an integer array nums, return the number of contiguous subarrays whose first
and last elements are equal and appear in that subarray exactly twice.

Approach:
A valid subarray is formed strictly by two consecutive occurrences of the same value
with no identical value between them. Iterate through the array while storing seen
values in a hash set: each time a value is encountered again, it pairs with its
immediately preceding occurrence to form one valid subarray.

Complexity:
- Time: O(n)
- Space: O(n)
"""

class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        seen = set()
        ans = 0
        for num in nums:
            if num in seen:
                ans += 1
            else:
                seen.add(num)
        return ans
