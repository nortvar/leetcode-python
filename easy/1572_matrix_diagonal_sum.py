"""
1572. Matrix Diagonal Sum (Easy)
https://leetcode.com/problems/matrix-diagonal-sum/

Problem:
Given a square matrix mat, return the sum of the matrix diagonals. Only include the sum of all the elements on the primary diagonal and all the elements on the secondary diagonal that are not part of the primary diagonal.

Explanation:
I use two column pointers (l and r) moving inward on each row i. When l != r, I add both diagonal elements; when they meet at the center of an odd-sized matrix (l == r), I add the central element only once.
"""

class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        summ = 0
        l = 0
        r = len(mat[0]) -1 
        for i in range(len(mat)):
            if l != r:
                summ += mat[i][l] + mat[i][r]
            else:
                summ += mat[i][l]
            l += 1
            r -= 1
        return summ
