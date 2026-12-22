"""
LeetCode 200. Number of Islands
https://leetcode.com/problems/number-of-islands/

Problem:
Given an m x n 2D binary grid map of '1's (land) and '0's (water), return the
number of islands. An island is surrounded by water and is formed by connecting
adjacent lands horizontally or vertically.

Approach:
Iterate through every cell in the grid. Whenever an unvisited land cell ('1') is
found, increment the island counter and launch a recursive DFS helper to sink the
entire connected island by turning all its reachable '1' cells into '0'.

Complexity:
- Time: O(m * n)
- Space: O(m * n)
"""

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        islands = 0
        collumns = len(grid[0])
        def fire(row,collumn):
            grid[row][collumn] = "0"
            if row+1 < rows:
                if grid[row+1][collumn] == "1":
                    fire(row+1,collumn)
            if row-1 >=0:
                if grid[row-1][collumn] == "1":
                    fire(row-1,collumn)
            if collumn+1 < collumns:
                if grid[row][collumn+1] == "1":
                    fire(row,collumn+1)
            if collumn-1 >=0:
                if grid[row][collumn-1] == "1":
                    fire(row,collumn-1)
        for row in range(rows):
            for collumn in range(collumns):
                if grid[row][collumn] == "1":
                    islands += 1
                    fire(row,collumn)
        return islands
