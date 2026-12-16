class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ## save the pairings in a hashMap first
        ## sort the pairings by frequency
        ## return the k last elements of array

        hashMap = {}
        for n in nums:
            hashMap[n] = hashMap.setdefault(n, 0) + 1
        
        array = []
        for key, value in hashMap.items():
            array.append((value, key))
        
        array.sort()
        res = []
        for i in range(len(array) - 1, len(array) - 1 - k, -1):
            res.append(array[i][1])
        return res