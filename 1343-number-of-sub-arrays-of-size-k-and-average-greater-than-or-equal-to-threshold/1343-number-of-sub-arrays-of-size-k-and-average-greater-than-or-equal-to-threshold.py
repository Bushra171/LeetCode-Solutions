class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        count=0
        s=sum(arr[:k])
        avg=s/k
        if avg>=threshold:
            count+=1
        for i in range(k,len(arr)):
            s=s+arr[i]-arr[i-k]
            avg=s/k
            if avg>=threshold:
                count+=1
        return count