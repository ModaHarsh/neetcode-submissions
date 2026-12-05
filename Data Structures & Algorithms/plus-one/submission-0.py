class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        ## convert the whole thing to a string
        ## then to an interger
        ## add 1
        ## then to a string again
        ## and then to an array

        for i in range(len(digits)):
            digits[i] = str(digits[i])

        string = "".join(digits)
        integer = int(string)
        integer += 1
        
        string = str(integer)
        res = []
        for i in range(len(string)):
            res.append(int(string[i]))
        
        return res