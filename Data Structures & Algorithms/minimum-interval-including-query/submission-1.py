class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        
        intervals.sort()
        sQue = queries.copy()
        sQue.sort()
        heap = []
        hashMap = {}
        
        k = 0
        i, j = intervals[k][0], intervals[k][1]
        n = len(intervals)
        
        for q in sQue:
            
            while k < n and i <= q:
                length = (j - i + 1)
                heapq.heappush(heap, (length, j))
                k += 1
                if k < n:
                    i, j = intervals[k][0], intervals[k][1]

            while len(heap) != 0 and heap[0][1] < q:
                heapq.heappop(heap)
            
            if len(heap) == 0:
                hashMap[q] = -1

            else:
                hashMap[q] = heap[0][0]
        

        res = []
        for q in queries:
            res.append(hashMap[q])
        return res
            