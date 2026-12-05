class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        result = 0
        s1 = set()
        for right in range(len(s)):
            while s[right] in s1:
                s1.remove(s[left])
                left += 1
            s1.add(s[right])
            current_length = right -  left + 1
            result=max(result,current_length)
        return result