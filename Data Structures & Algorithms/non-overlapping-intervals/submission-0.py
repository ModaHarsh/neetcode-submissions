class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        prevEnd = intervals[0][1]
        res = 0

        for k in range(1, len(intervals)):
            i, j = intervals[k][0], intervals[k][1]
            if i < prevEnd:
                prevEnd = min(prevEnd, j)
                res += 1
            else:
                prevEnd = j
        
        return res 