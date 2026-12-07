class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        n = len(nums)
        pre = []
        pre.append(nums[0])
        for i in range(1,n):
            pre.append(pre[i-1] + nums[i])

        return pre