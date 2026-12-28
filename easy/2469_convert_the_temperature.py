"""
LeetCode 2469. Convert the Temperature
Link: https://leetcode.com/problems/convert-the-temperature/

Approach:
Convert the given temperature in Celsius directly into Kelvin (celsius + 273.15)
and Fahrenheit (celsius * 1.80 + 32.00), returning both values as a two-element list.

Time Complexity: O(1) — constant-time arithmetic operations.
Space Complexity: O(1) — returns a fixed-size list of two floats.
"""
class Solution(object):
    def convertTemperature(self, celsius):
        return [celsius + 273.15, celsius * 1.80 + 32.00]
