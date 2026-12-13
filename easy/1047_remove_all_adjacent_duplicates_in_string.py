"""
1047. Remove All Adjacent Duplicates In String (Easy)
https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/

Problem:
You are given a string s consisting of lowercase English letters. A duplicate removal consists of choosing two adjacent and equal letters and removing them. We repeatedly make duplicate removals on s until we no longer can. Return the final string after all such duplicate removals have been made.

Explanation:
I used a stack to process the string character by character, popping the top character whenever it matched the current one and pushing non-matching characters onto the stack before joining them into the final string.
"""

class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for symbol in s:
            if len(stack) == 0 or stack[-1] != symbol:
                stack.append(symbol)
            else:
                stack.pop(-1)
        return "".join(stack)
