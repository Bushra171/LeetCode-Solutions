class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        mp = {}
        for i in range(len(arr)):
            if arr[i] in mp:
                mp[arr[i]] += 1
            else:
                mp[arr[i]] = 1
        if (len(mp.values()) == len(set(mp.values()))):
            return True
        else:
            return False