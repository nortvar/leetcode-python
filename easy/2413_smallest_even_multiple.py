"""
LeetCode 2413. Smallest Even Multiple
Link: https://leetcode.com/problems/smallest-even-multiple/

Approach:
If n is already divisible by 2 (n % 2 == 0), then n itself is the smallest
positive multiple of both 2 and n. Otherwise, n is odd, so the smallest
common multiple is n * 2.

Time Complexity: O(1) — constant-time modulo and multiplication.
Space Complexity: O(1) — uses no extra memory.
"""

class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        return n if n % 2 == 0 else n * 2
