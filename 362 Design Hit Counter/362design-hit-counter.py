from collections import deque

class HitCounter:

    def __init__(self):
        self.cache = deque()

    def hit(self, timestamp: int) -> None:
        self.cache.append(timestamp)

    def getHits(self, timestamp: int) -> int:
        while self.cache and self.cache[0] <= timestamp - 300:
            self.cache.popleft()
        return len(self.cache)


# Your HitCounter object will be instantiated and called as such:
# obj = HitCounter()
# obj.hit(timestamp)
# param_2 = obj.getHits(timestamp)