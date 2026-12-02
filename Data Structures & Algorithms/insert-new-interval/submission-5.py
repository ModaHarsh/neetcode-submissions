class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        i, n = 0, len(intervals)
        
        nS = newInterval[0]
        nE = newInterval[1]

        ## more logical three phase approach
        res = []

        while i < n and intervals[i][1] < nS:   # everything which ends before newStart
            res.append(intervals[i])
            i += 1
        
        while i < n and intervals[i][0] <= nE:   ## anything which begins before newEnd
            nS = min(nS, intervals[i][0])
            nE = max(nE, intervals[i][1])
            i += 1
        res.append([nS, nE])

        while i < n and intervals[i][0] > nE:   ## anything which starts after newEnd
            res.append(intervals[i])
            i += 1
        
        return res