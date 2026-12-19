class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        heap = []
        for r in range(k):
            heapq.heappush(heap, (-nums[r], r))
        
        l = 0
        res = []

        for r in range(k, len(nums)):
            element = heap[0]
            
            while element[1] < l:
                heapq.heappop(heap)
                element = heap[0]
            
            res.append(-element[0])
            
            heapq.heappush(heap, (-nums[r], r))
            l += 1
        
        element = heap[0]
        
        while element[1] < l:
            heapq.heappop(heap)
            element = heap[0]

        res.append(-element[0])

        return res