class Solution:
    def countBits(self, n: int) -> List[int]:
        def counter(n):
            count = 0
            while n != 0:
                if 1 & n == 1:
                    count += 1
                n = n >> 1
            return count
        
        res = []
        for i in range(n + 1):
            res.append(counter(i))
        return res