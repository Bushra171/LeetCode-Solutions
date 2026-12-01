class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], k: int) -> int:
        freq={}
        for nums in nums2:
            value=nums*k
            freq[value]=freq.get(value,0)+1
        count=0
        for nums in nums1:
            for value in freq:
                if nums % value ==0:
                    count+=freq[value]
        return count