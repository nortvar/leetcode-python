"""
48. Rotate Image (Medium)
https://leetcode.com/problems/rotate-image/

Problem:
You are given an n x n 2D matrix representing an image, rotate the image by 90 degrees (clockwise). You have to rotate the image in-place, which means you have to modify the input 2D matrix directly without allocating another 2D matrix.

Explanation:
I transpose the matrix in-place by swapping matrix[y][x] with matrix[x][y] for all x > y, and immediately reverse each completed row y to achieve a 90-degree clockwise rotation.
"""

class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        for y in range(len(matrix)):
            for x in range(len(matrix[0])):
                if x>y:
                    temp = matrix[y][x]
                    matrix[y][x] = matrix[x][y]
                    matrix[x][y] = temp
            matrix[y].reverse()
        return matrix       
        
