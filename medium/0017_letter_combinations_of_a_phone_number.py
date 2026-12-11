"""
17. Letter Combinations of a Phone Number (Medium)
https://leetcode.com/problems/letter-combinations-of-a-phone-number/

Problem:
Given a string containing digits from 2-9 inclusive, return all possible letter combinations that the number could represent. Return the answer in any order.

Explanation:
Here I used a dictionary and iterated through it with loops to build all possible combinations.
"""

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if digits == "":
            return []

        phone = {
            "2": "abc", "3": "def", "4": "ghi","5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
        }

        combinations = [""]

        for digit in digits:
            temp = []
            for combo in combinations:
                for letter in phone[digit]:
                    temp.append(combo+letter)
            combinations = temp
        
        return combinations

