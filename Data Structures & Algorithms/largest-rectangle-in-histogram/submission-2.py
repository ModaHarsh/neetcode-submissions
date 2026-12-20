class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        ## we need to basically find the
        ## left and right boundries 
        ## for each index..till where the current height can be
        ## extended till
        left = [0] * len(heights)
        right = [len(heights) - 1]  * len(heights)
        
        stack = []

        for i in range(len(heights)):
            
            if not stack:
                stack.append((heights[i], i))
                continue
            
            while stack and heights[i] < stack[-1][0]:
                right[stack[-1][1]] = i - 1
                stack.pop()
            
            stack.append((heights[i], i))
        
        stack = []
    
        for i in range(len(heights)-1, -1, -1):

            if not stack:
                stack.append((heights[i], i))
                continue

            while stack and heights[i] < stack[-1][0]:
                left[stack[-1][1]] = i + 1
                stack.pop()
            
            stack.append((heights[i], i))

        res = float("-inf")
        
        for i in range(len(heights)):
            area = heights[i] * (right[i] - left[i] + 1)
            res = max(res, area)

        return res