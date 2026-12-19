class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []
        self.curMin = float("inf")

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.curMin = min(self.curMin, val)
        self.minStack.append(self.curMin)


    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()
        if not self.minStack:
            self.curMin = float("inf")
        else:
            self.curMin = self.minStack[-1]
    
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]