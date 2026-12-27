"""
LeetCode 867. Transpose Matrix
Link: https://leetcode.com/problems/transpose-matrix/

Approach:
1. Iterate over each column index `i` of the original matrix (from 0 to cols - 1).
2. Collect elements from every row `k` at column `i` into a new row `temp`.
3. Append each constructed row `temp` into `new_matrix` and return it.

Time Complexity: O(R * C) - visits every element of the R x C matrix once.
Space Complexity: O(R * C) - stores the transposed C x R result matrix.
"""

class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        new_matrix = []
        for i in range(len(matrix[0])):
            temp = []
            for k in range(len(matrix)):
                temp.append(matrix[k][i])
            new_matrix.append(temp)
        return new_matrix
