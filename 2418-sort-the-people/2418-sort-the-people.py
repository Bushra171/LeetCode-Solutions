class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        n = len(names)
        for i in range(0,n):
            max_heights = i
            for j in range(i+1,n):
                if heights[j] > heights[max_heights]:
                    max_heights = j
            heights[i],heights[max_heights] = heights[max_heights],heights[i]
            names[i],names[max_heights] = names[max_heights],names[i]
        return names