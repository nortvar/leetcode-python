"""
2390. Removing Stars From a String (Medium)
https://leetcode.com/problems/removing-stars-from-a-string/

Problem:
You are given a string s, which contains stars *. In one operation, you can choose a star in s, remove the closest non-star character to its left, as well as remove the star itself. Return the string after all stars have been removed.

Explanation:
Here I used a stack to process the string character by character: if the character is '*', I popped the last added character from the stack, otherwise I appended the character to the stack, and finally joined the stack into a string.
"""

class Solution:
    def removeStars(self, s: str) -> str:
        stack = []

        for symbol in s:
            if symbol == "*":
                if stack:
                    stack.pop()
            else:
                stack.append(symbol)
        
        return "".join(stack)
