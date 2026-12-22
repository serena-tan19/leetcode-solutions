# LeetCode: 0001. Two Sum
# Problem Link: https://leetcode.com/problems/two-sum/
# Approach : Brute force - check every pair of numbers.
# Time Complexity: 0(n^2)
# Space Complexity: 0(1)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
     # Brute force approach: check every pair of numbers
     # Time complexity: 0(n^2)  
     # Space complexity: 0(1) 

     for i in range(len(nums)):
        # Start from i + 1 to avoid using the same element twice
        for j in range (i + 1,len(nums)):
            if nums[i] + nums[j] == target:
                return [i,j]
