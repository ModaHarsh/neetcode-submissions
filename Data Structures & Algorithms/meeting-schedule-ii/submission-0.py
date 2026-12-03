"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        ## can be solved using brute force approach
        ## finding max no of overlaps for each interval--- O(n^2) time

        ## solving using two pointer approach

        ## third approach would be solve using a min heap

        ## logic is that
        ## total no of ongoing meetings is given by the 
        ## no of starts - no of endings before an instant
        if len(intervals) == 0:
            return 0

        starts = []
        ends = []
        for k in range(len(intervals)):
            starts.append(intervals[k].start)
            ends.append(intervals[k].end)
        
        starts.sort()
        ends.sort()

        s, e = 0, 0
        curr = 0
        res = 0
        while (s < len(starts)) and (e < len(ends)):
            if starts[s] < ends[e]:
                curr += 1
                res = max(curr, res)
                s += 1
                continue
            if starts[s] >= ends[e]:
                curr -= 1
                e += 1
                continue
        return res






