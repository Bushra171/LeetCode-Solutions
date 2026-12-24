class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        n = len(nums)

        for i in range(n):
            if nums[i] % 2 != i % 2:
                for j in range(i + 1, n):
                    if nums[j] % 2 == i % 2:
                        while j > i:
                            nums[j], nums[j - 1] = nums[j - 1], nums[j]
                            j -= 1
                        break

        return nums