class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        count = 0
        window = s[:k]
        for j in range(k):
            if s[j] in "aeiou":
                count += 1
        max_count = count
        for right in range(k,len(s)):
            if s[right] in "aeiou":
                count += 1
            if s[right-k] in "aeiou":
                count -= 1
            max_count = max(max_count,count)
        return max_count