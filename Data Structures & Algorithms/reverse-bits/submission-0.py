class Solution:
    def reverseBits(self, n: int) -> int:
        ## so we first get the
        ## binary representation of the
        ## integer...reverse the bits
        ## and then we return the decimal 
        ## representation of the reversed bits
        reversedString = ""
        counter = 0
        while n != 0:
            if n & 1 == 1:
                reversedString += "1"
            else:
                reversedString += "0"
            n = n >> 1
            counter += 1
        
        while counter != 32:
            reversedString += "0"
            counter += 1
        
        return int(reversedString, 2)