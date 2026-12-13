"""
3. Longest Substring Without Repeating Characters (Medium)
https://leetcode.com/problems/longest-substring-without-repeating-characters/

Problem:
Given a string s, find the length of the longest substring without duplicate characters.

Explanation:
I used a sliding window with two pointers and a set to track unique characters, shrinking the window from the left whenever a duplicate appeared and updating the maximum window length at each step.
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        l = 0
        answer = 0
        for r in range(len(s)):
            while s[r] in window:
                window.remove(s[l])
                l += 1
            window.add(s[r])
            answer = max(answer, r-l+1)
        
        return answer
