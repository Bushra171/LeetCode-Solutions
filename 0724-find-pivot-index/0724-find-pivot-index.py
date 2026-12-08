class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left = 0
        n=len(nums)
        total = sum(nums)
        for i in range(n):
            right = total - nums[i] - left
            if (left == right):
                return i
            left += nums[i]
        return -1