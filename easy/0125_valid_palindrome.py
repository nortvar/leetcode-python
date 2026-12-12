"""
125. Valid Palindrome (Easy)
https://leetcode.com/problems/valid-palindrome/

Problem:
A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Given a string s, return true if it is a palindrome, or false otherwise.

Explanation:
Here I first converted the entire string to lowercase and then iterated from both ends comparing the characters.
"""

class Solution:
    def isPalindrome(self, s: str) -> bool:

        s = s.lower()
        r = 0
        l = len(s)-1

        while r < l:

            if s[r].isalnum() and s[l].isalnum():
                if s[r] != s[l]:
                    return False
                else:
                    r += 1
                    l -= 1
            elif not(s[r].isalnum()) and s[l].isalnum():
                r += 1
            elif s[r].isalnum() and not(s[l].isalnum()):
                l -= 1
            elif not(s[r].isalnum()) and not(s[l].isalnum()):
                r += 1
                l -= 1

        return True
