"""
58. Length of Last Word (Easy)
https://leetcode.com/problems/length-of-last-word/

Problem:
Given a string s consisting of words and spaces, return the length of the last word in the string.

Explanation:
Here I split the string into words and returned the length of the last word.
"""

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        words = s.split()
        return len(words[len(words)-1])
