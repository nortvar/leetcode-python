"""
242. Valid Anagram (Easy)
https://leetcode.com/problems/valid-anagram/

Problem:
Given two strings s and t, return true if t is an anagram of s, and false otherwise.

Explanation:
I counted the number of letters in dictionaries and then compared them.
"""
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_letters = {}
        t_letters = {}

        for letter in s:
            if letter in s_letters:
                s_letters[letter] += 1
            else:
                s_letters[letter] = 1

        for letter in t:
            if letter in t_letters:
                t_letters[letter] += 1
            else:
                t_letters[letter] = 1        

        if s_letters == t_letters: 
            return True
        else:
            return False
        
