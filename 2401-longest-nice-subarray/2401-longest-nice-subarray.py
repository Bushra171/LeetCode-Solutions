class Solution:
    def longestNiceSubarray(self, nums: list[int]) -> int:
        left = 0
        bits = 0
        result = 0
        for right in range(len(nums)):
            while (bits & nums[right]) != 0:
                bits ^= nums[left]
                left += 1
            bits |= nums[right]
            current_length = right - left + 1
            result = max(result,current_length)
        return result
