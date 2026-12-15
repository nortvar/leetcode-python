"""
844. Backspace String Compare (Easy)
https://leetcode.com/problems/backspace-string-compare/

Problem:
Given two strings s and t, return true if they are equal when both are typed into empty text editors. '#' means a backspace character. Note that after backspacing an empty text, the text will continue empty.

Explanation:
Here I used two stacks to simulate typing each string: if the character is '#', I removed the last added symbol from the stack (if it wasn't empty), otherwise I added the character to the stack, and then compared the two stacks.
"""

class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stack_s = []
        stack_t = []

        for symbol in s:
            if symbol == "#":
                if stack_s:
                    stack_s.pop()
            else:
                stack_s.append(symbol)
        
        for symbol in t:
            if symbol == "#":
                if stack_t:
                    stack_t.pop()
            else:
                stack_t.append(symbol)
        
        return stack_s == stack_t
