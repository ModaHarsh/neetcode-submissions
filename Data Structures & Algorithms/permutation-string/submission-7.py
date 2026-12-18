class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        ## bascially you need to find s1
        ## in a window of s2
        ## the length of the window will be fixed
        ## len(window) = len(s1)
        if len(s1) > len(s2):
            return False


        hashMap1 = defaultdict(int)
        for i in range(len(s1)):
            hashMap1[s1[i]] += 1
        
        hashMap2 = defaultdict(int)

        for r in range(len(s1)):
            hashMap2[s2[r]] += 1
        
        l, r = 0, len(s1) - 1

        while r < len(s2) - 1:
            if hashMap2 == hashMap1:
                return True
            hashMap2[s2[l]] -= 1
            if hashMap2[s2[l]] == 0:
                del hashMap2[s2[l]]
            l += 1
            r += 1
            hashMap2[s2[r]] += 1
        
        return hashMap2 == hashMap1