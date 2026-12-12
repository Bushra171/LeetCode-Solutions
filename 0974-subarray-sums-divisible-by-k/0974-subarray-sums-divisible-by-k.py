class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        count = 0
        sum = 0
        mp = {0:1}
        for num in nums:
            sum += num
            rem = sum % k
            count += mp.get(rem,0)
            mp[rem] = mp.get(rem,0) + 1
        return count