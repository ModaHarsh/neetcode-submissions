class MinStack:

    def __init__(self):
        self.stack = []
        self.hashMap = defaultdict(int)

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.hashMap[val] += 1


    def pop(self) -> None:
        element = self.stack.pop()
        self.hashMap[element] -= 1
        if self.hashMap[element] == 0:
            del self.hashMap[element]
    
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return min(self.hashMap.keys())