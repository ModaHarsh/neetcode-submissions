class Solution:
    def getSum(self, a: int, b: int) -> int:
        ## can be done with the help of bitwise addition
        curSum = -1
        carry = -1
        mask = 0xFFFFFFFF
        while carry != 0:
            curSum = (a ^ b) & mask
            carry = ((a & b) << 1) & mask
            a = curSum
            b = carry

        if curSum >= (1 << 31):
            curSum -= (1 << 32)
        
        return curSum