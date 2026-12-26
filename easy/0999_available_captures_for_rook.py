"""
LeetCode 999. Available Captures for Rook
Link: https://leetcode.com/problems/available-captures-for-rook/

Approach:
1. Locate the white rook ('R') on the fixed 8x8 chessboard.
2. Cast 4 directional rays (up, down, left, right) outward from the rook.
3. Stop each ray upon hitting a friendly bishop ('B'), capturing the first black pawn ('p'), or reaching the board boundary.

Time Complexity: O(1) — fixed 8x8 grid (at most 64 + 4*7 operations).
Space Complexity: O(1) — constant extra variables.
"""

class Solution:
    def numRookCaptures(self, board: list[list[str]]) -> int:
        counter = 0
        directions = [(-1,0), (1,0), (0,-1), (0,1)]
        for i in range(8):
            for k in range(8):
                if board[i][k] == "R":
                    rook_r, rook_c = i,k
                    break
        for dr, dc in directions:
            r = rook_r + dr
            c = rook_c + dc
            while 0 <= r < 8 and 0 <= c < 8:
                if board[r][c] == "B":
                    break
                elif board[r][c] == "p":
                    counter += 1
                    break
                r += dr
                c += dc
        return counter
