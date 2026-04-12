class MovingAverage:

    def __init__(self, size: int):
        self.total = 0
        self.window = deque()
        self.size = size

    def next(self, val: int) -> float:
        self.window.append(val)

        if len(self.window) > self.size:
            self.total -= self.window.popleft()
        
        self.total += val 
        return self.total / len(self.window)




# Your MovingAverage object will be instantiated and called as such:
# obj = MovingAverage(size)
# param_1 = obj.next(val)