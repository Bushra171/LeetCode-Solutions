class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        n = len(nums)
        for i in range(n-2,-1,-1):
            is_swap = False
            for j in range(0,i+1):
                if nums[j] > nums[j+1]:
                    nums[j] , nums[j+1] = nums[j+1] , nums[j]
                    is_swap = True
            if is_swap == False:
                break
        count = 1
        maximum = nums[n - 1]

        for i in range(n - 2, -1, -1):
            if nums[i] != nums[i + 1]:
                count += 1

            if count == 3:
                return nums[i]

        return maximum
   