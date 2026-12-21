"""
LeetCode 11. Container With Most Water
https://leetcode.com/problems/container-with-most-water/

Problem:
Given an integer array height of length n, find two lines that together with the
x-axis form a container such that the container contains the most water.

Approach:
Use a two-pointer approach starting from both ends of the array to maximize initial
width. At each step, calculate the area limited by the shorter line, update the
maximum area, and move the pointer pointing to the shorter line inward.

Complexity:
- Time: O(n)
- Space: O(1)
"""

class Solution:
    def maxArea(self, height: list[int]) -> int:

        left = 0
        right = len(height) -1
        width = right - left
        max_area = 0
        cur_area = 0

        while left < right:

            cur_area = min(height[left],height[right])*width
            if cur_area > max_area:
                max_area = cur_area

            if height[left] > height[right]:
                right -= 1
            else:
                left += 1

            width = right - left
        
        return max_area
