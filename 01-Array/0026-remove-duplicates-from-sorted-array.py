# LeetCode:0026.Remove Duplicates from Sorted Array
# Problem Link: https:.//leetcode.com/problems/remove-duplicates-from-sorted-array/
# Approach: Two pointers,keep unique elements at the front
# Time Complexity: 0(n)
# Space Complexity: 0(1)

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 0
        slow = 0
        for fast in range(1, len(nums)):
            if nums[fast] != nums[slow]:
                slow += 1
                nums[slow] = nums[fast]
        return slow + 1
