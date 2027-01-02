class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        result = []
        count1 = {}
        count2 = {}
        k = len(p)
        if k > len(s):
            return result
        for i in range(k):
            count1[p[i]] = count1.get(p[i],0)+1
            count2[s[i]] = count2.get(s[i],0)+1
        if count1 == count2:
            result.append(0)
        for right in range(k,len(s)):
            count2[s[right]] = count2.get(s[right],0)+1
            left = s[right - k]
            count2[left] -= 1
            if count2[left] == 0:
                del count2[left]
            if count1 == count2:
                result.append(right - k + 1)
        return result