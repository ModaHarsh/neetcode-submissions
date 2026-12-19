class Solution:
    def minWindow(self, s: str, t: str) -> str:
        hashMapT = defaultdict(int)
        
        for c in t:
            hashMapT[c] += 1

        count = len(hashMapT)

        hashMapS = defaultdict(int)

        l = 0
        res = ""
        
        for r in range(len(s)):
            hashMapS[s[r]] += 1
            
            if hashMapS[s[r]] == hashMapT[s[r]]:
                count -= 1
            
            if count == 0:
                if res == "":
                    res = s[l: r + 1]
                while count == 0:
                    if len(s[l:r + 1]) < len(res):
                        res = s[l:r + 1]
                    
                    hashMapS[s[l]] -= 1
                    if s[l] in hashMapT and hashMapS[s[l]] < hashMapT[s[l]]:
                        count += 1
                    
                    l += 1
        
        return res





            