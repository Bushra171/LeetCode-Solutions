class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        prefix_sum = 0 
        mp = {0:-1}
        for i in range (len(nums)):
            prefix_sum += nums[i]
            rem = prefix_sum % k
            if rem in mp:
                length = i - mp[rem]
                if length >= 2:
                    return True
                
            else:
                mp[rem] = i
        return False