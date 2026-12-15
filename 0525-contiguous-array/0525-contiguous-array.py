class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        sum = 0
        longest_subarray = 0
        mp = {0: -1}
        for i in range(len(nums)):
            if nums[i] == 1:
                sum += 1
            else:
                sum -= 1
            if sum in mp:
                length = i -mp[sum]
                longest_subarray = max(longest_subarray,length)
            else:
                mp[sum] = i
        return longest_subarray