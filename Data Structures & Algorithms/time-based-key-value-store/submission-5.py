class TimeMap:

    def __init__(self):
        self.hashMap = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hashMap[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashMap:
            return ""
        elif timestamp < self.hashMap[key][0][0]:
            return ""
        else:
            l = 0
            r = len(self.hashMap[key]) - 1
            target = timestamp
            res = 0

            while l <= r:
                mid = (l + r) // 2
                
                if self.hashMap[key][mid][0] < target:
                    res = max(res, mid)
                    l = mid + 1
                
                elif self.hashMap[key][mid][0] > target:
                    r = mid - 1
                
                else:
                    return self.hashMap[key][mid][1]
            
            return self.hashMap[key][res][1]
