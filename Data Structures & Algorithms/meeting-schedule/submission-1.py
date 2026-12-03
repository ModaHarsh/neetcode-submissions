"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) == 0:
            return True
        
        intervalsArr = []
        
        for k in range(len(intervals)):
            i = intervals[k].start
            j = intervals[k].end
            intervalsArr.append([i,j])

        intervalsArr.sort()
        prevEnd = intervalsArr[0][1]
        
        for k in range(1, len(intervalsArr)):
            i, j = intervalsArr[k][0], intervalsArr[k][1]
            if i < prevEnd:
                return False
            else:
                prevEnd = j
        
        return True