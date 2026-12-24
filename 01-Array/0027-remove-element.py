# LeetCode:0027.Remove Element
# Problem Link: https://leetcode.com/problems/remove-element/
# Approach: Use a slow pointer to keep elements not equal to val
# Time Complexity: 0(n)
# Space Complexity:0(1)

class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        slow = 0
        for fast in range(len(nums)):
            if nums[fast] != val:
                nums[slow] = nums[fast]
                slow += 1
        return slow
