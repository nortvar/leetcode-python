"""
347. Top K Frequent Elements (Medium)
https://leetcode.com/problems/top-k-frequent-elements/

Problem:
Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order.

Explanation:
Here I counted all the numbers in a dictionary and then simply found the numbers with the largest values in the dictionary.
"""

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counter = {}
        answer = []

        for num in nums:
            if num in counter:
                counter[num] += 1
            else:
                counter[num] = 1
        
        for i in range(k):
            max_num = max(counter, key=counter.get)
            answer.append(max_num)
            del counter[max_num]
        
        return answer
