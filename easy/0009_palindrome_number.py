"""
9. Palindrome Number (Easy)
https://leetcode.com/problems/palindrome-number/

Problem:
Given an integer x, return true if x is a palindrome, and false otherwise.

Explanation:
I converted the integer to a string and compared characters from both ends step by step.
"""

class Solution:
    def isPalindrome(self, x: int) -> bool:
        x_str = str(x)
        if x < 0:
            return False
        else:
            r = 0
            l = len(x_str)-1
            while r != l and l > r:
                if x_str[r] != x_str[l]:
                    return False
                r += 1
                l -= 1
            return True
