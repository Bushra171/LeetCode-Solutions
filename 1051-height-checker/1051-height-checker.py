class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        expected = heights.copy()
        n = len(expected)
        count = 0
        for i in range(0,n):
            min_index = i
            for j in range(i+1,n):
                if expected[j] < expected[min_index]:
                    min_index = j
            expected[i],expected[min_index] = expected[min_index],expected[i]
        for i in range (0,n):
            if heights[i] != expected[i]:
                count += 1
        return count