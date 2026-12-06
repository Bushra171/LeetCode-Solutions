class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        count = 0
        for left in range(len(s)-2):
            window = set(s[left:left+3])
            if len(window) == 3:
                count += 1
        return count