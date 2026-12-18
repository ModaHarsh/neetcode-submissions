class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        if len(s) <= 1:
            return len(s)

        hashSet = set()

        l = 0 
        r = 1
        res = 1

        hashSet.add(s[l])
        while r < len(s):
            if s[r] in hashSet:
                while s[r] in hashSet:
                    hashSet.remove(s[l])
                    l += 1
                hashSet.add(s[r])

            elif s[r] not in hashSet:
                hashSet.add(s[r])
                res = max(res, r - l + 1)
            
            r += 1
        return res
