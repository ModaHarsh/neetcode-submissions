class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ## store a running maximum
        ## shift l and r for whichever is minimum of the two

        l = 0
        r = len(heights) - 1
        res = float("-inf")
        
        while l < r:
            curr = (r - l) * min(heights[l], heights[r])
            res = max(res, curr)
            
            if heights[l] < heights[r]:
                l += 1
            elif heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        
        return res