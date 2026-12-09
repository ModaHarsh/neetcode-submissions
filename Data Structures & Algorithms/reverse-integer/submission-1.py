class Solution:
    def reverse(self, x: int) -> int:
        ## ohkay so trying to solve using digit extraction
        res = 0
        number = abs(x)
        maximum = (2 ** 31) - 1
        minimum = (2 ** 31)
        while number != 0:
            digit = number % 10
            number = number // 10
            if x >= 0 and maximum - (res * 10) < digit:
                return 0
            if x < 0 and minimum - (res * 10) < digit:
                return 0
            res = (res * 10) + digit

        if x < 0:
            return res * -1 
        else:
            return res