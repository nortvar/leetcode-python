"""
LeetCode 2235. Add Two Integers
https://leetcode.com/problems/add-two-integers/

Problem:
Given two integers num1 and num2, return the sum of the two integers.

Approach:
Return the direct arithmetic sum of num1 and num2 using the built-in addition
operator without any extra memory allocation.

Complexity:
- Time: O(1)
- Space: O(1)
"""

class Solution:
    def sum(self, num1: int, num2: int) -> int:
        return num1 + num2
