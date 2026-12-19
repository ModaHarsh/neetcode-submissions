class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ## got it 
        ## okay so we go from left to right

        ## keep popping till element is larger than stack top
        ## push when element is smaller than stack top
        

        stack = []
        res = [0] * len(temperatures)
        
        for i in range(len(temperatures)):
            if len(stack) == 0:
                stack.append((temperatures[i], i))
                continue
            
            while stack and temperatures[i] > stack[-1][0]:
                res[stack[-1][1]] = (i - stack[-1][1])
                stack.pop()
            
            stack.append((temperatures[i], i))

        return res