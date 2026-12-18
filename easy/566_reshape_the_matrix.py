"""
566. Reshape the Matrix (Easy)
https://leetcode.com/problems/reshape-the-matrix/

Problem:
Given an m x n matrix mat and two integers r and c representing the number of rows and the number of columns of the wanted reshaped matrix, return the reshaped matrix filled with all the elements of the original matrix in the same row-traversing order. If the reshape operation is not possible and legal, output the original matrix.

Explanation:
First, I verify that m * n == r * c; otherwise, I return the original matrix. Then, I map each linear index idx = i * c + k in the new matrix back to its row (idx // n) and column (idx % n) in the original matrix.
"""

class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        m = len(mat)
        n = len(mat[0])
        if m*n != r*c:
            return mat
        else:
            new = []
            temp = []
            for i in range(r):
                for k in range(c):
                    idx = i * c + k
                    temp.append(mat[idx // n][idx % n])
                new.append(temp)
                temp = []
            return new
