"""
49. Group Anagrams (Medium)
https://leetcode.com/problems/group-anagrams/

Problem:
Given an array of strings strs, group the anagrams together. You can return the answer in any order.

Explanation:
Here I compared tuples of sorted words and added them to the corresponding lists depending on the match.
"""

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}

        for word in strs:
            key = tuple(sorted(word))
            if key in groups:
                groups[key].append(word)
            else:
                groups[key] = [word]
            
        return list(groups.values())
