class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        n = len(arr1)
        
        for i in range(0,n):
            min_index = i
            for j in range(i+1,n):
                if arr1[j] < arr1[min_index]:
                    min_index = j
            arr1[i] , arr1[min_index] = arr1[min_index] , arr1[i]
        arr3 = []
        
        for num in arr2:
            freq = arr1.count(num)

            for i in range(freq):
                arr3.append(num)
        
        remaining = []
        for num in arr1:
            if num not in arr2:
                remaining.append(num)
        arr3.extend(remaining)
        return arr3