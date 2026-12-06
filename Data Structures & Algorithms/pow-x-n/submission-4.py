class Solution:
    def myPow(self, x: float, n: int) -> float:

        ## seems something like 1D programming a little bit
        ## as we are using part of the
        ## previous output in the current input

        
        def rec(x, n):
            if x == 0:
                return 0
            
            if n == 0:
                return 1
            
            if n == 1:
                return x

            if n % 2 == 1:
                return rec(x, n - 1) * x
            
            half = rec(x, n // 2)
            return half * half
        
        compute = rec(x, abs(n))
        if n > 0:
            return compute
        else:
            return 1/compute

