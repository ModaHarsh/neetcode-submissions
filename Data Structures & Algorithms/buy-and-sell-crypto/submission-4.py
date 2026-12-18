class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ## can be done with the help of
        ## prefix and suffix arrays

        left = [0] * len(prices)   ## minimum price before this index
        right = [0] * len(prices) ## maximum after this index
        
        mini = float("inf")
        maxi = float("-inf")
        
        for i in range(len(prices)):
            mini = min(prices[i], mini)
            left[i] = mini
        
        for i in range(len(prices)-1, -1, -1):
            maxi = max(prices[i], maxi)
            right[i] = maxi
        
        res = 0
        for i in range(len(prices)):
            res = max(right[i] - left[i], res)
        return res