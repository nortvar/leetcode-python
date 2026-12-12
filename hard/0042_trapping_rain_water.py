"""
42. Trapping Rain Water (Hard)
https://leetcode.com/problems/trapping-rain-water/

Problem:
Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.

Explanation:
Here I moved two pointers from both ends toward the center, always advancing the side with the lower maximum wall and adding the trapped water up to that wall's height.
"""

class Solution:
    def trap(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1
        lm = height[l]
        rm = height[r]
        answer = 0
        while l < r:
            if lm < rm:
                l += 1
                lm = max(lm, height[l])
                answer += lm - height[l]
            else:
                r -= 1
                rm = max(rm, height[r])
                answer += rm - height[r]
        return answer
