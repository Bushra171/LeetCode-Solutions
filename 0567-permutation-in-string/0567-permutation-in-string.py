class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        count1 = {}
        count2 = {}
        k = len(s1)
        for i in range(len(s1)):
            count1[s1[i]] = count1.get(s1[i],0) + 1
        for i in range(k):
            count2[s2[i]] = count2.get(s2[i],0) + 1
        if count1 == count2:
            return True
        for right in range(k,len(s2)):
            count2[s2[right]] = count2.get(s2[right],0) + 1
            left_char = s2[right - k]
            count2[left_char] -= 1
            if count2[left_char] == 0:
                del count2[left_char]
            if count1 == count2:
                return True
        return False