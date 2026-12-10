"""
13. Roman to Integer (Easy)
https://leetcode.com/problems/roman-to-integer/

Problem:
Given a roman numeral, convert it to an integer.

Explanation:
I used a dictionary to map and compare the integer values of the Roman numerals.
"""

class Solution:
    def romanToInt(self, s: str) -> int:
        roman = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total = 0
        for i in range(len(s)):
            if i+1 < len(s) and roman[s[i]] < roman[s[i+1]]:
                total -= roman[s[i]]
            else:
                total += roman[s[i]]

        return total
