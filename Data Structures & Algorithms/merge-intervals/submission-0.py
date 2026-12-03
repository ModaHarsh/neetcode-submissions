class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = []
        
        nS = intervals[0][0]
        nE = intervals[0][1]
        
        for k in range(len(intervals)):
            i, j = intervals[k][0], intervals[k][1]
            
            if i <= nE:
                nS = min(nS, i)
                nE = max(nE, j)
                if k == len(intervals) - 1:
                    res.append([nS, nE])
                continue
            if i > nE:
                res.append([nS, nE])
                nS = i
                nE = j
                if k == len(intervals) - 1:
                    res.append([nS, nE])
        
        return res