class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        positionAndSpeed = []
        
        for i in range(len(position)):
            positionAndSpeed.append((position[i], speed[i]))
        
        positionAndSpeed.sort()

        time = []
        
        for i in range(len(position)):
            time.append((target - positionAndSpeed[i][0])/ positionAndSpeed[i][1])
        
        fleets = [0] * len(time)
        curMax = float("-inf")

        for i in range(len(time)-1, -1, -1):
            curMax = max(curMax, time[i])
            fleets[i] = curMax

        count = 1

        for i in range(1, len(fleets)):
            if fleets[i - 1] != fleets[i]:
                count += 1
        
        return count