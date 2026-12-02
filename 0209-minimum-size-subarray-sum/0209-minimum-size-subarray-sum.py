class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        window_sum = 0
        result = float('inf')
        for right in range(len(nums)):
            #Add new element
            window_sum += nums[right]
            #Shrink window when condition is satisfied
            while window_sum >= target:
                current_length = right - left +1
                result = min(result,current_length)
                window_sum -=nums[left]
                left += 1
        if result == float('inf'):
            return 0
        return result  