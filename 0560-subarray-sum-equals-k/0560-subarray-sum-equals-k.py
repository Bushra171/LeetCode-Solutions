class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sum = 0
        count = 0
        mp = {0:1}
        for i in range(len(nums)):
            sum += nums[i]
            prefix = sum - k
            if prefix in mp:
                count += mp[prefix]
            mp[sum] = mp.get(sum,0) + 1
        return count