# Remove Duplicates from Sorted Array

## Problem Statement
'''
Given an integer array `nums` sorted in **non-decreasing order**, remove the duplicates **in-place** such that each unique element appears only once. The relative order of the elements should remain the same.

Return the number of unique elements `k`.

The first `k` elements of `nums` should contain the unique values, while the remaining elements can be ignored.

'''


# Solution

class Solution:
    def removeDuplicates(self, nums):
        if not nums:
            return 0

        unique_index = 0

        for current_index in range(1, len(nums)):
            if nums[current_index] != nums[unique_index]:
                unique_index += 1
                nums[unique_index] = nums[current_index]

        return unique_index + 1
