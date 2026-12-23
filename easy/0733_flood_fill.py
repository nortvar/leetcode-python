"""
LeetCode 733. Flood Fill
https://leetcode.com/problems/flood-fill/

Problem:
Given an m x n integer grid image representing pixel colors, a starting pixel
(sr, sc), and a target color, perform a flood fill starting from (sr, sc) by
recoloring all 4-directionally connected pixels of the same initial color.

Approach:
Record the initial color at (sr, sc) and run a recursive DFS helper ('fire')
that recolors the current pixel and visits all 4-directionally adjacent pixels
matching the initial color while differing from the target color.

Complexity:
- Time: O(m * n)
- Space: O(m * n)
"""

class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        rows = len(image)
        columns = len(image[0])
        cur_color = image[sr][sc]
        def fire(row,column):
            image[row][column] = color
            if row+1 < rows:
                if image[row+1][column] != color and image[row+1][column] == cur_color:
                    image[row+1][column] = color
                    fire(row+1,column)
            if row-1 >=0:
                if image[row-1][column] != color and image[row-1][column] == cur_color:
                    image[row-1][column] = color
                    fire(row-1,column)
            if column+1 < columns:
                if image[row][column+1] != color and image[row][column+1] == cur_color:
                    image[row][column+1] = color
                    fire(row,column+1)
            if column-1 >=0:
                if image[row][column-1] != color and image[row][column-1] == cur_color:
                    image[row][column-1] = color
                    fire(row,column-1)
        fire(sr,sc)
        return image
