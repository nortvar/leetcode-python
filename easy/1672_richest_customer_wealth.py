"""
1672. Richest Customer Wealth (Easy)
https://leetcode.com/problems/richest-customer-wealth/

Problem:
You are given an m x n integer grid accounts where accounts[i][j] is the amount of money the i-th customer has in the j-th bank. Return the wealth that the richest customer has.

Explanation:
I iterate through each customer's list of accounts in the grid, compute their total wealth using sum(), and keep track of the maximum total encountered.
"""

class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        maxx = 0
        summ = 0
        for account in accounts:
            summ = sum(account)
            if summ > maxx:
                maxx = summ
        return maxx
