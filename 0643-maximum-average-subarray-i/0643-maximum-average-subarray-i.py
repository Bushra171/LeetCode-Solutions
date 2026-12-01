class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        low=0
        high=k-1
        sum=0
        for i in range(low,high+1):
            sum=sum+nums[i]
        max_sum=sum
        for i in range(k,len(nums)):
            sum=sum+nums[i]-nums[i-k]
            max_sum=max(max_sum,sum)
        return max_sum/k