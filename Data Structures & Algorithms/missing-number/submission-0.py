class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        ## can be solved via summation logic
        ## sum of n natural numbers ---> ((n)(n + 1)/ 2)

        n = len(nums)
        totalSum = (n * (n + 1)) / 2
        observedTotal = 0
        
        for num in nums:
            observedTotal += num

        return int(totalSum - observedTotal)