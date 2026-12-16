class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        mp={}
        majority = 0
        max_count = 0
        for num in nums:
            if num in mp:
                mp[num] += 1
            else:
                mp[num] = 1
        for num, count in mp.items():
            if count > max_count:
                max_count = count
                majority = num
        return majority