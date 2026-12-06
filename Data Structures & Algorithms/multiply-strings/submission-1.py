class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        ## we can have a hashmap 
        ## we can then compare strings values
        ## index by index and we can extract the corresponding
        ## needed digits that way then
        if num1 == "0" or num2 == "0":
            return "0"


        def converter(num):
            hashMap = {"1": 1, "2": 2, "3": 3, "4": 4, "5": 5, 
            "6": 6, "7": 7, "8":8, "9": 9, "0": 0}
            n = len(num)
            res = 0
            for i in range(len(num)):
                digit = hashMap[num[i]]
                tensFactor = (n - 1 - i)
                res += digit * (10 ** tensFactor)
            
            return res
        
        integer = converter(num1) * converter(num2)

        hashMap2 = {1:"1", 2: "2", 3: "3", 4: "4", 5:"5",
        6:"6", 7:"7", 8:"8", 9:"9", 0:"0"}
        
        arr = []
        ## digit extraction from the integer needs to be done
        while integer != 0:
            digit = hashMap2[integer % 10]
            arr.append(digit)
            integer = integer // 10

        arr.reverse()
        return "".join(arr)
