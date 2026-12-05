class Solution:
    def isHappy(self, n: int) -> bool:
        
        ## return True if algorithm brings down to 1
        ## return False if algorithm does not come down to 1
        visit = set()
        def algorithm(n):
            visit.add(n)
            number = str(n)
            total = 0
            
            for i in range(len(number)):
                total += int(number[i]) ** 2
            
            if total == 1:
                return True
            elif total in visit:
                return False

            return algorithm(total)

        return algorithm(n)