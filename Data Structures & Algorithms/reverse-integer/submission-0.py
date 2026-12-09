class Solution:
    def reverse(self, x: int) -> int:
        string = str(x)
        if x < 0:
            string = string[1:]
            string = string[::-1]
            number = int(string) * -1
        else:
            string = string[::-1]
            number = int(string)
        
        if number >= -2**31 and number <= (2**31 - 1):
            return number
        else:
            return 0