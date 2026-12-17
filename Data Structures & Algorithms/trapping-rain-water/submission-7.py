class Solution:
    def trap(self, height: List[int]) -> int:
        ## can be solved 
        ## with the help of a sort of 
        ## prefix and suffix arrays
        ## containing the maximum height of
        ## bars to the left and right of each index
        ## seen so far
        left = []
        right = [0] * len(height)
        
        curMax = float("-inf")
        for i in range(len(height)):
            curMax = max(curMax, height[i])
            left.append(curMax)

        curMax = float("-inf")
        for i in range(len(height) - 1, -1, -1):
            curMax = max(curMax, height[i])
            right[i] = curMax
        
        res = 0

        for i in range(len(height)):
            if height[i] < min(left[i], right[i]):
                res += (min(left[i], right[i]) - height[i])
        
        return res



