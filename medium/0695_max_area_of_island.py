"""
LeetCode 695. Max Area of Island
Link: https://leetcode.com/problems/max-area-of-island/

Approach:
1. Iterate through every cell in the 2D grid.
2. Whenever an unvisited land cell (1) is found, run a recursive DFS ('fire') to sink connected land cells (marking them 0) and accumulate the island's total area.
3. Track and return the maximum area discovered across all islands.

Time Complexity: O(R * C) — each cell is visited at most once.
Space Complexity: O(R * C) — recursion stack in the worst case when the entire grid is land.
"""

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        max_area = 0
        collumns = len(grid[0])
        def fire(row,collumn):
            area = 1
            grid[row][collumn] = 0
            if row+1 < rows:
                if grid[row+1][collumn] == 1:
                    area += fire(row+1, collumn)
            if row-1 >=0:
                if grid[row-1][collumn] == 1:
                    area += fire(row-1, collumn)
            if collumn+1 < collumns:
                if grid[row][collumn+1] == 1:
                    area += fire(row, collumn+1)
            if collumn-1 >=0:
                if grid[row][collumn-1] == 1:
                    area += fire(row, collumn-1)
            return area
        for row in range(rows):
            for collumn in range(collumns):
                if grid[row][collumn] == 1:
                    area = fire(row,collumn)
                    if area > max_area:
                        max_area = area
        return max_area
