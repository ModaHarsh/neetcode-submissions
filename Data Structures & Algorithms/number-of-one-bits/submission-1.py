class Solution:
    def hammingWeight(self, n: int) -> int:
        ## we can do this by comparing bits

        def counter(n):
            count = 0
            while n != 0:
                if n & 1 == 1:
                    count += 1
                n = n >> 1
            return count
        
        return counter(n)