"""
LeetCode Problem: Two Sum
Problem Number: 1

Given an array of integers nums and an integer target,
return indices of the two numbers such that they add up to target.

Example:
Input: nums = [2,7,11,15], target = 9
Output: [0,1]

Approach:
Use a Hash Map to store numbers and their indices.
For each number, check if its required complement exists.
"""

class Solution:
    def twoSum(self, nums, target):
        hashmap = {}

        for index, number in enumerate(nums):
            complement = target - number

            if complement in hashmap:
                return [hashmap[complement], index]

            hashmap[number] = index
        return[]
