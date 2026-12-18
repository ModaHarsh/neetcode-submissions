class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ## can be solved with the help of sliding window

        ## window size will be dynamic
        ## we will shrink the window when the
        ## number of replacements exceeds k

        ## so we need to use a hashMap in order to track the frequencies



        ## main idea is that for each window
        ## the frequency of the most repeating character +
        ## the number of possible swaps should not be 
        ## lesser than the window size
        hashMap = {}

        l, res = 0, 0 

        for r in range(len(s)):
            hashMap[s[r]] = hashMap.setdefault(s[r], 0) + 1

            while (r - l + 1) > k + max(hashMap.values()):
                hashMap[s[l]] -= 1
                l += 1
            
            res = max(res, (r - l + 1))
        
        return res