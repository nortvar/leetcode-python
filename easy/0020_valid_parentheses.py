"""
20. Valid Parentheses (Easy)
https://leetcode.com/problems/valid-parentheses/

Problem:
Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.

Explanation:
I used a stack to keep track of opening brackets and a dictionary to match each closing bracket with its corresponding opening type, ensuring they close in the correct order.
"""

class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {")" : "(", "]" : "[", "}" : "{"}
        not_pair = []
        for bracket in s:
            if bracket not in brackets:
                not_pair.append(bracket)
            else:
                if not not_pair or not_pair[-1] != brackets[bracket]:
                    return False
                else:
                    not_pair.pop(len(not_pair)-1)
        if len(not_pair) == 0:
            return True
        else:
            return False
            
