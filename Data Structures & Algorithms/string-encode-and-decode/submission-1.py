class Solution:
    
    def encode(self, strs: List[str]) -> str:
        main = ""
        for string in strs:
            main += (str(len(string)) + "#" + string)
        return main

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            number = ""
            while s[i] != "#":
                number += s[i]
                i += 1
            length = int(number)
            i += 1
            string = ""
            for k in range(length):
                string += s[i]
                i += 1
            res.append(string)
        return res
                

## basically append an ascii character
## and an integer before it so we know exactly how long each string is
## to help encode and decode