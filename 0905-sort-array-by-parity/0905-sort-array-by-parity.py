class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        n = len(nums)
        for i in range(n-2,-1,-1):
            is_swap = False
            for j in range(0,i+1):
                if nums[j]%2 != 0 and nums[j+1]%2 == 0:
                    nums[j] , nums[j+1] = nums[j+1] , nums[j]
                    is_swap = True
            if is_swap == False:
                break
        return nums