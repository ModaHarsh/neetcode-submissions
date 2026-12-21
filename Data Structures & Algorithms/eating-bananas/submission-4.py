class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        ## given an array of piles of bananas
        ## so we have to find minimum eating speed which is just
        ## enough 

        ## can be solved with the help of binary search

        def hoursNeeded(k):
            totalHours = 0
            for i in range(len(piles)):
                thisPileTime = math.ceil(piles[i] / k)
                totalHours += thisPileTime
            return totalHours

        
        l, r = 1, max(piles)
        res = float("inf")

        while l <= r:
            mid = (l + r) // 2
            if hoursNeeded(mid) > h:    ## koko too slow
                l = mid + 1
            elif hoursNeeded(mid) <= h:  ## koko too fast
                res = min(res, mid)
                r = mid - 1

        
        return res